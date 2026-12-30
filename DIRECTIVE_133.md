# Directive 133: what is computing worth, and where should it be spent? Answered from the evidence so far
Report of 30 December 2026. No new experiment and no new calculation; it puts finished tests beside the questions of the directive. Written by an AI session of this project and criticised by a second one: an internal check. "Planned" means that the plan was locked before the test, "first look" and "exploratory" that it was not. "Internal" means that a reader cannot check it. The sorting was made after seeing the results. Units differ between tests, so only the direction can be compared.

**A system that spends its computing better from generation to generation is not shown.** Single rules for spending were tested, one at a time, mostly on made-up problems. The clearest lessons: more computing helps by less each time and was not shown to help on foreign problems; plain spending rules are hard to beat; and several of our gains were not tested against a rival with the same processor time.

## 1. What more computing buys
| Test | Result |
|---|---|
| [scaling study](scaling-study-2026-12-28), planned, at home | waste 4.04% with 250 candidates, 3.02% with 1,000, 1.99% with 4,000, 1.61% with 16,000; **the last doubling saved 0.14 points** |
| the same, foreign worlds | 16 times the computing: not shown (32 to 28 tasks, p = 0.058 after correction); the best result was worse than a simple rule on 60 of 60 tasks |
| a head start by earlier improvement, same study, only a look | 0.29 points ahead at 1,000 candidates, nothing (-0.02) at 8,000 |
| [growing knowledge in 45 worlds](compounding-45-worlds-2026-12-29) | +3.2 of 100 over one hand-over; **a rival with 35% more computing did as well on new problems (0.0)**; on the learning problems growing knowledge stayed ahead (+9.2) |

So a gain "through knowledge" can be the same size as a gain through some more computing. Whoever claims the first has to test the second.

## 2. Where to spend it
| Rule | Against | Result | |
|---|---|---|---|
| one long search | eight short ones, equal computing ([scaling](scaling-study-2026-12-28)) | 0.32 points better, 52 of 60 tasks | planned |
| many candidates, short exam | a quarter of them, four times the exam | 0.89 points better, 56 of 60 tasks | planned |
| racing (drop the weak early) | CAIN's search for its own settings ([five tests](five-tests-no-compounding-2026-12-29)) | **racing better in 47 of 48 chains**, random search in 46 | planned, against us |
| stop an exam when more information does not pay ([exam](when-to-stop-an-exam-2026-12-29)) | a fixed exam; two simple limits | +0.0028; not shown (-0.0002) | planned |
| the same, learning the noise | the two limits | +0.0037 (+0.0027 to +0.0046); worse than never changing anything in 3 of 6 situations | planned |
| choose experiments by expected information ([causes](finding-causes-exam-2026-12-29)) | chance; a fixed order | error -0.0133 and -0.0115, better | planned |
| a **learned** rule for that | the textbook rule | not shown (+0.0048, -0.0012 to +0.0108) | planned |
| choose experiments by evidence ([offline](offline-experiments-2026-12-27)) | a schedule | +0.0061, below the 0.01 called worthwhile; plain greedy choice did as well | planned |
| choose which answers to check ([checks](which-answers-to-check-2026-12-29)) | chance | flights +3.66 points, stocks -0.18: not supported in both | planned, real data |
| choose the next skill ([real series](experience-on-real-series-2026-12-30)) | equal shares | no rule better beyond doubt | first look, real data |
| pay only for useful advice ([advisers](advisers-with-common-errors-2026-12-29)) | always the best few | +0.024 and +0.017 points per question | planned |
| schedules designed before the run ([schedules](designed-schedules-2026-12-29)) | a tuned rule | cost 0.92 (0.88 to 0.96) | planned |
| swap a running job for a better one ([job queue](job-queue-unknown-times-2026-12-29)) | the textbook rule without swaps | +0.046 and +0.041 of the value in time, more machine time wasted | planned |
| our elaborate queue rule | the textbook rule with swaps | **worse in the known kind** (-0.004, -0.006 to -0.002); not shown in the other | planned |
| learned running times; learned machine speeds | the stated times; not learning | +0.000 and -0.005 (worse in the other kind); not shown | planned |
| a learned chooser while running | a simple fixed rule | not shown (1.04, 0.94 to 1.16) | planned |

**Reading, not tested:** a textbook rule or a plan made before the run often did as well as something that learns a rule while running. Exceptions we found, all small: paying only for useful advice, learning the noise of an exam, and a learned search against the original at equal computing (+0.0186, +0.0139 to +0.0233, exploratory, [registry](REGISTRY.md)).

## 3. Is a group worth its price?
- Search methods: [an adapting coordinator](coordination-and-memory-2026-12-29) was not shown better than the best single method at equal work (-0.039, -0.131 to +0.052, minus is better). [No honest team](offline-experiments-2026-12-27) beat one searcher (first look).
- Advisers who are paid for each answer: the best few beat the one expert, +0.055 and +0.034 points per question.
- Three rovers against one with all their experience: not shown in the known kind, barely better in the harder one.
- **Not priced:** [two parts together](DIRECTIVE_122.md) used about a third more processor time than the better one alone, and that rival with more time was never run.

## Gates
| Gate | State | Why |
|---|---|---|
| G1 measures all resources | PARTIAL | processor time or counted steps for single tests; memory, network, money and the AI coding sessions that wrote everything were not recorded in one place. **The full cost of our research has never been added up** |
| G2 adaptive allocation | PARTIAL, mixed | gains: +0.0037 exam points, +0.024 for paid advice; not shown: the learned chooser, the next skill, the checks in both worlds |
| G3 economics of the group | PARTIAL, advisers only | gain for paid advisers; not shown for teams of searchers and the coordinator |
| G4 long-term investment | NOT RUN | nearest: knowledge handed on, which more computing equalled |
| G5 improves its own spending | NOT RUN as asked | nearest planned test: CAIN's search for its own settings lost to racing and to random search; it looked for settings of a program, not for a better way to spend |
| G6 better than frozen baselines at equal cost | PARTIAL | some rows of part 2; several of our gains elsewhere had unequal processor time |
| G7 attacks on budgets | PARTIAL | internal: tests with used-up budgets, eight processes asking at once, and values that are no number, all by ourselves |
| G8 other fields | NOT RUN as asked | no spending rule was carried from one field to another. Nearest: choosing checks held in one of two real data sets; the designed schedules held on eight kinds never seen, same field |
| G9 checked independently | NOT RUN | |
| G10 second order | NOT RUN | independent scientific replications: 0 |

None of the twelve files of the directive was made as an empty shell, and no resources were bought or started for this report.

## What would help
**Cheap and useful at once:** every future test should state the processor time of each arm, and a claimed gain should face its rival with the same time. This is a rule for our work, no new engine.
**Open question:** how much of our gains at equal steps remains at equal processor time? Not tested, except in the 45 worlds, where nothing remained on new problems.

**The states:** PARTIAL: something is shown, the rest is missing. FAIL (not shown): tried, and the hoped-for result was not found. NOT RUN: not tested.

RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED. Independent replications: 0.
