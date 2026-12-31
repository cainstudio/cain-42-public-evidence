# Does an improver get better at improving? The planned test with 60 lineages
31 December 2026. **Planned: the plan was locked before the first lineage. Internal.**

**No. The improver of the sixth generation was not shown to beat a fixed one that simply reuses earlier solutions: +0.0002 (95% interval -0.0001 to +0.0005). The plan asked for two wins and got one, so its main test was not passed.**

**What did work is learning: the whole system was better after generation 6 than after generation 1 in 60 of 60 lineages (+0.0088, 0.0069 to 0.0108), and its stored knowledge beat having none in 60 of 60 (+0.0435, 0.0414 to 0.0457).**

A program searches for a good solver of small planning problems (which items to choose under limits). Its way of searching has 19 settings. In each generation it proposes changes to its own way of searching and keeps one only if it passes a separate exam on 240 new problems. It also keeps a checked record of earlier searches. Score: share of the best possible result, 0 to 1. Every search had the same number of runs unless stated.

## The main test: both had to hold
| Question | Difference (95% interval) | Lineages better / worse | Result |
|---|---|---|---|
| Does the last improver beat the first, with the same knowledge? | +0.0026 (+0.0004 to +0.0048) | 21 / 5, 34 equal | holds on average, **but the median is 0** |
| Does it beat a fixed improver that only reuses earlier solutions? | +0.0002 (-0.0001 to +0.0005) | 30 / 23 | **not shown** |

For a median that is not above zero, the plan had set the wording beforehand: these are **repairs of a few poor first generations, not general progress.** Five lineages give 89% of the whole gain.

## Each generation, and the improver as a maker of improvers
| Generation | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Lineages that adopted a change, of 60 | 58 | 20 | 5 | 2 | 3 | 4 |
| Gain over the one before, same knowledge | **+0.0423** | +0.0018 | +0.0004 | +0.0002 | +0.0000 | +0.0001 |

- **None of the five steps after the first is shown** (corrected p 0.28 to 0.56). Growth from generation to generation is therefore not shown.
- **Better at making improvers: not shown.** Knowledge about changing improvers from six generations against none: +0.0001 (-0.0003 to +0.0004); against one generation: +0.0001 (-0.0004 to +0.0006).

## What clearly worked
| | Difference (95% interval) | Better in |
|---|---|---|
| Last generation against the original improver | +0.0449 (+0.0432 to +0.0466) | 60 of 60 |
| Stored knowledge against none | +0.0435 (+0.0414 to +0.0457) | 60 of 60 |
| All knowledge against that of the first generation | +0.0063 (+0.0055 to +0.0071) | 60 of 60 |
| Knowledge gathered while evolving against knowledge gathered by the fixed improver | +0.0027 (+0.0020 to +0.0033) | 48 of 60 |

About 70% of the growth after generation 1 came from more knowledge alone (+0.0062 of +0.0088). More knowledge is not a better improver.

## What else did not work
- **Changes chosen from experience were no better than blind ones:** -0.0000 (-0.0004 to +0.0003). In the [pilot](../improver-of-improvers-pilot-2026-12-31) they had looked better (+0.0015, 10 of 10); that did not hold.
- **Four times the computing for generation 1 did as well as all later generations:** +0.0002 (-0.0003 to +0.0007). Six generations cost about 1.97 million runs per lineage, one search 330.
- New kinds of problems, last improver against the first with the same knowledge: +0.0016 (-0.0004 to +0.0036), not shown.
- Remembering failures brought nothing: +0.0000 (-0.0002 to +0.0002).
- After generation 1 the internal judge sent 266 changes to the exam; 34 passed.

## The plan and how it was kept
[PLAN.md](PLAN.md), SHA-256 `1b959924212ff21a3365ae2c3e93a7f94df554dfac6bffa845659227c5d07f6e`. This hash was published with the pilot while the test was still running. No comparison was looked at before all 60 lineages were finished.
- **One departure:** the analysis program left out the three planned comparisons on making improvers. They were counted afterwards from the stored results, as the plan describes them, with a separate program.
- The internal checking program accepted all 60 lineages. One lineage was run again from the start in a separate copy and gave the same scores.

## Limits
- One small world of made-up problems. The system tunes settings; it does not write programs here or invent methods.
- The approvals inside the chains came from a development approver, that is, from the program itself. No person approved the generations.
- Engine, tests and checks were written by one AI model, Claude, for the owner. The engine is private, so outsiders can recount the numbers but not run it again.
- "Not shown" is no proof that there is no effect; the intervals say how large it could still be.

Second-order improvement: NOT ESTABLISHED. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. Not repeated by anyone outside (Class E open).

## Check it yourself
`python3 -I check.py` compares the hashes and counts every number again (Python 3 only); its output is in [check.txt](check.txt). [scores.csv](scores.csv): mean score of every lineage and way. [generations.csv](generations.csv): every generation, refused ones included.
