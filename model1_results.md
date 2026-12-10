# Model 1 results

Default provisional parameters. Rows show edge occupancy (s) and columns show cloud offload count (r).

## Parameters

| Parameter | Value |
| --- | ---: |
| `capacity` | 4 |
| `max_offloads` | 5 |
| `arrival_rate` | 2.0 |
| `service_rate` | 3.0 |
| `edge_reward` | 8.0 |
| `cloud_reward` | 5.0 |
| `cloud_decay` | 0.8 |
| `idle_reward` | 0.2 |
| `wakeup_cost` | 4.0 |
| `overflow_cost` | 12.0 |
| `drop_cost` | 3.0 |
| `holding_linear` | 0.5 |
| `holding_quadratic` | 0.8 |
| `discount` | 0.95 |

## Solver summary

- Value iteration converged in 148 sweeps (tolerance 0.001).
- Q-learning trained for 600,000 ticks (seed 709).
- Matching actions: 28/30 states.
- Exploration coverage: 90/90 state-action pairs.

E = Edge, C = Cloud, D = Drop.

## Value iteration 0 (initial values)

Every state starts at zero before the first Bellman update.

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 | 0 |

## Value iteration values after 148 sweeps

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 40.083 | 39.555 | 39.084 | 38.704 | 38.474 | 38.335 |
| 1 | 40.623 | 40.026 | 39.492 | 39.063 | 38.801 | 38.644 |
| 2 | 39.044 | 38.263 | 37.566 | 37.005 | 36.664 | 36.459 |
| 3 | 35.603 | 34.446 | 33.413 | 32.581 | 32.075 | 31.770 |
| 4 | 30.273 | 28.789 | 27.464 | 26.367 | 25.571 | 25.077 |

## Value iteration policy (E/C/D)

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | E | E | E | E | E | E |
| 1 | E | E | E | E | E | E |
| 2 | E | E | E | E | E | E |
| 3 | C | C | C | C | E | E |
| 4 | C | C | C | C | C | C |

## Q-learning values

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 40.499 | 39.111 | 39.233 | 39.493 | 38.794 | 38.390 |
| 1 | 40.591 | 40.213 | 39.715 | 40.199 | 38.840 | 38.564 |
| 2 | 38.858 | 38.560 | 37.619 | 37.823 | 36.746 | 36.424 |
| 3 | 35.788 | 34.610 | 33.701 | 33.169 | 32.262 | 31.499 |
| 4 | 30.697 | 29.203 | 28.104 | 26.631 | 25.630 | 24.797 |

## Q-learning policy (E/C/D)

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | E | E | E | E | E | E |
| 1 | E | E | E | E | E | E |
| 2 | E | E | E | E | E | E |
| 3 | C | C | C | E | E | C |
| 4 | C | C | C | C | C | C |
