"""Multi-core edge admission and cloud offloading (NETW709 Model 2)."""

import argparse
import json
import math
from dataclasses import dataclass
from pathlib import Path

from model1 import Outcome, Parameters, SingleCoreModel, State, best_action, markdown_report, q_learning, value_iteration


@dataclass(frozen=True)
class MultiCoreParameters(Parameters):
    m: int = 2  # m, number of identical cores
    core_cost: float = 0.2  # c_core, cost per busy core per tick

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
        return self.parameters.arrival_rate + self.parameters.m * self.parameters.service_rate  # γ_max = λ + mμ

    def _operating_reward(self, occupancy: int) -> float:
        busy_cores = min(occupancy, self.parameters.m)  # min(s, m)
        return super()._operating_reward(occupancy) - self.parameters.core_cost * busy_cores

    def _nonarrival_outcomes(self, state: State, reward: float) -> tuple[Outcome, ...]:
        occupancy, offloads = state  # (s, r)
        busy_cores = min(occupancy, self.parameters.m)  # min(s, m)
        if busy_cores == 0 or busy_cores == self.parameters.m:
            # All nonarrival ticks are dummy ticks when empty, or departures when fully busy.
            return super()._nonarrival_outcomes(state, reward)
        departure_probability = busy_cores * self.parameters.service_rate / self.uniformization_rate  # P_dep(s) = μ(s) / γ_max
        dummy_probability = (  # P_dummy(s) = (m − min(s, m))μ / γ_max
            (self.parameters.m - busy_cores) * self.parameters.service_rate / self.uniformization_rate
        )
        return (
            Outcome(departure_probability, (occupancy - 1, offloads), reward),
            Outcome(dummy_probability, state, reward),
        )


def run_report(model, tolerance, steps, seed):
    values, policy, sweeps = value_iteration(model, tolerance)
    learned, visits = q_learning(
        model.states, model.step, model.parameters.discount, steps=steps, seed=seed
    )
    learned_values = {state: max(row.values()) for state, row in learned.items()}
    learned_policy = {state: best_action(row) for state, row in learned.items()}
    return markdown_report(
        "Model 2", model, tolerance, steps, seed, sweeps,
        values, policy, learned_values, learned_policy, visits,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, help="JSON object overriding parameter defaults")
    parser.add_argument("--m", type=int, help="number of cores")
    parser.add_argument("--core-cost", type=float, help="cost per busy core per tick")
    parser.add_argument("--tolerance", type=float, default=10e-4)
    parser.add_argument("--steps", type=int, default=600_000, help="Q-learning training ticks")
    parser.add_argument("--seed", type=int, default=709)
    parser.add_argument("--markdown", type=Path, help="Markdown report path (default: model2_results.md beside the script)")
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
        output = args.markdown or Path(__file__).with_name("model2_results.md")
        output.write_text(report, encoding="utf-8")
        if args.markdown is None:
            print(report, end="")
        print(f"Results written to {output}")
    except (OSError, TypeError, ValueError, RuntimeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
