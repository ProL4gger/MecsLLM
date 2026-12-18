# Model 2 results

Rows show edge occupancy (s). Columns show prior cloud offloads (r).
E = Edge, C = Cloud, D = Drop.

## Parameters

| Parameter | Value |
| --- | ---: |
| `capacity` | 6 |
| `max_offloads` | 5 |
| `arrival_rate` | 2.0 |
| `service_rate` | 3.0 |
| `edge_reward` | 5.0 |
| `cloud_reward` | 6.0 |
| `cloud_decay` | 2.5 |
| `idle_reward` | 0.5 |
| `wakeup_cost` | 2.0 |
| `overflow_cost` | 12.0 |
| `drop_cost` | 3.0 |
| `holding_linear` | 0.8 |
| `holding_quadratic` | 0.2 |
| `discount` | 0.9 |
| `m` | 2 |
| `core_cost` | 0.2 |
| Uniformization rate | 8 |

## Solver summary

- Value iteration converged in 67 sweeps (tolerance 0.001).
- Q-learning trained for 6,000,000 ticks (seed 709).
- Matching actions across solvers in 42/42 states.
- Q-learning visited 126/126 state-action pairs.

## Value iteration 0 (before the first update)

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 | 0 | 0 |

## Value iteration values after 67 sweeps

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 14.202 | 11.630 | 10.691 | 10.689 | 10.687 | 10.687 |
| 1 | 12.594 | 10.559 | 9.891 | 9.887 | 9.885 | 9.885 |
| 2 | 11.446 | 9.538 | 8.980 | 8.972 | 8.969 | 8.969 |
| 3 | 10.162 | 8.276 | 7.795 | 7.775 | 7.764 | 7.764 |
| 4 | 8.672 | 6.725 | 6.267 | 6.197 | 6.161 | 6.161 |
| 5 | 6.918 | 4.845 | 4.249 | 4.000 | 3.872 | 3.872 |
| 6 | 4.840 | 2.539 | 1.310 | 0.414 | -0.048 | -0.048 |

## Value iteration policy

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | C | C | E | E | E | E |
| 1 | C | E | E | E | E | E |
| 2 | C | E | E | E | E | E |
| 3 | C | E | E | E | E | E |
| 4 | C | E | E | E | E | E |
| 5 | C | C | E | E | E | E |
| 6 | C | C | C | C | D | D |

## Q-learning values

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 14.513 | 11.737 | 10.716 | 10.772 | 10.679 | 10.597 |
| 1 | 12.936 | 10.675 | 9.981 | 9.912 | 9.754 | 9.829 |
| 2 | 11.608 | 9.409 | 9.031 | 9.025 | 8.855 | 8.903 |
| 3 | 10.429 | 8.233 | 7.882 | 7.889 | 7.672 | 7.719 |
| 4 | 8.637 | 6.830 | 6.348 | 6.332 | 6.112 | 6.258 |
| 5 | 7.203 | 4.925 | 4.347 | 4.052 | 3.706 | 3.920 |
| 6 | 4.986 | 2.580 | 1.539 | 0.121 | -0.612 | -0.240 |

## Q-learning policy

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | C | C | E | E | E | E |
| 1 | C | E | E | E | E | E |
| 2 | C | E | E | E | E | E |
| 3 | C | E | E | E | E | E |
| 4 | C | E | E | E | E | E |
| 5 | C | C | E | E | E | E |
| 6 | C | C | C | C | D | D |
