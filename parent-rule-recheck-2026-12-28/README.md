# Four parent-rule comparisons, recalculated (28 December 2026)
Which rule for choosing parents finds better formulas for online bin packing, at the same number of measured candidates? CAIN's archive search was compared with rules from OpenEvolve and the Darwin Goedel Machine. **Rules only, not the whole systems, and no language model.** The task was chosen by CAIN, and its archive was developed on it.
**Verdict: QUALIFIED.** The four reported wins are calculated correctly from intact files. They do not show that CAIN's parent rule is the best one, or that the parent rule is the cause.

Written by another session of the same project, without the original analysis functions. This is not an outside check. Program: [recheck.py](recheck.py); rows: [results/rows.jsonl](results/rows.jsonl); numbers: [results/recheck.txt](results/recheck.txt); replay: [results/replay.txt](results/replay.txt).

## What holds
- All seven frozen files matched their list. The plan was committed at 21:02:02 UTC, before the rows file was created (21:02:28). The search programs and that commit are not in this package, so this point cannot be checked from here.
- 560 of 560 rows, none missing or excluded, 1,000 measured candidates in each. rows.jsonl: 2db9da55...abeb.
- Paired by task: 40 pairs, the mean of two worlds each. The task is the unit; worlds are not counted as extra samples.

| CAIN archive minus | Mean, points of waste | 95% interval (t) | Better : worse | Holm p, Wilcoxon (approximation) | dz |
|---|---|---|---|---|---|
| OpenEvolve, default | -0.519 | -0.786 to -0.252 | 28 : 12 | 0.0008 | -0.62 |
| OpenEvolve, cells | -0.613 | -0.898 to -0.327 | 30 : 10 | 0.0007 | -0.69 |
| DGM rule | -0.674 | -0.902 to -0.446 | 32 : 8 | 0.00004 | -0.95 |
| DGM rule, rescaled | -0.578 | -0.818 to -0.339 | 31 : 9 | 0.0002 | -0.77 |

The original p values (0.00054, 0.00041, 0.00001, 0.00007) come from scipy's version of the test and differ slightly; every conclusion is the same. Sign-flip and sign tests agree. The direction is the same in both worlds.

## Replay: 12 of 14 identical, OpenEvolve cannot be replayed exactly
14 searches were run again (task 0 weibull, task 39 uniform, all arms). All CAIN, greedy, random and DGM rows came out identical. Both OpenEvolve arms matched on task 0 and differed on task 39.
One stored result (task 39, uniform, OpenEvolve default: 2.84) gave 4.34, 4.61, 3.37, 3.95 and 4.59 in five new runs. Fixing PYTHONHASHSEED does not help. Two traced runs had the same random state and parent, then a different mate. OpenEvolve gives some programs `uuid4` identifiers, which no seed controls; that is the likely cause, not proven by a repaired run.
Consequence: the 160 OpenEvolve rows are one unrepeatable draw. This is noise and already part of the spread between tasks; no sign that it favours CAIN. New comparisons should fix the identifiers or repeat every OpenEvolve search several times.

## What limits it
1. **Plain greedy did at least as well.** Greedy 3.262, CAIN 3.336 (difference +0.075, interval -0.265 to +0.414): no difference shown.
2. **CAIN was not shown better than fresh random formulas** (-0.216, interval -0.514 to +0.081), a side result.
3. **All four outside arms had a worse mean than fresh random formulas** (3.86 to 4.01 against 3.55). That suggests a poor fit between these rules and this task, budget or score scale.
4. **"random" is not random parent selection.** It writes a new formula each time. The control needed to credit the parent rule was not run.
5. **The arms differ in more than parent choice:** which candidates are kept, how the mate is chosen, and how scores are scaled. The unscaled DGM rule sees almost equal scores here; the plan says so.
6. **Outside arms often ended where they started:** 19 to 24 of 80 searches returned the start formula, against 2 for CAIN and 14 for greedy.
7. **Home task:** CAIN's archive was developed on it. No language model was used, so whole DGM and OpenEvolve systems were not compared.

## Allowed sentence
"On one bin-packing task of our own, CAIN's archive search found better formulas than four search rules taken from or modelled on OpenEvolve and DGM, at equal numbers of candidates. Simple greedy search did as well."

## Added later: seed overlap, found by another session, confirmed here from the source
The pilot started at seed 120,000,000 and hidden instances use the task seed plus 10,000,000. The hidden instances of its three tasks therefore share their random numbers with the training instances of the main run's tasks 0 to 2. The main run's own hidden instances are not touched. The other session's recalculation without these tasks keeps all four wins (-0.460, -0.546, -0.627, -0.546). QUALIFIED stays.

## Repeat
`python3 recheck.py results/rows.jsonl out.json` (standard library, less than a minute). It recalculates the comparison from the rows. It does not run the searches again.

**AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. Independent external replications: 0.**
