# Directive 144, answered from the evidence so far: a family tree of programs that gets better at evolving
Report of 30 December 2026. No new test. [Directive 136](DIRECTIVE_136.md) already answers most of it; this page adds what is new: variation, joining, choosing between branches, and three tests of "better at evolving". Written by an AI session of this project; criticised by a second one: an internal check. "Planned" means that the plan was locked before the test; "first look" means that it was not.

**Not shown: programs that become better at evolving from generation to generation.** In a few tests a changed way of improving did better, by one step at most; the clearest is the first row below. In two newer planned tests nothing was gained by letting the improver work on itself, and in one of them it did a small harm.

## Does it help when the improver improves itself?
| Test | Result | |
|---|---|---|
| [CAIN's search changes its own improvement process](second-order-audit-2026-12-29) | **+0.067** (+0.059 to +0.076), repeat +0.077; exactly 0 on a wording it never saw | planned, one step |
| [The top level is replaced by its own product](fixed-or-replaced-improver-2026-12-30), 60 chains | **-0.0098** (-0.0140 to -0.0055) against leaving it fixed | planned; equal search, less processor time |
| [The improver's settings are inherited](inherited-improver-settings-2026-12-30), 48 chains | -0.003 (-0.012 to +0.006) | planned; not shown, in a world with little room |
| [Recursive against fixed improver, corrected](https://github.com/cainstudio/CAIN-42-Superorganism#readme) | +0.043 (+0.021 to +0.066) | equal computing; positive, but below the bar of 0.05 set beforehand |
| [Twelve improver lines](improver-lines-2026-12-28) | +0.147 points (+0.015 to +0.280), corrected p = 0.127 | not shown |
| [An improved improver](archive-study-2026-12-28) | better than the first one, +0.36 (+0.12 to +0.60), but **ten settings changed at random did as well** | planned; the control beside it |

**This is a choice;** more tests of this question, wins and losses, are in [Second-order evidence](SECOND_ORDER.md). They come from different small worlds and scales. They cannot be averaged, and none of them repeats another.

## The steps of the directive, one by one
| Step | What our tests say |
|---|---|
| **Inherit** | Inheriting the agent beat new starts, [+0.021](inherited-improver-settings-2026-12-30) (+0.008 to +0.033), with 1.7 times the processor time. Five generations ended level with one long search, +0.002 (-0.007 to +0.012) |
| **Vary** | [477 of 3,024 scored generations](generation-history-2026-12-28) were better than their parent on tasks kept aside. Which kinds of change to prefer was learned in [four tests](which-parts-earned-their-place-2026-12-30), two of them planned; a gain was shown in none |
| **Join two programs** | [Crossover](offline-experiments-2026-12-27) did a little harm. Counted afterwards from the public table, 60 pairs, against search without crossover: the old kind -0.0050 (-0.0091 to -0.0008), the kind that makes only legal programs -0.0134 (-0.0209 to -0.0058). On other kinds of tasks the first is not shown (-0.0068, -0.0154 to +0.0018), the second is (-0.0184, -0.0283 to -0.0085). A further test was invalid: both arms were the same program |
| **Keep several branches** | An [archive of different programs](archive-study-2026-12-28) beat random search, +0.28 (+0.06 to +0.51), but was not shown better than plain greedy search, -0.15 (-0.46 to +0.16) |
| **Choose the successor** | In [396 lines](improvements-per-line-2026-12-30) together 477 adopted steps were better than their parent on tasks kept aside, and **29 were worse**. So the exam lets some harmful changes through. In [another search](coordination-and-memory-2026-12-29) 107 of 108 runs looked better in training, and 41 of those 107 were not |

**Diversity was not measured for its own sake.** Whether a lower-scoring branch later turned out to be useful, nobody here has tested.

## Gates
| Gate | State | Why |
|---|---|---|
| G0 permitted and repeatable | PARTIAL | locked plans and public rows for many tests; most did not run through the permission system |
| G1 family tree | PARTIAL | 3,472 generations are linked by fingerprint without a gap; what each inherited part can do is not recorded |
| G2 controlled variation | PARTIAL | useful and harmful changes are told apart by an exam, with 29 known mistakes; learning which changes work brought nothing |
| G3 joining abilities | FAIL (not shown) | crossover did a little harm (counted afterwards). Two parts together sometimes gave more than their sum, for a reason built in: [Directive 122](DIRECTIVE_122.md) |
| G4 several branches | PARTIAL | the archive above; no choice by several goals at once was tested |
| G5 better at evolving | PARTIAL, one step only | the first table |
| G6 sound statistics | PARTIAL | intervals and second counts; made-up tasks |
| G7 no step back | PARTIAL | the 29 steps; no test that a successor keeps every old ability |
| G8 abilities that add up | PARTIAL | none of the 396 counted lines improved more than three times; the main line did so four times in 15 steps, never two in a row: [Directive 136](DIRECTIVE_136.md) |
| G9 checked independently | NOT RUN | independent replications: 0 |
| G10 growth over five generations | FAIL (not shown) in our main engine | after a first improvement the next is much rarer: [3,584 generations](generation-history-2026-12-28). Two small separate studies had six and five steps in a row, with ready-made changes or with shared parts built in: [Directive 136](DIRECTIVE_136.md) |

None of the engines and files of the directive was made.

## What this suggests
**Leave the top level fixed for now.** A fixed textbook method on top did better in the one direct comparison we have. That is a default, not a law: it comes from one small world, and the replaced line used less than half the processor time, so at equal time the question is open.

**Open question:** does an improver that is chosen for *improving improvers*, and not for improving solvers, do better on the top level than the fixed method? The replaced top level was chosen for the other job. Not tested.

**The states:** PARTIAL: something is shown, the rest is missing. FAIL (not shown): tried, and the hoped-for result was not found; that does not prove there is none. NOT RUN: not tested.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
