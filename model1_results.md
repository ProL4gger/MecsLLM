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

- Value iteration converged in 342 sweeps (tolerance 1e-39).
- Q-learning trained for 8,000,000 ticks (seed 709).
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

## Value iteration values after 342 sweeps

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 19.208 | 16.488 | 15.790 | 15.732 | 15.705 | 15.705 |
| 1 | 18.357 | 16.050 | 15.454 | 15.379 | 15.345 | 15.345 |
| 2 | 17.179 | 14.851 | 14.242 | 14.123 | 14.068 | 14.068 |
| 3 | 15.501 | 12.957 | 12.158 | 11.939 | 11.838 | 11.838 |
| 4 | 13.243 | 10.424 | 9.188 | 8.758 | 8.558 | 8.558 |
| 5 | 10.319 | 7.132 | 5.285 | 4.418 | 4.016 | 4.016 |
| 6 | 6.643 | 2.975 | 0.343 | -1.419 | -2.236 | -2.236 |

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
| 0 | 19.438 | 16.516 | 15.750 | 15.802 | 15.692 | 15.826 |
| 1 | 18.548 | 16.007 | 15.478 | 15.394 | 15.394 | 15.418 |
| 2 | 17.290 | 14.711 | 14.211 | 14.163 | 14.143 | 14.161 |
| 3 | 15.529 | 12.885 | 12.172 | 11.995 | 11.900 | 11.936 |
| 4 | 13.164 | 10.421 | 9.248 | 8.821 | 8.625 | 8.683 |
| 5 | 10.237 | 7.056 | 5.334 | 4.461 | 4.120 | 4.407 |
| 6 | 6.553 | 2.926 | 0.138 | -1.270 | -2.823 | -1.572 |

## Q-learning policy

| s / r | 0 | 1 | 2 | 3 | 4 | 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | C | C | E | E | E | E |
| 1 | E | E | E | E | E | E |
| 2 | C | E | E | E | E | E |
| 3 | C | C | E | E | E | E |
| 4 | C | C | E | E | E | E |
| 5 | C | C | E | E | E | E |
| 6 | C | C | C | C | D | D |
