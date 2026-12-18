# Model 1 results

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
| Uniformization rate | 5 |

## Solver summary

- Value iteration converged in 70 sweeps (tolerance 0.001).
- Q-learning trained for 3,000,000 ticks (seed 709).
- Matching actions across solvers in 41/42 states.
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

## Value iteration values after 70 sweeps

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 19.199 | 16.479 | 15.781 | 15.723 | 15.696 | 15.696 |
| 1 | 18.348 | 16.041 | 15.445 | 15.371 | 15.337 | 15.337 |
| 2 | 17.171 | 14.843 | 14.233 | 14.115 | 14.059 | 14.059 |
| 3 | 15.493 | 12.948 | 12.150 | 11.931 | 11.829 | 11.829 |
| 4 | 13.235 | 10.416 | 9.180 | 8.749 | 8.550 | 8.550 |
| 5 | 10.310 | 7.123 | 5.277 | 4.410 | 4.008 | 4.008 |
| 6 | 6.635 | 2.966 | 0.335 | -1.428 | -2.245 | -2.245 |

## Value iteration policy

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | C | C | E | E | E | E |
| 1 | E | E | E | E | E | E |
| 2 | C | E | E | E | E | E |
| 3 | C | C | E | E | E | E |
| 4 | C | C | E | E | E | E |
| 5 | C | C | E | E | E | E |
| 6 | C | C | C | C | D | D |

## Q-learning values

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 19.097 | 16.364 | 15.929 | 15.804 | 15.736 | 15.613 |
| 1 | 18.309 | 16.019 | 15.646 | 15.643 | 15.398 | 15.282 |
| 2 | 17.108 | 15.185 | 14.484 | 14.160 | 14.124 | 13.957 |
| 3 | 15.640 | 13.188 | 12.302 | 11.927 | 11.803 | 11.774 |
| 4 | 13.546 | 10.538 | 9.296 | 8.660 | 8.403 | 8.440 |
| 5 | 10.340 | 7.173 | 5.316 | 4.234 | 3.721 | 3.894 |
| 6 | 6.645 | 2.991 | 0.383 | -1.847 | -3.310 | -2.227 |

## Q-learning policy

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | C | C | E | E | E | E |
| 1 | C | E | E | E | E | E |
| 2 | C | E | E | E | E | E |
| 3 | C | C | E | E | E | E |
| 4 | C | C | E | E | E | E |
| 5 | C | C | E | E | E | E |
| 6 | C | C | C | C | D | D |
