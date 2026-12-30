# Directive 131: noticing change, adapting and reorganising, answered from the evidence so far
Report of 30 December 2026. **No new experiment and no new calculation.** It puts finished tests beside the questions of the directive. Written by one AI session, criticised by a second one: an internal check.

**A system that watches its surroundings, reorganises itself and gets better at that over generations is not shown.** The parts tested are separate small programs with mostly known methods. These tests were never joined into one system.

**What the tests say together: some changes can be noticed well. Recognising an old situation helps. In really new situations no advantage over refusing to answer was shown, and rearranging the methods while they run was not shown to beat the best simple rival, with one exception: a fixed switch between two packing rules, in a small task.** I grouped the tests after seeing the results. Related pages: [115, unfamiliar conditions](DIRECTIVE_115.md) and [117, connected systems](DIRECTIVE_117.md); what stands there is only named here. New on this page: the tests of noticing, of choosing again while running, and of staying stable, side by side.

## 1. Noticing that something changed
| Test | Result | |
|---|---|---|
| [A simulated copy of a job system](digital-twin-real-job-queues-2026-12-30): does it notice a part it does not know? | alarm in 24 of 24 such systems, in 0 of 72 others | exploratory, one size of pause |
| The same: does a quiet alarm mean good forecasts? | no: 0.51, where 0.50 is chance | exploratory |
| [Warning signs before a poor forecast](experience-on-real-series-2026-12-30), real records | -1.6% (-7.3 to +4.2) against the usual sign | first look, not shown |
| The same: automatic repair of bad last values | helps with large planted faults; **harms clean data,** error 1.196 against 1.144 | exploratory |

The intervals on this page have different widths: 95% for the twin and the real records, 97.5% to 99% elsewhere. Do not compare how wide they are.

## 2. Adapting to it
| Test | Against | Result | |
|---|---|---|---|
| [An agent whose conditions change without notice](changing-conditions-digits-2026-12-30), planned: over everything | starting again after an alarm | +0.094 (+0.080 to +0.107) points per answer | supported |
| the same: an old condition returns | remembering without looking | +0.627 (+0.522 to +0.732) | supported |
| the same: an old condition returns | a simple known rule | +0.038 (-0.015 to +0.091) | not shown |
| **the same: a really new condition** | **refusing every question** | **-0.018 (-0.054 to +0.018)** | **not shown;** clearly worse if a wrong answer costs 3 |
| [Stopping an exam at the right time](when-to-stop-an-exam-2026-12-29), learning the noise | two tuned limits | +0.0037 (+0.0027 to +0.0046) | supported, small; worse than never changing anything in 3 of 6 situations |
| [A planner that notices change](strong-rivals-2026-12-29), twelve projects | textbook methods | 97.8% against 98.0% of the possible money | exploratory, not shown |

## 3. Rearranging the methods
| Test | Against | Result | |
|---|---|---|---|
| [A coordinator that adapts](coordination-and-memory-2026-12-29), planned, minus is better | plain rotation | -0.152 (-0.246 to -0.058) | supported |
| the same | the best single method; a learned fixed plan | -0.039 and -0.025, see [117](DIRECTIVE_117.md) | not shown |
| Search methods that hand solutions on, same test | the same without handing on | -0.208 (-0.344 to -0.073) | supported |
| [Choosing again after each step](look-ahead-packing-2026-12-29), planned, minus is better | choosing once | -0.60 (-1.11 to -0.09), second set -0.27 (-0.76 to +0.23) | not shown on the second set |
| [A learned chooser](designed-schedules-2026-12-29) of solving methods, new kinds of problems, planned, below 1 is better | a simple fixed rule | cost 1.04 (0.94 to 1.16) | not shown |
| the same: giving up a choice that takes far too long | sticking to it | cost 0.77 (0.66 to 0.88) | supported |
| the same | its own stated confidence | too sure by +0.151 (+0.105 to +0.201) | against us |
| [A twin that picks its own structure](digital-twin-real-job-queues-2026-12-30), minus is better | the simplest twin | +0.074 (-0.019 to +0.167); helps where jobs slow each other down, -0.262 (-0.424 to -0.100); **with an unknown part +0.625 (+0.488 to +0.763), harm** | exploratory |
| [A small switch between two packing rules](small-switch-and-learning-2026-12-29), planned | best fit, a known rule | -1.33 points of waste; on kinds never seen -0.97 (-1.25 to -0.69) | supported |

**Two planned gains were found on kinds never seen:** the switch above and [solving schedules found by a search](designed-schedules-2026-12-29), at 0.86 to 0.93 of the cost of four rivals. Both are fixed rules that a search found, not systems that reorganise themselves.

## 4. Staying stable
- **Crashes:** in [20,000 simulated missions](missions-that-survive-crashes-2026-12-29) one way of going on never did anything irreversible twice. It asked a person in 43.9%.
- **Forgetting:** a small learner lost 0.585 points on earlier tasks; ten kept examples per task saved [0.312 (0.243 to 0.384)](small-switch-and-learning-2026-12-29).
- **Not tested:** swinging back and forth, adapting too much, and errors that add up over a long time.
- **Failures that spread** were tested in simulated networks only, see [117](DIRECTIVE_117.md).

## Gates
| Gate | State | Why |
|---|---|---|
| G1 watches its surroundings | PARTIAL | one kind of unknown part noticed, exploratory, one size of pause; warnings on real records not shown; nothing watches continuously |
| G2 adapts its thinking | PARTIAL | +0.094 against starting again, supported; -0.018 against refusing everything in really new conditions, not shown |
| G3 reorganises itself | FAIL (not shown) | tested was only a program that switches between given methods, never a system that rebuilds itself. The coordinator was better than plain rotation, not shown against a fixed plan or the best single method; the learned chooser not shown against a simple rule. Handing solutions on helps, and so does the small switch against best fit, but both are fixed rules |
| G4 the whole system adapts together | NOT RUN | a local loop joins four of our components; nobody has tested whether they adapt together |
| G5 gets better at adapting | NOT RUN | |
| G6 adapts in another field | FAIL (not shown) | first look: experience from one real data set [helped in 26 of 42 pairs](experience-on-real-series-2026-12-30) and raised the error by up to 19% in others; the same as G3 in [115](DIRECTIVE_115.md) |
| G7 withstands false signals | NOT RUN as asked | nobody attacked the noticing. Nearest: [one member that lies](one-liar-in-a-team-2026-12-30), one kind of lie: checking against believing all +0.044 in the known kind of world, supported; -0.011 in the harder kind, not shown |
| G8 stable over a long time, at fair cost | NOT RUN as asked | nearest: crashes and forgetting, see 4 |
| G9 checked independently | NOT RUN | nobody outside |
| G10 five generations | NOT RUN | |

**The states:** PARTIAL: some evidence, not all that the gate asks for. FAIL: tested, an advantage was not shown. NOT RUN: not tested.

**Permission:** none of the tests in parts 1 to 3 used a permission step, so they say nothing about it. Nothing that adapted there was put to use.

## Open question
Can a program tell "new" from "known but changed" early enough to refuse at the right moments? In our planned test it could not do so well enough.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
