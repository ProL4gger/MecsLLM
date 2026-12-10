"""Multi-core edge admission and cloud offloading (NETW709 Model 2)."""

import argparse
import json
import math
from dataclasses import asdict, dataclass
from pathlib import Path

from model1 import Outcome, Parameters, SingleCoreModel, State, best_action, q_learning, value_iteration


@dataclass(frozen=True)
class MultiCoreParameters(Parameters):
    m: int = 2
    core_cost: float = 0.2

    def __post_init__(self):
        super().__post_init__()
        if type(self.m) is not int or not 1 <= self.m <= self.capacity:
            raise ValueError("m must be an integer between 1 and capacity")
        if not math.isfinite(self.arrival_rate + self.m * self.service_rate):
            raise ValueError("arrival_rate + m * service_rate must be finite")


class MultiCoreModel(SingleCoreModel):
    parameters: MultiCoreParameters

    def __init__(self, parameters: MultiCoreParameters):
        super().__init__(parameters)

    def _uniformization_rate(self) -> float:
        return self.parameters.arrival_rate + self.parameters.m * self.parameters.service_rate

    def _operating_reward(self, occupancy: int) -> float:
        busy_cores = min(occupancy, self.parameters.m)
        return super()._operating_reward(occupancy) - self.parameters.core_cost * busy_cores

    def _nonarrival_outcomes(self, state: State, reward: float) -> tuple[Outcome, ...]:
        occupancy, offloads = state
        busy_cores = min(occupancy, self.parameters.m)
        if busy_cores == 0 or busy_cores == self.parameters.m:
            # All nonarrival ticks are dummy ticks when empty, or departures when fully busy.
            return super()._nonarrival_outcomes(state, reward)
        departure_probability = busy_cores * self.parameters.service_rate / self.uniformization_rate
        dummy_probability = (
            (self.parameters.m - busy_cores) * self.parameters.service_rate / self.uniformization_rate
        )
        return (
            Outcome(departure_probability, (occupancy - 1, offloads), reward),
            Outcome(dummy_probability, state, reward),
        )


def markdown_table(title, model, entries, format_cell):
    counts = range(model.parameters.max_offloads + 1)
    lines = [
        f"## {title}",
        "",
        "| s / r | " + " | ".join(map(str, counts)) + " |",
        "| ---: |" + " ---: |" * len(counts),
    ]
    for occupancy in range(model.parameters.capacity + 1):
        cells = [str(occupancy)]
        cells.extend(format_cell(entries[occupancy, count]) for count in counts)
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def run_report(model, tolerance, steps, seed):
    values, policy, sweeps = value_iteration(model, tolerance)
    learned, visits = q_learning(
        model.states, model.step, model.parameters.discount, steps=steps, seed=seed
    )
    learned_values = {state: max(row.values()) for state, row in learned.items()}
    learned_policy = {state: best_action(row) for state, row in learned.items()}
    matches = sum(policy[state] == learned_policy[state] for state in model.states)
    visited = sum(count > 0 for row in visits.values() for count in row.values())
    total_pairs = sum(len(row) for row in visits.values())

    summary = [
        "# Model 2 results",
        "",
        "Rows show edge occupancy (s). Columns show prior cloud offloads (r).",
        "E = Edge, C = Cloud, D = Drop.",
        "",
        "## Parameters",
        "",
        "| Parameter | Value |",
        "| --- | ---: |",
    ]
    summary.extend(f"| `{name}` | {value} |" for name, value in asdict(model.parameters).items())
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, help="JSON object overriding parameter defaults")
    parser.add_argument("--m", type=int, help="number of cores")
    parser.add_argument("--core-cost", type=float, help="cost per busy core per tick")
    parser.add_argument("--tolerance", type=float, default=10e-4)
    parser.add_argument("--steps", type=int, default=600_000, help="Q-learning training ticks")
    parser.add_argument("--seed", type=int, default=709)
    parser.add_argument("--markdown", type=Path, help="write the Markdown report to this path")
    args = parser.parse_args()

    try:
        overrides = json.loads(args.config.read_text(encoding="utf-8")) if args.config else {}
        if not isinstance(overrides, dict):
            raise ValueError("config must contain a JSON object")
        if args.m is not None:
            overrides["m"] = args.m
        if args.core_cost is not None:
            overrides["core_cost"] = args.core_cost
        model = MultiCoreModel(MultiCoreParameters(**overrides))
        report = run_report(model, args.tolerance, args.steps, args.seed)
        if args.markdown:
            args.markdown.write_text(report, encoding="utf-8")
            print(f"Results written to {args.markdown}")
        else:
            print(report, end="")
    except (OSError, TypeError, ValueError, RuntimeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
