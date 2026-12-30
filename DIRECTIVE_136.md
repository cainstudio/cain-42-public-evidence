# Directive 136: five generations that inherit and build up, answered from the evidence so far
Report of 30 December 2026 by an AI session of this project, criticised by a second one: an internal check. It puts finished tests beside the questions of the directive and adds one new count from published rows. No new experiment. "Planned" means that the plan was locked before the test. "Internal" means that a reader cannot check it.

**Five generations of our main engine that each improve on the one before were never seen. Two small separate studies had six and five in a row: one with ready-made changes that people had written, one in a world built so that parts are shared. A way of evolving that itself gets better from generation to generation is not shown.**

## New count: how far did a single line get?
From the rows of [3,584 generations](generation-history-2026-12-28): 396 lines with held-out scores, 6 or 8 generations each. An improvement means: adopted, and a higher mean score than the parent on tasks never used for a decision. Counted afterwards: [rows and check](improvements-per-line-2026-12-30).

| | 0 | 1 | 2 | 3 | 4 or more |
|---|---|---|---|---|---|
| **improvements in one line,** all 396 lines | 30 | 267 | 87 | 12 | **0** |
| of these, the 96 lines of the complete system | 8 | 64 | 22 | 2 | **0** |
| **longest run without a break,** all 396 lines | 30 | 335 | 29 | 2 | **0** |

- **Most lines improved once and then stood still.** Every line had at least six generations, so five in a row was possible in each; it happened in none.
- **No line ended below its start:** 366 improved at least once, 365 ended above it. This count does not compare with "not inheriting". In 29 steps a program was adopted although it was worse than its parent on held-out tasks (5 of them in the complete system). The exam lets such steps through now and then.
- **Some of the second and third improvements are luck:** the count takes the difference of means, without a test for each step, and Stage 13's own check let 8.5% of false acceptances through where 5% was allowed.
- **Not counted:** Stage 14, which has no held-out scores, 96 generations without a kept record, and the main line G0 to G15, in which G1, G10, G12 and G15 beat their parent, never two in a row.
- **What it does not say:** how much room the tasks had left. A plateau can come from the engine or from the tasks. The lines share tasks and starting programs, so they are not 396 independent trials; 300 of them are control arms.

## Other lines of generations
| Line | Better than their parent | |
|---|---|---|
| [E181](https://github.com/cainstudio/cain-42-study-e181-compounding-chains), three chains, planned | **6 of 6 in each** | six ready-made changes, about 91% of the gain in the first three; no control with equal computing |
| [E179](second-order-audit-2026-12-29), four chains, planned | two in a row in each | its own rule asked for three. One generation with **half** the computing was worse in 6 of 6 lines (-0.06 to -0.10); not equal computing |
| [E187](https://github.com/cainstudio/cain-42-study-e187-strengthened-learner) | **five steps up in a row**, from 3% to 25% and 27% of tasks; a frozen search with the same total computing reached 6 to 7% | partly expected from how the tasks were built; quoted from its report |
| [RSI-X](foundation-audit-2026-12-29), three lines | 3 of 5, 2 of 5, 2 of 5 | |
| [trial chains for five generations](five-generation-trials-2026-12-29), six chains | one to three steps up | one plain search did as well or better |
| [four generations](five-tests-no-compounding-2026-12-29), 96 chains, planned | equal to one long run within 0.05: +0.020 (-0.006 to +0.046) | level |
| [ten cycles with inherited knowledge](five-tests-no-compounding-2026-12-29), 40 lines, planned | **+0.107 (+0.064 to +0.155) points of waste better than one long search** with the same computing; +0.008 (-0.012 to +0.028) against a plain search that gets fresh examples | better than the first, not shown against the second |
| [four generations that inherit](search-policy-studies-2026-12-29), 12 chains | -0.003 (-0.094 to +0.089) against one long run | not shown, exploratory |
| [five generations of smaller circuits](strong-rivals-2026-12-29) | 328.7 against 330.3 gates for one run with the same work | not shown, three seeds |

**Against one long search with equal computing the result is mixed.** In four of these comparisons generations did not win; in two they did: the ten cycles, where a plain search with fresh examples did as well, and E187, in a world built for it. That comparison is what this directive needs, and many lines never had it.

## What is worth inheriting?
- **Helped:** arrows of cause handed on, error -0.046 ([planned](finding-causes-exam-2026-12-29)); knowledge after every round, +3.2 of 100 ([planned](compounding-45-worlds-2026-12-29)), though a rival with 35% more computing did as well on new problems; ten kept examples against forgetting, 0.312 of 0.585 points ([planned](small-switch-and-learning-2026-12-29)).
- **No use shown:** knowledge from earlier lines in Stage 13 (+0.001, -0.004 to +0.005); a memory of which method won.
- **Harm:** stored knowledge on an unseen kind (-0.0141, exploratory); false arrows, unless they were doubted.

## Gates
| Gate | State | Why |
|---|---|---|
| G1 checked inheritance | PARTIAL | parents, fingerprints and ledgers of 3,472 generations are linked without a gap; what the inherited parts can do and where they fail is not recorded for each |
| G2 inherited abilities get better | PARTIAL | one step usually, a second in about a quarter of the lines, never more than three in the 396 lines; four, spread over 15 steps, in the main line |
| G3 new ability from combined parts | FAIL (not shown) | see [Directive 122](DIRECTIVE_122.md) |
| G4 several branches, best successor chosen | PARTIAL | an [archive of programs](archive-study-2026-12-28) beat random search (+0.28, +0.06 to +0.51); eight separate searches lost to one long one |
| G5 better at evolving | PARTIAL, one step only | [E172](second-order-audit-2026-12-29): +0.067, repeat +0.077, exactly 0 on an unseen wording; no second step shown, and [twelve improver lines](improver-lines-2026-12-28) did not show a gain (corrected p = 0.127) |
| G6 better than frozen ancestors, all in all | PARTIAL | 365 of 396 lines ended above their start; against controls with equal computing the lead of the complete system was small in Stages 11 and 12 (+0.02) and against "nothing inherited" gone in Stage 13 |
| G7 attacks | PARTIAL | by ourselves; 29 worse steps passed the exam |
| G8 other generations, other fields | PARTIAL, near home only | new kinds close to home: mixed, with gains; between fields not shown, see [Directive 120](DIRECTIVE_120.md) |
| G9 checked independently | NOT RUN | |
| G10 second-order growth | FAIL (not shown) | the chance of a further improvement falls from 48% to 5% after the first (Stage 13) |

The registry of the directive's section 4 and the twelve files were not made. What was asked for exists in pieces or not at all, and an empty file would hide that.

## What this suggests
**Before the next five-generation experiment, look for a kind of task with room for five steps,** and put one long search with the same computing beside it from the start. Without room, five steps cannot show; without the long search, a win would not say much. **Open question:** which kind of task has that room? Not known.

**The states:** PARTIAL: something is shown, the rest is missing. FAIL (not shown): tried, and the hoped-for result was not found. NOT RUN: not tested.

RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED. Independent replications: 0.
