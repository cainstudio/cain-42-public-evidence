# Second-order compounding intelligence: all the evidence
Can a system get better **at getting better**, pass that on, and do it again? Here is every test we have on that question, wins and losses, with raw data. State: 29 December 2026.

**In short.** In one test (E172) CAIN's search changed its own improvement process, and the new process made better improvements on new problems: +0.067 on a scale from 0 to 1, better in 39 of 40 campaigns, and again in a repeat. It did not carry over to a wording it had never seen. **A chain in which each generation improves the improving has not been shown.**

**Second-order improvement: NOT ESTABLISHED in general. Second-order compounding: NOT ESTABLISHED. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. Independent replications: 0.**

## Seven levels, seven answers
| | Level | What it needs | Today |
|---|---|---|---|
| L1 | The system solves tasks better | gain on unseen tasks | **EXPERIMENTALLY SUPPORTED** on our own tasks: [477 of 3,024 generations](generation-history-2026-12-28/README.md) |
| L2 | A better way of improving is found or chosen | changed method against the original, equal computing, unseen tasks | **PARTIAL**: yes in E172 and in one of two archive tests, no in others |
| L3 | The system itself improves its improving, and this holds up | L2, beyond chance changes, on other kinds of problems | **NOT ESTABLISHED** |
| L4 | Children inherit checked gains | parent, child and gain on record | **EXPERIMENTALLY SUPPORTED** on our own tasks |
| L5 | Gains build up over generations | several generations, each better than its parent | **PARTIAL**: two steps in E179, more in E184 and E186, where the tasks were built for it; [evidence against](generation-history-2026-12-28/README.md) in our main engine |
| L6 | **Second-order compounding**: better improvers make still better improvers | L3 and L5 together, against a fixed improver | **NOT ESTABLISHED**: no step beyond the first has been shown |
| L7 | All this over a long time, under enforced rules | L6 with approvals, limits, rollback, outside checks | **NOT ESTABLISHED** |

A higher level never passes because a lower one does.

## Every test of "better at improving"
| Test | What was changed | Result | Reading |
|---|---|---|---|
| [**E172**](second-order-audit-2026-12-29/README.md#e172-the-improvement-process-changes-itself) | the whole improvement process, by CAIN's own search | **+0.067** [+0.059, +0.076]; repeat **+0.077** [+0.066, +0.088] | **supported, one step**; weak start; exactly 0 on an unseen wording |
| [E170](https://github.com/cainstudio/cain-42-e150-174-evidence/tree/HEAD/bundles/e170-second-order-rsi-2026-11-24) | the same, from a stronger start | nothing better was found | no gain |
| [Archive study, H3](archive-study-2026-12-28/README.md) | ten settings of the search | +0.36 points [+0.12, +0.60] | better than the start, **not better than random settings** |
| [Learned search](README.md#results) | how CAIN's engine searches | +0.0186 [+0.0139, +0.0233] | better at equal computing; worse than the original with twice the computing |
| [KSR-108](https://github.com/cainstudio/cain42-rsi-papers/blob/HEAD/papers/ksr108-g2g3-regime.md) | how strongly it learns from each failure | +0.071 [+0.047, +0.095] | supported, one setting; no compounding |
| [SOP-3](https://github.com/cainstudio/cain42-rsi-papers#readme) | order of search steps | +0.237 where tasks share a structure, +0.002 where not | supported only with shared structure; part of the rule was made by people |
| [B6](rule-search-2026-12-18/README.md) | how candidates are made | removed rule found again in 8 of 8 runs | narrow; the rule was written by people; computing not equal |
| [L3](rule-search-2026-12-18/README.md) | the improver of the improver | 2 of 8 runs against 0 of 8 | could be luck |
| [B7](rule-search-2026-12-18/README.md) | the pre-test of B6 | none better than the default | **no gain** |
| [Twelve lines](improver-lines-2026-12-28/README.md) | the search, over three generations | +0.147 points [+0.015, +0.280], corrected p = 0.127 | **not shown** |
| [Engine, 16 lines](README.md#results) | recursive against fixed improver | +0.0018 [-0.0008, +0.0044] | **not shown** |
| [KSR-81R, corrected](https://github.com/cainstudio/CAIN-42-Superorganism#readme) | recursive against fixed, equal computing | +0.043 [+0.021, +0.066] | positive, but below the bar of 0.05 set beforehand |
| [Policy search](search-policy-studies-2026-12-29/README.md) | choosing search settings by score | 120 of 120 random settings beat the start | **lost** |

Differences are on the scale of each test and cannot be compared with each other. E170, E172, E179, E184 and E186 were checked again for this page; for KSR-81R, KSR-108 and SOP-3 we quote the older reports.

## Every test of "gains build up"
| Test | Result | Reading |
|---|---|---|
| [**E179**](second-order-audit-2026-12-29/README.md#e179-two-generations-in-four-chains) | two generations in a row better than their parent, in 4 of 4 chains: **+0.081**, then **+0.180** | its own rule asked for three: **compounding not established**. The improvement process never changed, so it is not a second-order test |
| [**45 worlds**](compounding-45-worlds-2026-12-29/README.md) | knowledge passed on after every round beat one hand-over: **+3.2 points of 100** [+0.7, +5.6] | supported in one kind of simulated world; gains shrink from round to round |
| [E184](https://github.com/cainstudio/cain-42-e175-199-evidence/tree/HEAD/bundles/e184-rsi-compounding-2026-11-24) | two steps in a row, 144 sealed tasks | supported inside a small built world; later steps level off |
| [E186](https://github.com/cainstudio/cain-42-e175-199-evidence/tree/HEAD/bundles/e186-compounding-conditions-2026-11-24) | four steps in a row; the gain is gone when nothing is shared | expected from how the tasks were built, as its plan says |
| [Generation history](generation-history-2026-12-28/README.md) | chance of a further improvement falls from 48% to 5% | **evidence against** |
| [Five planned tests](five-tests-no-compounding-2026-12-29/README.md) | all four gates failed | **evidence against** |

## What would settle it
One experiment that changes both the learner and the improver, with the original improver frozen beside it, equal computing, new worlds, and an improver drawn at random as a rival. Its first small pilot is being prepared ([Directive 73](DIRECTIVE_73.md)). A negative result will be published the same way.

## Check it, or prove us wrong
```
git clone https://github.com/cainstudio/cain-42-public-evidence && cd cain-42-public-evidence
python3 -I second-order-audit-2026-12-29/recalc_e172.py
python3 -I second-order-audit-2026-12-29/recalc_e179.py
(cd compounding-45-worlds-2026-12-29 && python3 -I check.py)
(cd rule-search-2026-12-18 && python3 -I recheck.py)
```
You need Python 3 and nothing else. The commands show that the numbers follow from the published rows. They cannot show how the rows came about: most engines are private. Two studies can be **run again completely**, programs included: [twelve lines](improver-lines-2026-12-28/README.md) and [archive](archive-study-2026-12-28/README.md).

**Most useful to us:** a repeat of the E172 idea with your own code and tasks. [Send what you find](https://github.com/cainstudio/cain-42-public-evidence/issues), above all if it contradicts this page.

All tests were planned, run and checked inside one project, on tasks we made ourselves. Programs and texts were written by AI agents under the owner's direction.
