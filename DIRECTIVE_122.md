# Directive 122, answered from the evidence so far: do new abilities appear when parts are combined?
Report of 30 December 2026. It adds no new test; it puts finished tests beside the questions of the directive and adds one new look at finished rows. Written by an AI session of this project and criticised by a second one: an internal check. "First look" or "exploratory" means without a locked plan. "Internal" means that the data are not public, so a reader cannot check that part.

**A genuinely new, emergent ability is NOT demonstrated. In two made-up worlds two parts together gave more than the sum of their single gains, both times for a reason known beforehand.**

## New look: learning and planning again, in the grid world ([rows and check](two-parts-together-2026-12-30); exploratory, 1,000 worlds of each kind, 99%)
| Points per mission | Known kind | Harder kind |
|---|---|---|
| neither | -0.049 | -0.201 |
| learning the ground alone | -0.001 (-0.007 to +0.005) | **-0.021 (-0.028 to -0.015), harm** |
| planning again alone | +0.368 (+0.347 to +0.388) | +0.136 (+0.117 to +0.156) |
| both, against the better single part | +0.113 (+0.098 to +0.128) | +0.046 (+0.033 to +0.060) |
| **more than the sum** | **+0.114 (+0.099 to +0.129)** | +0.068 (+0.053 to +0.082) |
| the same for goals reached, log odds | +0.233 (+0.176 to +0.295) | **+0.029 (-0.050 to +0.103), not shown** |

- **What was learned is only of use to an agent that can act on it.** That is the reason, it is a textbook fact, and it was built in.
- In the harder kind the result depends on the scale: no more goals, only fewer forbidden cells; a third of "more than the sum" is there because learning alone does harm.
- **Floor:** without planning again only 9% (known) and 3% (harder) of goals are reached, so learning alone could hardly show a gain. That touches "more than the sum" in points as well, not only on the log odds scale.
- **Not at equal computing:** both together need 5.0 against 3.8 ms in the known kind and 5.5 against 4.0 in the harder one, and planning again with 30% more computing was not run. In the test of two abilities the pair used 6% more than the better part alone, also not tested. So for neither example do we know whether the pair beats the better part at the same price.

## All tests of joined parts we know
| Result | Test | Number |
|---|---|---|
| more than the sum | [two abilities](two-abilities-2026-12-29), planned: building on knowledge + choosing it | +10.8 points of 100 (+7.5 to +14.1); a textbook method solves 86.4, ours 54.2 |
| more than the sum | the look above, exploratory | see above |
| not shown | [search policy studies](search-policy-studies-2026-12-29) | +0.051 (-0.004 to +0.106) |
| not shown | [offline experiments](offline-experiments-2026-12-27), reuse + repair | +0.0007 (-0.0032 to +0.0045) |
| worse than the better part | [advisers with common errors](advisers-with-common-errors-2026-12-29), sureness added to common errors | -0.013 and -0.007, beside the plan |
| worse | [offline experiments](offline-experiments-2026-12-27), crossover with only legal programs, against no crossover | -0.0134 (-0.0209 to -0.0058), counted afterwards |
| whole against best part: not shown | [coordinator](coordination-and-memory-2026-12-29) -0.039 (-0.131 to +0.052, minus is better); [seven forecasting methods](experience-on-real-series-2026-12-30) -1.1% (-9.7 to +7.4); [three rovers](agent-in-a-grid-world-2026-12-29) against one with equal experience, known kind | +0.013 (-0.014 to +0.040) for the rovers |

**Against the best single part, joining is mixed, also for parts that do the same job.** Planned tests with a gain: the best few advisers against the one expert (+0.055 and +0.034 points per question, [here](advisers-with-common-errors-2026-12-29)); search methods that hand solutions on, against the same rotation without it (-0.208, -0.344 to -0.073, minus is better); three rovers that share against three alone (+0.025 and +0.020 points per mission). Where the rival was stronger (best single search method, one rover with equal experience in the known kind) nothing was shown. So the strength of the rival may explain the split, not the kind of pair.

**What remains of the reading:** in both cases with more than the sum, one part makes something that only the other uses. That is nearly true by definition: a product nobody reads cannot help. It was also named after the results were seen. **A draft of this report said that two parts for the same job bring little or nothing; the tests above contradict that and it is withdrawn.**

## Gates
| Gate | State | Why |
|---|---|---|
| G0 starting state | PARTIAL | internal maps; Python only |
| G1 map of abilities | PARTIAL | internal: a table by an AI session, not a graph a program can use |
| G2 finds gaps by itself | NOT RUN | people and AI sessions found them |
| G3 controlled combination | PARTIAL | the 2 x 2 tests above |
| G4 repeatable gain from interaction | PARTIAL | one planned test and one exploratory look, in different worlds; neither was repeated |
| G5 a valid new hypothesis | PARTIAL | only the open question below; written by AI sessions, not by the system |
| G6 emergence survives strong rivals and removal of parts | FAIL (not shown) | the interaction is explained by how the parts were built; a textbook method beats the first example |
| G7 the group beats the best one | FAIL (not shown) | coordinator, forecasts, rovers |
| G8 abilities handed over generations | PARTIAL | see [Directive 120](DIRECTIVE_120.md), G7 |
| G9 gets better at finding combinations | NOT RUN | |
| G10 repeated outside, five generations | NOT RUN | independent scientific replications: 0 |

The twelve modules were not built: section 9 of the directive says to build only what is justified, and no gate fails for lack of a module.

**Open question:** does a joined pair beat its better single part at the same processor time, and by how much? Not tested.

**The states:** PARTIAL: something is shown, the rest is missing. FAIL (not shown): tried or looked for, and the hoped-for result was not found; that does not prove there is none. NOT RUN: not tested.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
