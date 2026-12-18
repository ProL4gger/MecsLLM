"""Single-core edge admission and cloud offloading (NETW709 Model 1).

Run with Python 3.10+: python model1.py --help
"""

import argparse
import csv
import json
import math
import random
from dataclasses import asdict, dataclass
from enum import Enum
from pathlib import Path
from typing import NamedTuple


LocalState = int | tuple[int, int]  # occupancy s, or (s, j) during class-specific service
State = tuple[LocalState, int]


class Action(str, Enum):
    EDGE = "E"
    CLOUD = "C"
    DROP = "D"


ACTIONS = tuple(Action)


@dataclass(frozen=True)
class Parameters:
    capacity: int = 6  # K, total edge capacity including service
    max_offloads: int = 5  # R_max, cap on the offload counter r
    arrival_rate: float = 2.0  # λ, task arrival rate
    service_rate: float = 3.0  # μ, service rate per core
    edge_reward: float = 5.0  # R_edge
    cloud_reward: float = 6.0  # R_c,reward, base cloud revenue
    cloud_decay: float = 2.5  # α, revenue reduction per prior offload
    idle_reward: float = 0.5  # R_idle
    wakeup_cost: float = 2.0  # C_wakeup
    overflow_cost: float = 12.0  # C_overflow
    drop_cost: float = 3.0  # C_drop
    holding_linear: float = 0.8  # c₁
    holding_quadratic: float = 0.2  # c₂
    discount: float = 0.9  # β, discount factor

    def __post_init__(self):
        if type(self.capacity) is not int or self.capacity < 1:
            raise ValueError("capacity must be a positive integer")
        if type(self.max_offloads) is not int or self.max_offloads < 0:
            raise ValueError("max_offloads must be a nonnegative integer")
        for name, value in asdict(self).items():
            if not math.isfinite(value) or value < 0:
                raise ValueError(f"{name} must be finite and nonnegative")
        if self.service_rate <= 0:
            raise ValueError("service_rate must be positive")
        if not math.isfinite(self.arrival_rate + self.service_rate):
            raise ValueError("arrival_rate + service_rate must be finite")
        if not 0 < self.discount < 1:
            raise ValueError("discount must be between 0 and 1")


class Outcome(NamedTuple):
    probability: float
    next_state: State
    reward: float


class SingleCoreModel:
    row_heading = "s"
    row_description = "Rows show edge occupancy (s)."

    def __init__(self, parameters: Parameters):
        self.parameters = parameters
        self.uniformization_rate = self._uniformization_rate()  # γ_max
        self.arrival_probability = parameters.arrival_rate / self.uniformization_rate  # P_arr = λ / γ_max
        self.states = tuple(
            (occupancy, offloads)
            for occupancy in self.local_states()
            for offloads in range(parameters.max_offloads + 1)
        )
        self.transitions = {
            (state, action): self._outcomes(state, action)
            for state in self.states
            for action in ACTIONS
        }

    def local_states(self):
        return range(self.parameters.capacity + 1)

    def report_parameters(self):
        return asdict(self.parameters)

    def _uniformization_rate(self) -> float:
        return self.parameters.arrival_rate + self.parameters.service_rate  # γ_max = λ + μ

    def _operating_reward(self, occupancy: int) -> float:
        parameters = self.parameters
        holding_rate = (  # h(s) = c₁s + c₂s²
            parameters.holding_linear * occupancy
            + parameters.holding_quadratic * occupancy**2
        )
        operating_reward = -holding_rate / self.uniformization_rate
        if occupancy == 0:
            operating_reward += parameters.idle_reward
        return operating_reward

    def _arrival(self, occupancy: int, offloads: int, action: Action):
        parameters = self.parameters
        arrival_state = (occupancy, offloads)
        if action == Action.EDGE:
            if occupancy == parameters.capacity:
                arrival_reward = -parameters.overflow_cost
            else:
                arrival_state = (occupancy + 1, offloads)
                arrival_reward = parameters.edge_reward
                if occupancy == 0:
                    arrival_reward -= parameters.wakeup_cost
        elif action == Action.CLOUD:
            # The offload is priced at the count before the arrival.
            arrival_reward = parameters.cloud_reward - parameters.cloud_decay * offloads  # R_cloud(r)
            arrival_state = (occupancy, min(offloads + 1, parameters.max_offloads))
        else:
            arrival_reward = -parameters.drop_cost
        return arrival_state, arrival_reward

    def _outcomes(self, state: State, action: Action) -> tuple[Outcome, ...]:
        occupancy, offloads = state  # (s, r)
        operating_reward = self._operating_reward(occupancy)
        arrival_state, arrival_reward = self._arrival(occupancy, offloads, action)
        return (
            Outcome(self.arrival_probability, arrival_state, operating_reward + arrival_reward),
            *self._nonarrival_outcomes(state, operating_reward),
        )

    def _nonarrival_outcomes(self, state: State, reward: float) -> tuple[Outcome, ...]:
        occupancy, offloads = state  # (s, r)
        # With no task in service this branch is a dummy tick.
        return (Outcome(1 - self.arrival_probability, (max(occupancy - 1, 0), offloads), reward),)

    def step(self, state: State, action: Action, rng: random.Random) -> tuple[State, float]:
        """Sample one tick. Action is applied if that tick is an arrival."""
        *branches, last = self.transitions[state, action]
        draw = rng.random()
        cumulative = 0.0
        for branch in branches:
            cumulative += branch.probability
            if draw < cumulative:
                return branch.next_state, branch.reward
        return last.next_state, last.reward


def best_action(action_values: dict[Action, float]) -> Action:
    """Resolve exact ties in E, C, D order."""
    return max(ACTIONS, key=action_values.__getitem__)


def value_iteration(model: SingleCoreModel, tolerance: float = 10e-40, max_sweeps: int = 8_000_000):
    """Return the value table, greedy policy, and number of sweeps."""
    if not math.isfinite(tolerance) or tolerance <= 0 or max_sweeps <= 0:
        raise ValueError("tolerance and max_sweeps must be positive")
    discount = model.parameters.discount
    values = dict.fromkeys(model.states, 0.0)  # V₀(s, r)

    def backup(state, action):
        return sum(
            branch.probability * (branch.reward + discount * values[branch.next_state])
            for branch in model.transitions[state, action]
        )

    for sweep in range(1, max_sweeps + 1):
        updated = {
            state: max(backup(state, action) for action in ACTIONS)
            for state in model.states
        }
        change = max(abs(updated[state] - values[state]) for state in model.states)  # Δ = max |Vₖ₊₁ − Vₖ|
        values = updated
        if change < tolerance:  # Δ < ε_VI
            policy = {
                state: best_action({action: backup(state, action) for action in ACTIONS})
                for state in model.states
            }
            return values, policy, sweep
    raise RuntimeError(f"value iteration did not converge in {max_sweeps} sweeps")


def q_learning(
    states: tuple[State, ...],
    step,
    discount: float,  # β, discount factor
    *,
    steps: int = 8_000_000,
    restart_every: int = 50,
    exploration: float = 0.25,  # ε, random-action probability
    seed: int = 709,
):
    """Learn from sampled transitions and return Q values and visit counts."""
    if steps <= 0 or restart_every <= 0 or not 0 < exploration <= 1:
        raise ValueError("steps and restart_every must be positive and exploration in (0, 1]")
    if not 0 < discount < 1:
        raise ValueError("discount must be between 0 and 1")
    rng = random.Random(seed)
    q_values = {state: dict.fromkeys(ACTIONS, 0.0) for state in states}  # Q₀((s, r), a)
    visits = {state: dict.fromkeys(ACTIONS, 0) for state in states}

    for tick in range(steps):
        # Sample starts across the state space because the cloud count never decreases.
        if tick % restart_every == 0:
            state = rng.choice(states)
        action = rng.choice(ACTIONS) if rng.random() < exploration else best_action(q_values[state])
        next_state, reward = step(state, action, rng)
        visits[state][action] += 1
        learning_rate = (1 + visits[state][action] / 20) ** -0.65  # η
        target = reward + discount * max(q_values[next_state].values())  # TD target = reward + β max Q(x′, a′)
        q_values[state][action] += learning_rate * (target - q_values[state][action])
        # A training restart does not turn the preceding transition into a terminal one.
        state = next_state
    return q_values, visits


def markdown_table(title, model, entries, format_cell):
    counts = range(model.parameters.max_offloads + 1)
    lines = [
        f"## {title}",
        "",
        f"| {model.row_heading} / r | " + " | ".join(map(str, counts)) + " |",
        "| ---: |" + " ---: |" * len(counts),
    ]
    for local_state in model.local_states():
        cells = [str(local_state)]
        cells.extend(format_cell(entries[local_state, count]) for count in counts)
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def markdown_report(
    title, model, tolerance, steps, seed, sweeps, values, policy, learned_values, learned_policy, visits
):
    matches = sum(policy[state] == learned_policy[state] for state in model.states)
    visited = sum(count > 0 for row in visits.values() for count in row.values())
    total_pairs = sum(len(row) for row in visits.values())

    summary = [
        f"# {title} results",
        "",
        f"{model.row_description} Columns show prior cloud offloads (r).",
        "E = Edge, C = Cloud, D = Drop.",
        "",
        "## Parameters",
        "",
        "| Parameter | Value |",
        "| --- | ---: |",
    ]
    summary.extend(f"| `{name}` | {value} |" for name, value in model.report_parameters().items())
    summary.extend([
        f"| Uniformization rate | {model.uniformization_rate:g} |",
        "",
        "## Solver summary",
        "",
        f"- Value iteration converged in {sweeps} sweeps (tolerance {tolerance:g}).",
        f"- Q-learning trained for {steps:,} ticks (seed {seed}).",
        f"- Matching actions across solvers in {matches}/{len(model.states)} states.",
        f"- Q-learning visited {visited}/{total_pairs} state-action pairs.",
    ])

    def format_value(value):
        return f"{value:.3f}"

    def format_action(action):
        return action.value

    return "\n\n".join([
        "\n".join(summary),
        markdown_table("Value iteration 0 (before the first update)", model,
                       dict.fromkeys(model.states, 0), str),
        markdown_table(f"Value iteration values after {sweeps} sweeps", model, values, format_value),
        markdown_table("Value iteration policy", model, policy, format_action),
        markdown_table("Q-learning values", model, learned_values, format_value),
        markdown_table("Q-learning policy", model, learned_policy, format_action),
    ]) + "\n"


def solve_and_report(title, model, tolerance, steps, seed):
    values, policy, sweeps = value_iteration(model, tolerance)
    learned, visits = q_learning(
        model.states, model.step, model.parameters.discount, steps=steps, seed=seed
    )
    learned_values = {state: max(row.values()) for state, row in learned.items()}
    learned_policy = {state: best_action(row) for state, row in learned.items()}
    return markdown_report(
        title, model, tolerance, steps, seed, sweeps,
        values, policy, learned_values, learned_policy, visits,
    )


def print_table(title, model, entries, format_cell):
    print(f"\n{title}")
    print(f"{'s / r':>7}", *(f"{r:>9}" for r in range(model.parameters.max_offloads + 1)))
    for s in range(model.parameters.capacity + 1):
        print(f"{s:>7}", *(
            f"{format_cell(entries[s, r]):>9}"
            for r in range(model.parameters.max_offloads + 1)
        ))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, help="JSON object overriding Parameters fields")
    parser.add_argument("--tolerance", type=float, default=10e-40)
    parser.add_argument("--steps", type=int, default=8_000_000, help="Q-learning training ticks")
    parser.add_argument("--seed", type=int, default=709)
    parser.add_argument("--csv", type=Path, help="optional path for per-state results")
    parser.add_argument("--markdown", type=Path, default=Path(__file__).with_name("model1_results.md"),
                        help="Markdown report path (default: model1_results.md beside the script)")
    args = parser.parse_args()

    try:
        overrides = json.loads(args.config.read_text(encoding="utf-8")) if args.config else {}
        model = SingleCoreModel(Parameters(**overrides))
        values, policy, sweeps = value_iteration(model, args.tolerance)
        q_values, visits = q_learning(
            model.states, model.step, model.parameters.discount, steps=args.steps, seed=args.seed
        )
    except (OSError, TypeError, ValueError, RuntimeError) as error:
        parser.error(str(error))

    learned_policy = {state: best_action(q_values[state]) for state in model.states}
    learned_values = {state: max(q_values[state].values()) for state in model.states}
    matches = sum(policy[state] == learned_policy[state] for state in model.states)
    visited = sum(count > 0 for row in visits.values() for count in row.values())
    print(f"Model 1 parameters: {json.dumps(asdict(model.parameters))}")
    print(f"Value iteration converged in {sweeps} sweeps (tolerance {args.tolerance:g}).")
    print(f"Q-learning trained for {args.steps:,} ticks (seed {args.seed}).")
    print(f"Matching actions: {matches}/{len(model.states)} states.")
    print(f"Exploration coverage: {visited}/{len(model.states) * len(ACTIONS)} state-action pairs.")
    print_table("Value iteration values", model, values, lambda value: f"{value:.3f}")
    print_table("Value iteration policy (E/C/D)", model, policy, lambda action: action.value)
    print_table("Q-learning values", model, learned_values, lambda value: f"{value:.3f}")
    print_table("Q-learning policy (E/C/D)", model, learned_policy, lambda action: action.value)

    report = markdown_report(
        "Model 1", model, args.tolerance, args.steps, args.seed, sweeps,
        values, policy, learned_values, learned_policy, visits,
    )
    try:
        args.markdown.write_text(report, encoding="utf-8")
    except OSError as error:
        parser.error(str(error))
    print(f"Results written to {args.markdown}")

    if args.csv:
        with args.csv.open("w", newline="", encoding="utf-8") as output:
            writer = csv.writer(output)
            writer.writerow([
                "occupancy", "cloud_count", "vi_value", "vi_action", "q_value", "q_action",
                "edge_visits", "cloud_visits", "drop_visits",
            ])
            for state in model.states:
                writer.writerow([
                    *state, values[state], policy[state].value,
                    learned_values[state], learned_policy[state].value,
                    *(visits[state][action] for action in ACTIONS),
                ])


if __name__ == "__main__":
    main()
