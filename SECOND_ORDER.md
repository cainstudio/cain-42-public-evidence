# Second-order compounding intelligence: the evidence, wins and losses
Can a system get better **at getting better**, pass that on, and do it again? Here are the tests on that question that we have reviewed so far, whatever they showed. Some older series (KSR, LEV, SIA, RSI-SO, RSI-HO) are not reviewed yet and are not used here, except where named. State: 31 December 2026.

**In short.** In one test (E172) CAIN's search changed its own improvement process, and the new process made better improvements on new problems: +0.067 on a scale from 0 to 1, better in 39 of 40 campaigns, and again in a repeat. It did not carry over to a wording it had never seen. **A chain in which each generation improves the improving has not been shown.**

**Second-order improvement: NOT ESTABLISHED in general. Second-order compounding: NOT ESTABLISHED. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. Nobody outside has repeated the tests on this page (Class E open).**

## Seven levels, seven answers
| | Level | What it needs | Today |
|---|---|---|---|
| L1 | The system solves tasks better | gain on unseen tasks | **EXPERIMENTALLY SUPPORTED** on our own tasks: [477 of 3,024 generations](generation-history-2026-12-28/README.md) |
| L2 | A better way of improving is found or chosen | changed method against the original, equal computing, unseen tasks | **PARTIAL**: yes in E172 and in one of two archive tests, no in others |
| L3 | The system itself improves its improving, and this holds up | L2, beyond chance changes, on other kinds of problems | **NOT ESTABLISHED** |
| L4 | Children inherit checked gains | parent, child and gain on record | **EXPERIMENTALLY SUPPORTED** on our own tasks |
| L5 | Gains build up over generations | several generations, each better than its parent | **PARTIAL**: up to six small steps in E181, then the ready-made changes run out; more in worlds built for it; [evidence against](generation-history-2026-12-28/README.md) in our main engine |
| L6 | **Second-order compounding**: better improvers make still better improvers | L3 and L5 together, against a fixed improver | **NOT ESTABLISHED**: no step beyond the first has been shown |
| L7 | All this over a long time, under enforced rules | L6 with approvals, limits, rollback, outside checks | **NOT ESTABLISHED** |

A higher level never passes because a lower one does.

## Tests of "better at improving"
| Test | What was changed | Result | Reading |
|---|---|---|---|
| [**E172**](second-order-audit-2026-12-29/README.md#e172-the-improvement-process-changes-itself) | the whole improvement process, by CAIN's own search | **+0.067** [+0.059, +0.076]; repeat **+0.077** [+0.066, +0.088] | **supported, one step**; weak start; exactly 0 on an unseen wording |
| [E170](https://github.com/cainstudio/cain-42-e150-174-evidence/tree/HEAD/bundles/e170-second-order-rsi-2026-11-24) | the same, from a stronger start | nothing better was found | no gain |
| [E163](https://github.com/cainstudio/cain-42-e150-174-evidence/tree/HEAD/bundles/e163-recursive-generalization-2026-11-24) | the maker of proposals, chosen with extra checks | -0.011 [-0.021, -0.001] on new kinds of tasks | **worse than the original** |
| [E159](https://github.com/cainstudio/cain-42-e150-174-evidence/tree/HEAD/bundles/e159-meta-rsi-superorganism-2026-11-23) | the search for settings, two generations | exactly 0 | no gain |
| [E168](https://github.com/cainstudio/cain-42-e150-174-evidence/tree/HEAD/bundles/e168-generalization-firewall-2026-11-24) | the maker of proposals | failed its first gate | never reached the exam |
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
| [**Fixed or replaced, 60 chains**](fixed-or-replaced-improver-2026-12-30/README.md) | the top level is replaced by each new improver | -0.0098 [-0.0140, -0.0055] against a fixed top level | **worse than leaving it fixed**; equal search, not equal processor time |
| [**Five joined generations, 48 worlds**](five-generations-2026-12-30/README.md) | the settings of the learner, tried anew in every generation | -0.17 points of 100 [-1.35, +1.00] (99%) against fixed settings | **no useful difference**; settings found by a large search were not shown better either (-3.6 [-7.4, +0.2]); we found no room for better settings here |
| [**Inherited step size, 120 lines**](inherited-step-size-2026-12-30/README.md) | the size of the search steps is handed on together with the rule | against handing on the rule alone, the second-order comparison: -0.25 points [-0.51, +0.01]; rule and step size against inheriting nothing: -0.52 [-0.74, -0.30] | **second order not shown**; inheriting both was **worse** than inheriting nothing |
| [**Improver of improvers, pilot, 10 lineages**](improver-of-improvers-pilot-2026-12-31/README.md) | 19 settings of the search, changed by the system over five generations | last against first generation, same knowledge: +0.0035 [-0.0020, +0.0090]; new kinds of problems -0.0002 [-0.0038, +0.0033] | **not shown** after the first step; exploratory |
| [**Improver of improvers, planned test, 60 lineages**](improver-of-improvers-planned-2026-12-31/README.md) | the same over six generations, plan locked beforehand | last against first generation: +0.0026 [+0.0004, +0.0048], median 0; against fixed reuse of earlier solutions: +0.0002 [-0.0001, +0.0005]; as a maker of improvers: +0.0001 [-0.0003, +0.0004] | **main test not passed**; stored knowledge clearly helps, +0.0435, 60 of 60 lineages |

Differences are on the scale of each test and cannot be compared with each other. For this page E172 and E179 were recalculated with new code, and the check programs of E170, E184 and E186 were run again. For the other E and KSR studies and SOP-3 we quote their reports.

## Tests of "gains build up"
| Test | Result | Reading |
|---|---|---|
| [**E179**](second-order-audit-2026-12-29/README.md#e179-two-generations-in-four-chains) | two generations in a row better than their parent, in 4 of 4 chains: **+0.081**, then **+0.180** | its own rule asked for three: **compounding not established**. The improvement process never changed, so it is not a second-order test. Run again: all 4,608 rows identical. One generation with half the computing was worse in 6 of 6 new lines |
| [**Five joined generations**](five-generations-2026-12-30/README.md) | with inherited library 32.7, 41.0, 50.7, 61.9, 69.2 of 100 new tasks; wiped each time 34.1 at the end | **supported in worlds built with recurring parts**, 0 in worlds without; 16 of 48 worlds gained five times in a row; a growing library, not a better improver |
| [**Improver of improvers, pilot**](improver-of-improvers-pilot-2026-12-31/README.md) | knowledge of five generations against that of the first: **+0.0063** [+0.0042, +0.0083], 10 of 10 lineages | supported in a pilot, exploratory; a growing record of solved problems, not a better improver |
| [**45 worlds**](compounding-45-worlds-2026-12-29/README.md) | knowledge passed on after every round beat one hand-over: **+3.2 points of 100** [+0.7, +5.6] | partly supported in one kind of simulated world; a rival with 35% more computing did just as well (0.0 [-2.5, +2.6]); gains shrink from round to round |
| [**E181**](https://github.com/cainstudio/cain-42-study-e181-compounding-chains) | **six generations in a row** better than their parent, in 3 of 3 chains, +0.26 to +0.28 in total | supported by its own plan; about 90% of the gain comes in generations 1 to 3; it adds the same kind of ready-made changes as E179, one at a time |
| [E187](https://github.com/cainstudio/cain-42-study-e187-strengthened-learner) | five steps in a row, from 3% to 25% and 27% of tasks; frozen search with the same total computing 6 to 7% | supported, partly expected from how tasks were built; the three proposed improvements of the learner **failed** |
| [E184](https://github.com/cainstudio/cain-42-e175-199-evidence/tree/HEAD/bundles/e184-rsi-compounding-2026-11-24), corrected by [E185](https://github.com/cainstudio/cain-42-study-e185-audit-of-e184) | two steps in a row. Strict count: 6, 14, 28, 33, 34 of 65 tasks | holds, but smaller than first published: 62 of its 144 "new" tasks behaved like practice tasks; plain search won one of three repeats |
| [E186](https://github.com/cainstudio/cain-42-e175-199-evidence/tree/HEAD/bundles/e186-compounding-conditions-2026-11-24) | four steps in a row; the gain is gone when nothing is shared | expected from how the tasks were built, as its plan says |
| [E201](https://github.com/cainstudio/cain-42-e200-249-evidence/tree/HEAD/bundles/e201-program-disjoint-2026-11-24), [E202](https://github.com/cainstudio/cain-42-e200-249-evidence/tree/HEAD/bundles/e202-equal-search-2026-11-24) | two steps in a row on tasks that share no program with practice | partial in E201, where deeper plain search did at least as well; supported in E202 with equal search |
| [E203](https://github.com/cainstudio/cain-42-e200-249-evidence/tree/HEAD/bundles/e203-new-families-2026-11-24) | the same on new families of tasks | **not supported**: one step, then nothing |
| [E180, planned chain](https://github.com/cainstudio/cain-42-study-e180-prereg-chain) | one large step, then no change in five generations | **not supported** |
| [Generation history](generation-history-2026-12-28/README.md) | chance of a further improvement falls from 48% to 5% | **evidence against** |
| [Five planned tests](five-tests-no-compounding-2026-12-29/README.md) | all four gates failed | **evidence against** |

## What comes next
A test in which both the way of learning and the improver may change is being prepared ([Directive 73](DIRECTIVE_73.md), [three orders](THIRD_ORDER.md)). Its result will be published, whatever it shows.

## Check it, or prove us wrong
```
git clone https://github.com/cainstudio/cain-42-public-evidence && cd cain-42-public-evidence
python3 -I second-order-audit-2026-12-29/recalc_e172.py
python3 -I second-order-audit-2026-12-29/recalc_e179.py
python3 -I second-order-audit-2026-12-29/recalc_one_generation.py
(cd compounding-45-worlds-2026-12-29 && python3 -I check.py)
(cd rule-search-2026-12-18 && python3 -I recheck.py)
```
You need Python 3 and nothing else. The commands show that the numbers follow from the published rows. They cannot show how the rows came about: most engines are private. Two studies can be **run again completely**, programs included: [twelve lines](improver-lines-2026-12-28/README.md) and [archive](archive-study-2026-12-28/README.md).

**Most useful to us:** a repeat of the E172 idea with your own code and tasks. [Send what you find](https://github.com/cainstudio/cain-42-public-evidence/issues), above all if it contradicts this page.

All tests were planned, run and checked inside one project, on tasks we made ourselves. Programs and texts were written by AI agents under the owner's direction.
