# Directive 147, answered from the evidence so far: shortening knowledge without losing what matters
Report of 30 December 2026. No new experiment; one new count over finished public rows. Written by an AI session of this project; criticised by a second one: an internal check. "Planned" means that the plan was locked before the test; "first look" means that it was not. I grouped the tests after seeing their results.

**Not shown: a system that gets better, over generations, at representing and passing on knowledge.** In the tests we looked through, no generation changed the way its own knowledge is stored.

**What the tests say together: a short form was about as good as the original in one place and lost something in another. In a count made afterwards, one short rule did better than the full memory on kinds never seen. Whether a short form is enough has to be tested each time.**

## Short form against the original
| Test | Short form | Against the original | |
|---|---|---|---|
| [Packing](small-switch-and-learning-2026-12-29), known kinds | one line with two limits, in place of a memory of 96 streams | -0.08 (-0.28 to +0.13), minus is better. "No loss" needed an upper end below +0.10: **narrowly not shown** | planned |
| **the same, four kinds never seen** | the same line | **-0.96 (-1.40 to -0.57): the short form was better.** It is no safe rule: on 902 of 4,851 other ranges of sizes it is worse than the usual rule, by up to 2.3 points | counted afterwards, for this page |
| [How good is each source?](memory-of-sources-2026-12-29) | a record of each source, in place of all old statements | **-0.033 points per fact (-0.050 to -0.017), plus is better: something was lost.** Still better than forgetting everything, +0.054 (+0.032 to +0.075) | first look |
| [Four packing worlds in a row](small-switch-and-learning-2026-12-29) | ten kept streams per world | lost bins lowered by 0.312 (0.243 to 0.384) against keeping none; learning everything at once stayed better by 0.082 | planned; the 0.082 only described |
| the same task | running sums, in place of all 600 training streams | loss 0.112 against 0.109, about the same, and less than the net with ten kept streams (0.251). The best short form here was an old textbook one | described |
| the same task | a "brain-inspired" code | loss higher by 0.909 (0.760 to 1.065) than with running sums: **what mattered was gone** | planned |

### The new count
On known kinds the full memory was as good as the line. On unseen kinds it was, on average, no better than the usual rule that remembers nothing (-0.01, -0.49 to +0.50), while the line kept its lead (-0.97).

| Line minus memory, unseen kinds | Difference (95%) | Line better / equal / worse |
|---|---|---|
| triangle | -0.18 (-0.43 to -0.01) | 7 / 39 / 2 |
| two humps | -1.02 (-1.64 to -0.47) | 16 / 21 / 11 |
| many tiny items | 0.00 | 0 / 48 / 0 |
| near a third | -2.65 (-4.16 to -1.25) | 32 / 0 / 16 |

- **Asked after I had seen the averages.** Nearly all of the lead comes from two of four kinds, so it says little about further kinds.
- **It is not a clean test of shortness.** The line was chosen from 4,026 candidates and with 96 further streams; the memory had neither. Another way of using the memory might do better.

## Going back to the original
- [Looking up a weak trace again](joining-sources-made-up-scenes-2026-12-30) in another source brought **+1.92 points per scene** (1.58 to 2.25), a planned win in made-up scenes.

## Checking a short form before using it
[A record with mixed-up names](memory-of-sources-2026-12-29), believed blindly, brought 0.095 points per fact; starting without any record brought 0.354. Checked first, it did about as well as the new start (0.352). So checking prevented the harm here, it did not make the wrong record useful.

## Passing knowledge on
| Question | Result | |
|---|---|---|
| [Three rovers share what they learned](agent-in-a-grid-world-2026-12-29), against three alone | +0.025 and +0.020 points per mission, supported | planned |
| **the same, against one rover with all their missions** | +0.013 (-0.014 to +0.040), not shown; in the harder kind +0.032 (+0.002 to +0.062), barely supported | planned |
| [One of three passes on something false](one-liar-in-a-team-2026-12-30) | believing all is worse than working alone, -0.030 (-0.046 to -0.014); in the harder kind that harm did not show | first look |
| [Does a rule arrive unchanged after five translations?](rule-through-translations-2026-12-30) | a fingerprint of 16 characters noticed every planted mistake, 1% false alarms. It compares form, not meaning | first look |
| [Does it matter what a memory of earlier problems contains?](coordination-and-memory-2026-12-29) | not shown, +0.003 (-0.079 to +0.085) | planned |
| [Parts of solved circuits](two-abilities-2026-12-29), stored for new problems | better learning together with well chosen parts: 54.2 of 100 solved; with neither, and ten parts drawn by chance, 15.6. **A textbook method that learns nothing solved 86.4** | planned |

## Gates
| Gate | State | Why |
|---|---|---|
| G0 what exists | PARTIAL | [an inventory](DIRECTIVE_117.md) of 46 components, nearly all separate programs |
| G1 tells signal from noise | PARTIAL | single small tests; entropy and shared information were not measured. A small memory that keeps origin and contradictions has known gaps, internal |
| G2 shortens and keeps what matters | PARTIAL, mixed | first table. "No loss" was narrowly not shown in the one planned test |
| G3 finds the least that is enough | PARTIAL | one line was enough for one packing task; no general method |
| G4 passes on better, together | PARTIAL, mixed | sharing helps against working alone; against one member with the same experience mostly not shown. The amount sent was not limited or measured |
| G5 improves its own way of storing | NOT RUN | |
| G6 proof that nothing is lost | NOT RUN | |
| G7 controlled tests | PARTIAL | several planned tests, small made-up worlds |
| G8 a new way of handling information | NOT RUN | all methods used are known |
| G9 from generation to generation | PARTIAL, mostly not shown | knowledge from earlier lines, Stage 13: [+0.001](generation-history-2026-12-28) (-0.004 to +0.005) |
| G10 second order, repeated by outsiders | NOT RUN | independent replications: 0 |

**Never measured here:** storage saved, amount of data sent between programs, how exactly an original can be rebuilt, leaks between customers. So there is no number for "intelligence per unit of information". None of the engines of the directive was built.

## What this suggests
Keep the original, use the short form, and test the short form on kinds it was not made from. That is where the two differed here, in a direction we had not planned for.

**Open question:** was the line better on unseen kinds because it is short, or because more search went into it? A plain test would give short and long rules the same search and the same streams, on kinds neither has seen. Not tested.

**The states:** PARTIAL: something is shown, the rest is missing. NOT RUN: not tested.

**Count it again:** program and output are in [short-rule-on-unseen-kinds-2026-12-30](short-rule-on-unseen-kinds-2026-12-30).

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
