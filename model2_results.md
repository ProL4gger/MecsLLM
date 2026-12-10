# Model 2 results

Rows show edge occupancy (s). Columns show prior cloud offloads (r).
E = Edge, C = Cloud, D = Drop.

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
| `m` | 2 |
| `core_cost` | 0.2 |
| Uniformization rate | 8 |

## Solver summary

- Value iteration converged in 141 sweeps (tolerance 0.001).
- Q-learning trained for 600,000 ticks (seed 709).
- Matching actions across solvers in 29/30 states.
- Q-learning visited 90/90 state-action pairs.

## Value iteration 0 (before the first update)

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 | 0 |

## Value iteration values after 141 sweeps

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 26.203 | 25.619 | 25.583 | 25.549 | 25.516 | 25.492 |
| 1 | 26.460 | 25.963 | 25.920 | 25.878 | 25.839 | 25.810 |
| 2 | 25.525 | 25.055 | 24.992 | 24.930 | 24.873 | 24.830 |
| 3 | 23.570 | 23.083 | 22.946 | 22.812 | 22.688 | 22.594 |
| 4 | 20.513 | 19.874 | 19.486 | 19.107 | 18.755 | 18.488 |

## Value iteration policy

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | C | E | E | E | E | E |
| 1 | E | E | E | E | E | E |
| 2 | E | E | E | E | E | E |
| 3 | E | E | E | E | E | E |
| 4 | C | C | C | C | C | C |

## Q-learning values

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 27.136 | 25.734 | 25.327 | 25.543 | 25.508 | 25.624 |
| 1 | 26.694 | 26.325 | 26.106 | 26.046 | 25.733 | 26.121 |
| 2 | 26.044 | 25.455 | 24.788 | 24.669 | 25.295 | 24.682 |
| 3 | 24.238 | 23.303 | 22.817 | 22.695 | 22.927 | 22.456 |
| 4 | 21.124 | 20.332 | 19.778 | 19.229 | 18.923 | 18.125 |

## Q-learning policy

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | E | E | E | E | E | E |
| 1 | E | E | E | E | E | E |
| 2 | E | E | E | E | E | E |
| 3 | E | E | E | E | E | E |
| 4 | C | C | C | C | C | C |
