# Software that designs a better schedule, after a learned chooser failed to beat a simple rule (29 December 2026)
Five exact methods solve the same 0/1 knapsack problem. All give the best answer; one may need a thousand times longer than another. Which should run first, and for how long? Two planned tests, each on eight kinds of problems never used before.

| Test | What won | What was lost or not shown |
|---|---|---|
| **1. A learned chooser** (`choose/`), 306 groups of new kinds | Stopping a choice that takes far too long: cost **0.77** (0.66 to 0.88) of sticking to it | **Not better than a simple fixed rule** (1.04, 0.94 to 1.16). **Much too sure of itself on new kinds:** 15 points too high. More varied experience: not shown. Inputs that look important are the ones that matter: not shown |
| **2. Schedules designed by evolution** (`invent/`), 310 groups of other new kinds | Cheaper than all four rivals: tuned fixed rule **0.92** (0.88 to 0.96), greedy schedule **0.86** (0.83 to 0.89), random design with equal trials **0.93** (0.90 to 0.96), best two-way rule **0.91** (0.87 to 0.94) | The gain is small. On two of eight kinds the fixed rule was slightly better |

Numbers are cost ratios with 98.75% intervals; below 1 is cheaper. Test 2 was made because test 1 failed to beat the simple rule.

## Check it yourself
- `python3 -I recheck.py` (under a minute, only Python): both exams counted again. Our output: `recheck.txt`. Random resampling differs from the main report, so the last digit of an interval can differ.
- `python3 -I recheck.py --solve` (needs a C compiler): makes all 4,960 problems again, solves every 20th with all five methods, and really executes the best design. Our output: `really-solved.txt`, no difference, no wrong answer.
- Plans fixed before the runs: `choose/PLAN.md`, `invent/PLAN.md`; their hashes: `FROZEN_HASHES.txt`. What we can show for the order is our own record, not an outside time stamp.

## Limits
- One type of problem, five methods. Cost is **counted steps** times a fixed time per step, not a stopwatch; it assumes that a stopped method can go on later. The effort of designing (3,000 trials per design) and of looking at a problem is not counted.
- Problems that no method solved within 50 ms are left out for every rival: 321 of 3,680 in test 1, 96 of 1,280 in test 2.
- Schedules of solvers and choosing by nearest neighbours are known ideas. **No claim of novelty:** evolving such schedules has been known since at least 1999 ([Stenz and Wolf](https://cdn.aaai.org/FLAIRS/1999/FLAIRS99-062.pdf), for theorem provers); ours is a variant for another kind of problem. No full literature search was done. The greedy rival is our own version of a published method (Streeter and Golovin).
- An AI agent wrote the programs, the plans and the new kinds of problems. CAIN-42 has no language model inside.
- **This is not self-improvement:** the designer does not change itself.
- The finished designs are here; the program that evolved them is not, so the search itself cannot be repeated from this folder. The frozen lists name it and a few other files that are not here.
- One test failed when the plan of test 2 was frozen, and the run was started anyway: see `invent/DEVIATIONS.md`.
- Checked inside the same project only. Independent replications: none.
