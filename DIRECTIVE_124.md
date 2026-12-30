# Directive 124: does the system know itself? Answered from the evidence so far
Report of 30 December 2026. It adds no new test; it puts finished tests beside the questions of the directive. Written by an AI session of this project and criticised by a second one: an internal check. "First look" means exploratory, without a locked plan. "Internal" means that the data are not public, so a reader cannot check that part.

**Knowing itself, and getting better at it over generations, is not shown, and no gate is complete.** Stated sureness was often worse on new or real problems, clearly so in two planned tests. In a made-up world, a record of how good its sources are did help a program to know when to answer.

## Stated sureness, measured on both sides
| Test | Familiar | New or real |
|---|---|---|
| [a learned chooser of solving methods](designed-schedules-2026-12-29/choose/RESULT.md) (planned) | says 86%, right in 92% | **too sure by 0.151** (0.105 to 0.201). Low sureness warned hardly at all: 0.546, where 0.5 is chance (0.815 at home) |
| [a program that finds equations](repair-questions-and-real-forecasts-2026-12-29) (planned) | doubt separates bad forecasts: 0.926 (0.856 to 0.975) | real El Nino records: 0.431 (0.350 to 0.539), **no warning shown** |
| [running times of a job queue](job-queue-unknown-times-2026-12-29), 80% ranges | held 81% to 83% | held 74% to 78%, a slip rather than a failure |

The rows were sorted into familiar and new after the results were seen. In simulation the equation program also noticed trouble on systems whose form it cannot express, so new does not always mean blind.

**One side only, so no comparison:** 80% ranges for [a real server](small-switch-and-learning-2026-12-29/forecasts/RESULT.md) held 66% to 67% with a fixed width, and 80.1%, 80.0% and 74.3% when they corrected themselves. [Mixtures of forecasts](forecast-mixtures-2026-12-30) on real series: 67% to 89%. [Digital twin](digital-twin-real-job-queues-2026-12-30), 95% range: 64% (first look).

**The AI agent that writes the tests is not a part of CAIN-42.** Its [54 forecasts](forecasts-against-outcomes-2026-12-29) were too careful on made-up problems (expected 73%, 84% came true) and far too hopeful on real records (expected 51%, 0 of 9 came true; nine tests from three experiments).

## Does knowing its doubt lead to better decisions?
| Use | Result |
|---|---|
| [record of how good each source is](memory-of-sources-2026-12-29) (first look, made-up world) | **+0.062 and +0.054 points per fact** in two runs. It helped to know when to answer, hardly what the answer is. All raw statements at once were better still |
| [doubt about inherited causes](finding-causes-exam-2026-12-29) | planned: wrong knowledge handed on with doubt cost +0.0050 (-0.0018 to +0.0118), under the limit of 0.02. Without doubt it cost 0.0631 (beside the planned tests) |
| [one well-chosen question before a repair](repair-questions-and-real-forecasts-2026-12-29) | supported: +10.6 points (+4.2 to +17.6) against a random question. The answers came from the original function, not from a person |
| [stopping a choice that runs far too long](designed-schedules-2026-12-29/choose/RESULT.md) | supported: 0.77 (0.66 to 0.88) of the cost of sticking to it |
| [correcting the advisers' stated sureness](advisers-with-common-errors-2026-12-29), together with their common errors | better than corrected sureness alone (+0.085), **worse than common errors alone** |
| [five signs that warn of a poor forecast](experience-on-real-series-2026-12-30) (first look) | not shown: -1.6% (-7.3 to +4.2) |
| [looking first whether stored knowledge fits](changing-conditions-digits-2026-12-30) (planned) | really new conditions: no better than refusing everything, -0.018 (-0.054 to +0.018). **When a wrong answer costs 3: worse,** -0.377 (-0.465 to -0.288) |
| better refusing in that same world (first look, internal) | three rules tried in one setting: no gain |
| [a small trial before carrying knowledge over](experience-on-real-series-2026-12-30) (first look) | noticed 15 of 16 harmful pairs, with 11 false alarms among 26 helpful ones |

**A reading, not a test:** what brought new information (a trial, a question, the clock) helped more often than a program's statement about itself. The two were never compared at equal cost.

## Gates
| Gate | State | Why |
|---|---|---|
| G0 starting state | PARTIAL | parts and versions are mapped (internal); abilities were not measured on common tasks |
| G1 self-model based on evidence | PARTIAL | internal: a description of 23 parts. **It was written by a session, not by the system** |
| G2 knows the limits of its abilities | PARTIAL | some help in known made-up worlds; not shown in really new conditions |
| G3 sureness that is right | PARTIAL | holds in some settings, fails in others |
| G4 finds the causes of its own errors | NOT RUN | AI critics [found 22 of 22 planted errors](self-critic-test-2026-12-29) in studies of others, as a simple program did. That is another question |
| G5 corrects itself on new tasks | PARTIAL | the [repair test](repair-questions-and-real-forecasts-2026-12-29) corrects the code of others, with single planted errors |
| G6 chooses its strategy | FAIL (advantage not shown) | the [learned chooser](designed-schedules-2026-12-29/choose/RESULT.md) cost 1.04 (0.94 to 1.16) of a simple rule |
| G7 more reliable decisions through it | PARTIAL | the first three rows of the second table, all on made-up problems or real functions with planted errors |
| G8 hands its self-knowledge on | NOT RUN | |
| G9 gets better at knowing itself | NOT RUN | |
| G10 repeated by outsiders | NOT RUN | |

**Open question:** does a small trial tell better than stated sureness when a program is wrong on new kinds? Not tested.

**The states:** PARTIAL: something is shown, the rest is missing. FAIL (advantage not shown): tested, and the hoped-for advantage was not found; that does not prove there is none. BLOCKED: no suitable task is known. NOT RUN: not tested.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
