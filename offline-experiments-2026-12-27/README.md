# Finished offline experiments, 27 December 2026
Raw score tables behind 15 finished experiments and scans, the failed ones included.

**Status: offline engineering outside the approval path, not governed runs.** One party planned, ran and checked them. Several are exploratory. AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. LEVEL E: NOT ESTABLISHED. Independent external replications: 0.

**In one sentence:** a learned way of writing programs helps a little and stays, but it does not keep growing over generations, and most other ideas did not help.

    python3 -I offline-experiments-2026-12-27/check.py

This calculates the numbers below again from the tables. It cannot show that the engine really produced the scores: the engine is private.

| Question | Result (quality from 0 to 1, 95% interval) | Reading |
|---|---|---|
| Does a learned way of making programs help on new kinds of tasks? | +0.0038 [+0.0033, +0.0043], 60 lines | **yes, small** |
| Is it more than extra compute? | +0.0016 [+0.0012, +0.0021] | yes, small |
| Does it hold on 60 new lines? | +0.0036 [+0.0032, +0.0041] | yes, by the same project |
| **Does it keep growing over generations?** | generation 8 minus 4: +0.0004 [-0.0000, +0.0009] | **not shown** |
| Does the gain survive learning other tasks? | +0.0001 [-0.0003, +0.0004] | kept; but the second learning added nothing, so this is no proof against forgetting |
| Can three settings by hand do the same? | +0.0030 [+0.0025, +0.0035] | mostly, about 83% of the gain |
| Crossover that makes only legal programs, against the old one | -0.0084 [-0.0155, -0.0013] | **worse** |
| Two crossovers compared on 60 pairs | exactly 0 | our mistake: they were the same operator |
| Choosing the next experiment by evidence, not by schedule | +0.0061 [+0.0028, +0.0094] | yes, below the 0.01 called worthwhile; plain greedy choice did as well |
| Tuning that choice, or knowledge from earlier runs | about 0 | no gain shown |
| Repaired reuse of program parts, whole engine | +0.0007 [-0.0032, +0.0045] | not shown |
| Teams against one searcher, same compute (pilot) | silent team -0.0126 | **no honest team won**; believing one lying member cost 0.25 |
| Testing champions again before delivery (six lines, no plan) | +0.0291 [+0.0032, +0.0549] | better than the luckiest one; the search itself was not shown to help |
| Is there room for improvement on 80 kinds of choice tasks? | largest room 0.024 | **no**, 0 of 80 pass |
| On 18 kinds of ordering tasks? | first scan 3, second scan 13 of 18 | first scan failed and stays failed; the second used new problems and the same limit |

Three more tables: `part_effects_unseen_kinds.csv` (main prediction failed, p = 0.25), `context_of_parts.csv` (judging parts by context: no gain shown) and `champion_memory_9_lines.csv` (all differences within the noise).

**Not included:** programs, formulas, learned settings and code of the private engine. `original`, `old` and `new` are names of settings; `line` is one independent repetition.
