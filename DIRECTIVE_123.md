# Directive 123, answered from the evidence so far: can the parts organise themselves better?
Report of 30 December 2026. It adds no new test; it puts finished tests beside the questions of the directive and adds one new look at finished rows. Written by an AI session of this project and criticised by a second one: an internal check. "First look" or "exploratory" means without a locked plan. "Internal" means that the data are not public, so a reader cannot check that part.

**Self-organising collective intelligence is NOT demonstrated. In one new look at finished rows, no gain from organising beyond the right single method could be shown; the gain from the right single method is not shown beyond doubt either.**

## New look: how much could the right organisation bring? ([rows and check](right-method-per-kind-2026-12-30); exploratory, 320 problems of 8 kinds, equal work)
Rows of [coordination and memory](coordination-and-memory-2026-12-29). Nine arrangements: three methods alone; rotation with and without handing solutions on; random; a learned fixed plan; a coordinator with and without feedback. Score on a log scale, **minus = better**. The arrangement is chosen on nine tenths of the problems of a kind and scored on the rest. The intervals come from 2,000 draws of problems in which the choice is made again each time. "Right single method" means the best of the three with a column of their own (annealing, tabu search, kick and climb); five methods took part.

| Comparison | Difference (99%) |
|---|---|
| best arrangement per kind, against tabu search alone | -0.106 (-0.226 to +0.044), not shown |
| only the right **single** method per kind, against tabu search alone | -0.079 (-0.199 to +0.025), not shown |
| any arrangement per kind, against the right single method per kind | -0.027 (-0.130 to +0.114), not shown |
| only organisations of several methods per kind, against the right single method | +0.059 (-0.089 to +0.212), not shown |
| the coordinator, against the right single method per kind | +0.039 (-0.079 to +0.164), not shown |
| the coordinator with feedback, against without (no choice involved, normal interval) | -0.015 (-0.044 to +0.014), not shown |

**Corrected before publication:** our first version treated the choice as given and called the first row shown (-0.207 to -0.008). With the choice repeated in each draw it is not.

- **No clean story by kind:** on these rows tabu search is best on three kinds, annealing on two, the coordinator with or without feedback on two, the fixed plan on one.
- **A question worth asking is "which kind of problem is this?"** The coordinator gave about 70% to tabu search on every kind, although annealing did better on two of them: it did not recognise the kind. That recognising would pay is not shown.
- **This is an upper view:** the choice was told the kind. A system would have to find it out, and pay for that.
- Seen afterwards, on rows already used for other tests. Tabu search is a fair rival: the plan named it before these problems, from the pilot.
- One form of problem, five classical search methods, not CAIN-42's engines.

## Finished tests on who does which work
| Way of organising | Result |
|---|---|
| adapting while running, against a strong fixed rival | not shown or worse: coordinator -0.039 (-0.131 to +0.052) and -0.025 (-0.091 to +0.042), minus is better; learned chooser costs 1.04 of a simple rule (0.94 to 1.16, [here](designed-schedules-2026-12-29)); our elaborate queue rule -0.004 (-0.006 to -0.002) against the textbook rule, worse in the known kind ([here](job-queue-unknown-times-2026-12-29)); no rule for the next skill beat equal shares beyond doubt ([first look](experience-on-real-series-2026-12-30)) |
| adapting, against a weak rival | better: coordinator against plain rotation -0.152 (-0.246 to -0.058) |
| **a schedule designed before the run** | **better:** cost 0.92 (0.88 to 0.96) of a tuned rule, on new kinds |
| stopping a late choice | better: cost 0.77 (0.66 to 0.88) of sticking to it |
| swapping running jobs | better: +0.046 and +0.041 of the value in time, more machine time wasted |
| handing solutions on | better: -0.208 (-0.344 to -0.073) against the same rotation without it |
| teams at equal computing | no honest team beat one searcher ([first look](offline-experiments-2026-12-27)); three rovers against one with equal experience: not shown in the known kind, barely better in the harder one |
| a member that lies | [checking who said it](agent-in-a-grid-world-2026-12-29) helps in the known kind (+0.044), not shown in the harder kind |

**When not to use more agents:** among search methods at equal work we never showed clearly that several beat the best single one. Among advisers we did: the best few beat the one expert (+0.055 and +0.034 points per question, [planned](advisers-with-common-errors-2026-12-29), every question to an adviser paid for). Few tests, small made-up problems.

## Gates
| Gate | State | Why |
|---|---|---|
| G0 starting state | PARTIAL | internal maps; Python only |
| G1 registry of the organisation | PARTIAL | internal tables written by AI sessions; no program reads them |
| G2 profiles of the engines | NOT RUN | 46 components mapped (internal), not measured on common tasks; no routing between engines exists |
| G3 adaptive assignment of tasks | FAIL (advantage not shown) | first row of the table above |
| G4 specialisation while running | FAIL (advantage not shown) | the coordinator did not recognise the kind |
| G5 repeatable experiments with self-organisation | PARTIAL | planned tests of one coordinator; no system looked for its own structure |
| G6 the group beats the best one at equal means | PARTIAL | yes for paid advisers on made-up questions; not shown for teams of searchers, the coordinator and rovers in the known kind; no engines |
| G7 handing on knowledge, and failures | PARTIAL | handing on helps against a weak rival; governed loop (internal): 27 of 32 planted faults recovered, 4 waited for a person, 1 needed a new start |
| G8 better organisation over generations | NOT RUN | |
| G9 gets better at organising | NOT RUN | |
| G10 repeated outside, five generations | NOT RUN | independent scientific replications: 0 |

The twelve modules were not built. Governance was not touched.

**Open question:** does a short look at a problem tell which single method to use, and does that beat starting several and going on with the leader, at equal work? Not tested.

**The states:** PARTIAL: something is shown, the rest is missing. FAIL (not shown): tried or looked for, and the hoped-for result was not found; that does not prove there is none. NOT RUN: not tested.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
