# Directive 130, answered from the evidence so far: concepts, building from known parts, and carrying over to the unfamiliar
Report of 30 December 2026. It adds no new test; it puts finished tests beside the questions of the directive. Written by an AI session of this project and criticised by a second one: an internal check. "First look" or "exploratory" means without a locked plan. "Internal" means that the data are not public, so a reader cannot check that part.

**Not demonstrated: a system that forms concepts of its own and gets better at it over generations.** What exists: parts of solved problems are stored and used again, and that helps on new problems of the same family; but a textbook method without any learning solves 86 to 87 of 100 of them, our best method 54. Beyond that the results are mixed: some gains, some losses, several not shown.

## What was carried over
**It helps near home and is mixed beyond.** I grouped the rows after seeing the results and the units differ, so the groups are no order of distance.
| Where it was used | Test | Result |
|---|---|---|
| **new problems, same kind** | parts of solved circuits, stored and well chosen ([two abilities](two-abilities-2026-12-29), planned) | 54.2 of 100 solved, against 15.6 without; stored parts **drawn by chance brought nothing** (-0.3, -2.6 to +1.9) |
| | handed on after every round, against once ([compounding 45 worlds](compounding-45-worlds-2026-12-29), planned) | +3.2 of 100 (0.7 to 5.6); **a rival with 35% more computing did as well (0.0)** |
| | inherited arrows of cause ([finding causes exam](finding-causes-exam-2026-12-29), planned) | error -0.0460 (-0.0537 to -0.0384), better |
| **the same, but longer** | formulas made for 2,000 items, used on 5,000 ([search policy studies](search-policy-studies-2026-12-29), planned) | **lost** to the known rules by 0.33 to 0.75 points |
| **the same, in other words** | improved improver on a wording it had never seen ([second order audit](second-order-audit-2026-12-29), exploratory) | **exactly 0.000 in 40 of 40 campaigns** |
| **kinds not seen, same field** | a switch between packing rules ([small switch and learning](small-switch-and-learning-2026-12-29), planned) | -0.97 points of waste (-1.25 to -0.69), better |
| | evolved solving schedules ([designed schedules](designed-schedules-2026-12-29), planned) | cost 0.86 to 0.93 of four rivals |
| | a learned way of making programs ([offline experiments](offline-experiments-2026-12-27), planned) | +0.0038 (+0.0033 to +0.0043), very small |
| | knowledge stored by the engine ([registry](REGISTRY.md), exploratory) | **harm:** -0.0141 (-0.0257 to -0.0025) |
| | lessons from other kinds of problems ([coordination and memory](coordination-and-memory-2026-12-29), planned) | not shown |
| | more varied experience ([designed schedules](designed-schedules-2026-12-29), planned) | not shown: 0.93 (0.82 to 1.05) |
| **foreign worlds, same field** | checked findings ([feedback study](feedback-study-2026-12-28), planned) | +0.59 points (+0.46 to +0.71), nearly all from one of two worlds |
| | best result of a long search ([scaling study](scaling-study-2026-12-28), planned) | **worse than a known rule on 60 of 60 tasks** |
| | improved improver ([improver lines](improver-lines-2026-12-28), planned) | not shown: +0.111 (-0.018 to +0.241) |
| | keeping an archive ([archive study](archive-study-2026-12-28), planned) | not shown: +0.27, p = 0.063 after correction |
| **another field** | packing formula used for scheduling (run 5, planned) | **0 wins, 20 losses** against the textbook rule (each task averaged over two worlds; in the milder one alone 8 wins of 20) |
| | CAIN's rule for choosing parents, on scheduling (run 4) and knapsack (run 7), planned | one of seven tests decided; 0 of 7. Run 4 has a weakness we found ourselves: its archive sorted by the score. Runs 4, 5, 7 are public in [their own repository](https://github.com/cainstudio/cain-42-parent-selection-comparison) |
| **real records** | experience from one other data set ([experience on real series](experience-on-real-series-2026-12-30), exploratory) | helped in 26 of 42 pairs; error up to 19% higher in others |

## Putting parts together: the results against us
All from [offline experiments](offline-experiments-2026-12-27), kinds of choice tasks. Without them the circuit rows would look like the rule; they are one kind of made-up problem.
| Question | Result |
|---|---|
| judging parts by their context (exploratory) | no gain shown |
| repaired reuse of parts in the whole engine (exploratory) | not shown: +0.0007 (-0.0032 to +0.0045) |
| does a mechanism foretell what a part does on unseen kinds? (planned) | not shown, p = 0.25 |
| joining two programs so that only legal ones result, against not joining (counted afterwards) | **worse:** -0.0134 (-0.0209 to -0.0058) |

- **Reuse needs choosing.** The same store helped or did nothing, depending on whether the right part was found.
- **The parts were cut out by a rule we wrote.** No program decided what a useful concept is, gave it a meaning, or noted where it does not apply.
- **A textbook method needs none of this:** a decision diagram solved 86 to 87 of 100 of the same circuit problems without learning, our best method 54.

## Gates
| Gate | State | Why |
|---|---|---|
| G1 forms concepts by itself | FAIL (not shown) | parts were cut by a rule we wrote. Nearest try: foretelling what a part does on unseen kinds, without success |
| G2 levels of abstraction | NOT RUN | |
| G3 new solutions from known parts | **NOT RUN as asked**: no combinations were held out | nearest: the first two rows, one kind of circuit in which problems share parts by construction. Nothing shows that parts work together in pairs never seen, which is what the directive asks for |
| G4 carries structure to another field | FAIL (not shown) | three planned tests between fields: 0 wins and 20 losses, one of seven, 0 of 7. The one with one of seven (run 4) has a known weakness: its archive sorted by the score, which may have held our rule back |
| G5 gets better at abstracting | NOT RUN | nearest: the learned way of making programs, very small, no growth over generations shown |
| G6 unfamiliar tasks | PARTIAL, mixed | a gain: -0.97 points of waste on packing kinds not seen; a loss: worse than a known rule on 60 of 60 tasks in foreign worlds; several not shown |
| G7 withstands counterexamples | NOT RUN | nearest: a check of the meaning of rules sees the form only: the same rule in other words set off an alarm in 300 of 300 ([rule through translations](rule-through-translations-2026-12-30)) |
| G8 cost, and keeping old abilities | PARTIAL | ten kept examples saved 0.312 (0.243 to 0.384) points of what was forgotten; cost: see the rival with 35% more computing |
| G9 independent check | NOT RUN | |
| G10 five generations | NOT RUN | independent scientific replications: 0 |

The twelve parts of the inheritance list and the "universal representation" were not built.

**Open question:** do parts work together in pairs that were never shown together, better than the textbook method for that problem? Not tested.

**The states:** PARTIAL: something is shown, the rest is missing. FAIL (not shown): tried or looked for, and the hoped-for result was not found; that does not prove there is none. NOT RUN: not tested.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
