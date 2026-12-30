# Directives 174 and 175: proof instead of tests, and causes of improvements
30 December 2026. Made-up tasks. Written and checked inside the project.

**40 of 40 examples passed is not proof: 586 of 71,799 accepted practice solutions (0.8%) were wrong on some input. Checked on every possible input, the results of the five-generation test stay the same.**

## 174: a new count and a planned test
The programs in our five-generation test work on 16-bit numbers, so there are only 65,536 possible inputs. [We tried all of them](passed-tests-not-proof-2026-12-30). For this small kind of program that settles correctness completely. It was not planned beforehand, and it assumes that our eight basic operations are written correctly. A second program by another session of this project gave the same 586 of 71,799 and the same exam numbers; it did not score the arm with more plain search.

**Practice tasks, all arms and worlds of cycle 1:** 15,703 different pairs of found and true program. 15,548 are equal on every input; 155 differ. In the nearest cases a program is wrong on only 2 of 65,536 inputs, which 40 examples nearly always miss.

**Exam after generation 5, 48 worlds:**

| Arm | Points, 40 examples | Points, all inputs | Wrong solutions |
|---|---|---|---|
| no learning | 20.9 | 20.7 | 11 of 980 |
| more plain search | 21.7 | 21.5 | 13 of 1,015 |
| starting anew | 34.1 | 33.5 | 26 of 1,600 |
| learning once from all data | 40.3 | 40.2 | 4 of 1,896 |
| **inheriting** | **69.2** | **69.0** | 7 of 3,261 |

| Planned test (99%) | As published | All inputs |
|---|---|---|
| against starting anew | +35.1 (+28.6 to +41.7) | +35.5 (+29.2 to +41.9) |
| against more search | +47.5 (+42.1 to +52.8) | +47.6 (+42.2 to +53.0) |
| against learning once | +28.9 (+23.5 to +34.3) | +28.8 (+23.3 to +34.4) |
| changing own settings | -0.2 (-1.4 to +1.0) | -0.2 (-1.4 to +1.0) |
| settings from other worlds | -2.9 (-7.2 to +1.4) | -2.9 (-7.2 to +1.4) |

**What follows:** where all inputs can be tried or a proof is cheap, the gate should use it. This does not show that a system with proofs improves itself better.

**The test of that is now finished** ([planned, 240 new tasks](tests-or-proof-as-gate-2026-12-30)). Programs were shortened over five generations. With tests as the gate, 129 (random), 18 (well-chosen) and 12 (a million more) of 240 end results were wrong; with proof 0. Keeping the inputs on which refused programs failed helped, +13.8 points (99.4% interval 10.1 to 17.4), and so did handing them on, +3.4 (1.9 to 4.9). But **five generations were slightly worse than one long run** with the same means, -1.05 (-1.89 to -0.21), and the search itself never improved.

**Earlier proofs of this project:** Lean confirmed that 50 of 60 of our own packing formulas waste bins for ever on some streams ([proofs](packing-proofs-lean-2026-12-29)). In the repair test one repair in five passed all tests and was still wrong ([repair test](repair-questions-and-real-forecasts-2026-12-29)).

| Gate of 174 | Mark |
|---|---|
| A reconnaissance | QUALIFIED: architecture page of 157 |
| B specification, C synthesis | NOT RUN here |
| D verification | QUALIFIED: one property, one kind of program, all inputs |
| E challenge | QUALIFIED: wrong solutions found and kept |
| F compounding over five cycles | tested with proofs: not shown, five generations were slightly worse than one long run |
| G repeating it | QUALIFIED: programs and raw rows kept, no outsider |
| H governance | QUALIFIED: local count, nothing executed outside |
| I publication | this page; merged only after a separate yes |

**Overall 174: NO DEMONSTRATED ADVANCE in self-improvement.** One useful finding about our way of checking.

## 175: what causes the improvements
A cause needs an arm in which we set it ourselves. [The five-generation test](five-generations-2026-12-30) has such arms: each part was switched off with everything else kept as equal as possible. This holds only for our made-up world. What we name as causes in the main CAIN-42 engine does not rest on this test.

| Suspected cause | What happened when we changed it | Status |
|---|---|---|
| Handing the parts on | -35.1 points without it | supported by experiment, held with a quarter of the computing (-14.9); with five times the data in the same comparison |
| The content of the parts | random parts: 19.2 points worse than no learning at all | supported by experiment |
| Recurring parts in the world | without them the gain is 0 | supported by experiment: this is why it works, and its limit |
| Measuring before accepting | -10.5 without it | shown, not a planned test |
| Changing its own settings | no useful difference | refuted as a cause here |
| Trying first without the parts | -3.7, worse | negative effect |
| More computing | the winner used the least for learning | not the reason |

Repeated on new worlds inside the project: learning against no learning, +48.3 and then +46.8. Outside the project: 0.

**Earlier tests on finding causes:** watching alone gave 34% to 63% false claims of a cause, setting the variable by a coin 1% ([test](causal-methods-known-truth-2026-12-29)). Choosing experiments by expected information beat chance; a learned rule did not beat this textbook rule ([test](finding-causes-exam-2026-12-29)). Knowing the causes made some predictions worse. So **no test shows that knowledge of causes makes later generations better.**

| Gate of 175 | Mark |
|---|---|
| A history | QUALIFIED |
| B five-generation causal architecture, C knowledge graph | NOT RUN: not built |
| D interventions | PASS for the test above |
| E what-if predictions | QUALIFIED: separate earlier tests |
| F handing on | QUALIFIED: parts yes, causal knowledge not shown |
| G switched-off parts, controls | PASS for the test above |
| H attacks on causal claims | QUALIFIED: controls and switched-off parts only |
| I evidence | QUALIFIED: no outsider |
| J governance | QUALIFIED: one approval per run by a test key |
| K publication package | this page; merged only after a separate yes |

**Overall 175: QUALIFIED CAUSAL ADVANCE** for one made-up world: we know which parts cause the gain. The system did not find this out itself; AI coding sessions did.

CAIN-42 is an AGI research and development platform by FIRME AI CORPORATION. AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. LEVEL E: NOT ESTABLISHED. Independent external replications: 0. Signed verifications: 3 (Amanda, paid review; Darla Brown, signed engine run; Grokbot, commissioned AI audit).
