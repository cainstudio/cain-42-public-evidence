# E172 and E179, checked again from the raw rows
29 December 2026. Both experiments are from 24 November 2026. An AI agent of the same project recalculated them with new code. **An internal check, not an independent replication.**

| | Asked | Answer after the check |
|---|---|---|
| **E172** | Can CAIN improve its own improvement process? | **Yes, one step, in this small world.** No gain on wording it had never seen |
| **E179** | Do gains build up over generations? | **Two generations in a row, in 4 of 4 chains.** Compounding not established by its own rule; not a second-order test |

Both use the same small world: a program reads short reports, plans tests and picks the best option. Eight ready-made changes to that program exist, all written by people or AI assistants. CAIN chooses among them; it writes none. Score from 0 to 1.

## E172: the improvement process changes itself
The process has six settings, such as how many problems each change is tested on, or whether changes are combined. CAIN's search tried other settings in four rounds and kept what gave better improvements. Then the old and the chosen process had to improve the program in 40 new campaigns, with the same limit of 1,152 test runs.

| Chosen process against | First test, 40 campaigns | Repeat, 20 new campaigns |
|---|---|---|
| **its first version** | **+0.067** [+0.059, +0.076]; 39 better, 1 worse | **+0.077** [+0.066, +0.088]; 20 better |
| a random process | +0.055 [+0.044, +0.066] | +0.066 [+0.050, +0.082] |

**What limits it**
- **The gain sits almost entirely in one of three wordings of the reports:** +0.218 on wording B, +0.012 on wording A. **On wording C, which the search never saw, it is exactly 0 in every campaign.** The original report lists this as "PASS", meaning "not worse". We read it as: the better process did not carry over.
- **The start was weak.** People had already found a better process in an earlier experiment (E166); E172 asked whether CAIN finds one by itself. From a stronger start ([E170](https://github.com/cainstudio/cain-42-e150-174-evidence/tree/HEAD/bundles/e170-second-order-rsi-2026-11-24)) it found nothing better.
- **One step.** The improved process was not used to improve itself again.
- "Random process" is a single draw, not many.

## E179: two generations in four chains
Each generation starts from the program of its parent and looks for further changes. Parent and child then meet in 16 new campaigns.

| Chain | Generation 1 against the start | Generation 2 against generation 1 | Generation 3 |
|---|---|---|---|
| main | +0.080 [+0.070, +0.090] | +0.178 [+0.157, +0.198] | nothing better found |
| repeat 1 | +0.075 [+0.058, +0.091] | +0.168 [+0.152, +0.184] | nothing better found |
| repeat 2 | +0.092 [+0.081, +0.103] | +0.177 [+0.160, +0.193] | nothing better found |
| repeat 3 | +0.079 [+0.068, +0.090] | +0.197 [+0.181, +0.213] | nothing better found |

| Question | Answer |
|---|---|
| Do the published numbers follow from the rows? | Yes, all eight comparisons, 4,608 rows |
| Was the rule fixed first? | Yes by our records: plan fixed at 14:16 UTC, before the runs. It asked for **three** generations in the main chain and in two of three repeats. All chains reached two. **Verdict then and now: COMPOUNDING NOT ESTABLISHED** |
| Were exam tasks new? | Yes, made from secret numbers whose fingerprints were fixed first |
| Was computing equal? | Every search had the same limit. Child and parent took the same exam |
| Are the four chains independent replications? | **No.** Same programs, same maker of tasks, same team; only the random numbers differ. They are repeats |
| Did the improving get better? | **Not tested.** The improvement process was the same fixed setting in every generation |
| Why did generation 2 gain more? | Partly the order of search. Its one change, `halving`, brings +0.158 even on the very first program; a filter hid it from generation 1. This is a known method, not an invention |
| People involved? | Yes: tasks, the eight changes and the rules were designed by the team |

### Run again, 29 December 2026
All four chains were run again from their published secret numbers, with the unchanged programs on our own computer. **Every one of the 4,608 rows came out identical,** and so did the course of the search. This shows that the results can be reproduced; it is not a replication by others.

### Did it need two generations?
We suspected that generation 2 only repaired the filter of generation 1. [A control, fixed before its run](PLAN_ONE_GENERATION.md), tested that in six new lines: a single generation without the filter against the usual two.

| Line | One generation minus two | 95% interval | Campaigns better / worse |
|---|---|---|---|
| 0 | -0.062 | -0.073 to -0.050 | 0 / 16 |
| 1 | -0.081 | -0.102 to -0.061 | 0 / 16 |
| 2 | -0.098 | -0.114 to -0.082 | 0 / 16 |
| 3 | -0.068 | -0.076 to -0.059 | 0 / 16 |
| 4 | -0.064 | -0.074 to -0.054 | 0 / 16 |
| 5 | -0.064 | -0.073 to -0.055 | 0 / 16 |

**By the reading fixed before: "Going through two generations mattered in E179." Our suspicion was wrong.** The single generation found `halving` at once, but only one more change; two generations found seven in every line.
**Not separated:** the single generation had half the computing (1,152 test runs per episode against two times 1,152). Whether one long search with the full amount does as well is open. The control was written after E179's results were known, so it is exploratory. The verdict on compounding stays: **not established.**

## Check it
```
python3 -I recalc_e172.py
python3 -I recalc_e179.py
python3 -I recalc_one_generation.py
```
E172 is calculated here from means per campaign and wording; all rows are in the [original bundle](https://github.com/cainstudio/cain-42-e150-174-evidence/tree/HEAD/bundles/e172-self-improved-process-2026-11-24). The rows of E179 are in this folder and in its [original bundle](https://github.com/cainstudio/cain-42-e175-199-evidence/tree/HEAD/bundles/e179-compounding-generations-2026-11-24). Both bundles bring their own check program. The engine is private. Intervals are 95%, over campaigns.
