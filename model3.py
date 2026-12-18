"""NETW709 Model 3: a single edge processor with hyperexponential service.

Supply n, alpha and mu together for a custom class configuration.
Example: python model3.py --n 3 --alpha 0.5 0.3 0.2 --mu 2 3 6
With no configuration or class options, press Enter at each prompt to run the
two-class demonstration.
"""

import argparse
import json
import math
from pathlib import Path

from model1 import Action, Outcome, Parameters, SingleCoreModel, State, solve_and_report


DEFAULT_N = 2
DEFAULT_ALPHA = (0.5, 0.5)
DEFAULT_MU = (3.0, 3.0)


class MultiClassModel(SingleCoreModel):
    row_heading = "(s, j)"
    row_description = (
        "Row 0 represents an idle server. Busy rows show (occupancy s, active class j). "
        "Class numbering starts at 1."
    )

    def __init__(
        self,
        n: int | None = None,  # n, number of workload classes
        alpha: list[float] | tuple[float, ...] | None = None,  # α_j, class probabilities
        mu: list[float] | tuple[float, ...] | None = None,  # μ_j, class service rates
        **parameters,
    ):
        if n is None and alpha is None and mu is None:
            n, alpha, mu = DEFAULT_N, DEFAULT_ALPHA, DEFAULT_MU
        elif n is None or alpha is None or mu is None:
            raise ValueError("supply n, alpha and mu together for a custom class configuration")
        if type(n) is not int or n < 2:
            raise ValueError("n must be an integer of at least 2")
        if not isinstance(alpha, (list, tuple)) or not isinstance(mu, (list, tuple)):
            raise ValueError("alpha and mu must be vectors")
        if len(alpha) != n or len(mu) != n:
            raise ValueError("alpha and mu must each contain n entries")
        if any(not math.isfinite(p) or p < 0 for p in alpha):
            raise ValueError("class probabilities must be finite and nonnegative")
        total = math.fsum(alpha)
        if not math.isclose(total, 1.0):
            raise ValueError("class probabilities must sum to 1")
        if any(not math.isfinite(rate) or rate <= 0 for rate in mu):
            raise ValueError("class service rates must be finite and positive")
        if "service_rate" in parameters:
            raise ValueError("provide the class service rates in mu")

        self.n = n
        self.alpha = tuple(p / total for p in alpha)
        self.mu = tuple(mu)
        # The inherited uniformization rate is γ_max = λ + max_j μ_j.
        super().__init__(Parameters(service_rate=max(self.mu), **parameters))

    def local_states(self):
        yield 0
        for phase in range(1, self.n + 1):
            for occupancy in range(1, self.parameters.capacity + 1):
                yield (occupancy, phase)

    def report_parameters(self):
        fields = super().report_parameters()
        del fields["service_rate"]
        fields.update(n=self.n, alpha=self.alpha, mu=self.mu)
        return fields

    def _start_service(self, occupancy, offloads, probability, reward):
        """Split an event across the possible classes of the job starting service."""
        for phase, weight in enumerate(self.alpha, start=1):
            if weight > 0:
                yield Outcome(probability * weight, ((occupancy, phase), offloads), reward)

    def _outcomes(self, state: State, action: Action) -> tuple[Outcome, ...]:
        local_state, offloads = state
        occupancy, phase = (0, None) if local_state == 0 else local_state
        operating_reward = self._operating_reward(occupancy)
        (new_occupancy, new_offloads), revenue = self._arrival(occupancy, offloads, action)
        arrival_reward = operating_reward + revenue
        branches = []

        if phase is None and new_occupancy == 1:
            branches.extend(self._start_service(1, offloads, self.arrival_probability, arrival_reward))
        else:
            # Queueing a job behind a busy processor preserves its current phase.
            next_local = 0 if phase is None else (new_occupancy, phase)
            branches.append(Outcome(self.arrival_probability, (next_local, new_offloads), arrival_reward))

        service_rate = 0.0 if phase is None else self.mu[phase - 1]
        departure = service_rate / self.uniformization_rate  # P_dep = μ_j / γ_max
        if occupancy == 1:
            branches.append(Outcome(departure, (0, offloads), operating_reward))
        elif occupancy > 1:
            branches.extend(self._start_service(occupancy - 1, offloads, departure, operating_reward))

        dummy = (self.parameters.service_rate - service_rate) / self.uniformization_rate
        if dummy > 0:
            branches.append(Outcome(dummy, state, operating_reward))
        return tuple(branches)


def prompt_class_parameters():
    def read(prompt):
        try:
            return input(prompt).strip()
        except EOFError:
            return ""

    n = int(read(f"Number of classes [{DEFAULT_N}] ") or DEFAULT_N)
    if n < 2:
        raise ValueError("n must be an integer of at least 2")

    def read_vector(label, default):
        hint = ", ".join(map(str, default)) if n == DEFAULT_N else f"{n} required"
        raw = read(f"{label} [{hint}] ")
        if not raw and n == DEFAULT_N:
            return default
        return [float(value) for value in raw.replace(",", " ").split()]

    return {
        "n": n,
        "alpha": read_vector("Class probabilities alpha", DEFAULT_ALPHA),
        "mu": read_vector("Class service rates mu", DEFAULT_MU),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, help="JSON object with model parameters, including n, alpha and mu")
    parser.add_argument("--n", type=int, help="number of classes (at least 2)")
    parser.add_argument("--alpha", nargs="+", type=float, help="class probabilities in class order")
    parser.add_argument("--mu", nargs="+", type=float, help="service rates in class order")
    parser.add_argument("--tolerance", type=float, default=10e-40)
    parser.add_argument("--steps", type=int, default=60_000_000, help="Q-learning training ticks")
    parser.add_argument("--seed", type=int, default=709)
    parser.add_argument("--seeds", type=int, nargs="+", help="train independent seeds in parallel with Joblib")
    parser.add_argument("--jobs", type=int, default=-1, help="Joblib workers for --seeds (-1 uses all available CPUs)")
    parser.add_argument("--markdown", type=Path, help="Markdown report path (default: model3_results.md)")
    args = parser.parse_args()

    try:
        overrides = json.loads(args.config.read_text(encoding="utf-8")) if args.config else {}
        if not isinstance(overrides, dict):
            raise ValueError("config must contain a JSON object")
        for name in ("n", "alpha", "mu"):
            value = getattr(args, name)
            if value is not None:
                overrides[name] = value
        if args.config is None and not overrides:
            overrides = prompt_class_parameters()
        model = MultiClassModel(**overrides)
        output = args.markdown or Path(__file__).with_name("model3_results.md")
        if args.seeds:
            if len(set(args.seeds)) != len(args.seeds):
                raise ValueError("--seeds must contain distinct seed values")
            try:
                from joblib import Parallel, delayed
            except ImportError as error:
                raise RuntimeError("install Joblib with python -m pip install joblib to use --seeds") from error

            reports = Parallel(n_jobs=args.jobs)(
                delayed(solve_and_report)("Model 3", model, args.tolerance, args.steps, seed)
                for seed in args.seeds
            )
            for seed, report in zip(args.seeds, reports):
                seed_output = output.with_name(f"{output.stem}_seed_{seed}{output.suffix}")
                seed_output.write_text(report, encoding="utf-8")
                print(f"Results written to {seed_output}")
            return

        report = solve_and_report("Model 3", model, args.tolerance, args.steps, args.seed)
        output.write_text(report, encoding="utf-8")
        if args.markdown is None:
            print(report, end="")
        print(f"Results written to {output}")
    except (OSError, TypeError, ValueError, OverflowError, RuntimeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
