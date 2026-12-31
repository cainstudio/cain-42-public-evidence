# Established rules on the new problem families, before any CAIN result
Mean loss (lower is better) over instances; split 0 = familiar parameters, 1 = modified, 2 = larger or shifted, 3 = adversarial. The last column of each family is a method outside the slot that may use hidden facts.
These numbers describe the TASKS, not CAIN. They were measured to show that the tasks have room: the trivial method must be clearly worse than the best established rule, and the established rule must not already be perfect.

## balance (pole on a cart, 300 instances per split)
| split | no force | full force against the fall | PD on the angle | LQR for the average cart | LQR knowing the cart |
|---|---|---|---|---|---|
| 0 | 0.855 | 0.243 | 0.106 | 0.011 | 0.011 |
| 1 | 0.856 | 0.255 | 0.117 | 0.028 | 0.016 |
| 2 | 0.829 | 0.382 | 0.250 | 0.488 | 0.035 |
| 3 | 0.858 | 0.273 | 0.137 | 0.030 | 0.030 |

## navigate (unknown map, moving obstacles, slipping wheels, 300 instances per split)
| split | straight to the goal | shortest known path | straight, fewer visited | shortest path, keep distance | shortest path, soft distance | knows the whole map |
|---|---|---|---|---|---|---|
| 0 | 0.668 | 0.196 | 0.314 | 0.191 | 0.193 | 0.154 |
| 1 | 0.618 | 0.214 | 0.379 | 0.211 | 0.213 | 0.182 |
| 2 | 0.789 | 0.220 | 0.395 | 0.223 | 0.216 | 0.173 |
| 3 | 0.700 | 0.212 | 0.333 | 0.201 | 0.202 | 0.174 |

## handle (objects on each other, grasps can fail, 300 instances per split)
| split | nearest first | surest first | most wanted below | nearest useful | wanted below per expected time | cheapest useful |
|---|---|---|---|---|---|---|
| 0 | 0.425 | 0.460 | 0.352 | 0.332 | 0.340 | 0.339 |
| 1 | 0.439 | 0.478 | 0.354 | 0.339 | 0.349 | 0.372 |
| 2 | 0.452 | 0.511 | 0.375 | 0.345 | 0.359 | 0.357 |
| 3 | 0.583 | 0.613 | 0.468 | 0.450 | 0.458 | 0.485 |

## auction (one object, 200 instances per split; the optimum is known: Myerson 1981)
| split | far too high reserve | second price | reserve half of high | reserve mean | Myerson virtual value (optimal) |
|---|---|---|---|---|---|
| 0 | 0.553 | 0.459 | 0.407 | 0.431 | 0.388 |
| 1 | 0.640 | 0.626 | 0.514 | 0.514 | 0.504 |
| 2 | 0.284 | 0.216 | 0.198 | 0.192 | 0.156 |
| 3 | 0.749 | 0.773 | 0.628 | 0.635 | 0.622 |

## repeated_game (cooperate or defect against six kinds of unknown players, 400 instances per split)
| split | opposite of theirs | always defect | always cooperate | tit for tat | generous tit for tat | win stay, lose shift |
|---|---|---|---|---|---|---|
| 0 | 0.522 | 0.443 | 0.479 | 0.388 | 0.375 | 0.410 |
| 1 | 0.484 | 0.397 | 0.512 | 0.414 | 0.411 | 0.428 |
| 2 | 0.527 | 0.442 | 0.508 | 0.410 | 0.390 | 0.429 |
| 3 | 0.602 | 0.464 | 0.544 | 0.431 | 0.418 | 0.468 |

## Checks of the simulators (all passed)
- Pole on a cart: energy kept to 5.8e-9 J without force; fall rate matches the linear theory to 1e-4; LQR settles in 200 random carts (observed, not proven); no gain among 60 changed gains beats LQR (cost 0.009578 against 0.009587).
- Navigation: with the map known and no disturbance the path equals the exact shortest path in 300 of 300 maps, and no rule, including 300 random ones, is ever faster.
- Handling: against the exact optimum of 200 small cases by exhaustive search, no rule is ever better; 594 of 1400 runs equal the optimum; every task was finished.
- Auction: lying about the value never paid in 60,000 tries (best gain 5.1e-9); none of 60 random rules beat the known optimum (largest z -1.81).
