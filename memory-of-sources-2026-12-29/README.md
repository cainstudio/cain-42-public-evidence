# Does it help to remember how good each source is?
29 December 2026. Exploratory internal test. The questions of both runs were written down before the runs; there was no locked exam plan.

**Yes, a little, when each round brings few facts. But looking at all the old statements again is better than the record. This is not compounding and not self-improvement.**
**Known methods, made-up facts and made-up sources. No text is read and no AI model takes part. The programs were built by an AI coding agent.**

Ten sources report on 8 new facts in each of five rounds. Some copy each other, some report late, none is always right. The record keeps, from round to round, how often each source was right, how late it reports and whom it copies. A right answer brings 1 point, a wrong one -2, "unknown" 0. All numbers are means of rounds 2 to 5.

| Control run, 80 series | Points per fact | Wrong answers | Best guess right | Brier error, less is better |
|---|---|---|---|---|
| new start in every round | 0.354 | 0.175 | 0.764 | 0.170 |
| new start with double computing | 0.355 | 0.175 | 0.762 | 0.170 |
| **record, checked before use** | **0.407** | 0.147 | 0.767 | 0.152 |
| record, believed blindly | 0.424 | 0.138 | 0.774 | 0.149 |
| record with mixed-up names, checked | 0.352 | 0.176 | 0.764 | 0.171 |
| record with mixed-up names, believed blindly | 0.095 | 0.250 | 0.657 | 0.242 |
| **all raw statements so far at once** | **0.441** | 0.134 | 0.780 | 0.145 |

| Question | Points per fact, 95% interval | Answer |
|---|---|---|
| Record against a new start, first run | +0.062 (+0.035 to +0.090) | supported |
| The same, control run with new series | +0.054 (+0.032 to +0.075) | supported again |
| Record against a record with mixed-up names | +0.056 (+0.032 to +0.080) | supported: knowing these sources is what helps |
| Record against all raw statements at once | -0.033 (-0.050 to -0.017) | **the record is worse** |
| **Does the advantage grow from round 2 to round 5?** | +0.039 (-0.041 to +0.120) | **not shown** |

## What goes with these numbers
- **More observations help; the record keeps part of that help.** It is a shorter, slightly worse summary.
- **It helps to know when to answer, hardly what the answer is.** The first run showed more right best guesses (+0.022); the control run did not confirm it (+0.004, -0.005 to +0.012).
- **A wrong record believed blindly does great harm.** In this run, checking it first prevented that, at a small cost while the record is right.

## Limits
- One made-up world, written by the same AI session as the methods.
- In the first run the record also beat a textbook method that keeps only the quality of each source (+0.076). That is a weak rival. A stronger usual method was tested later, in [a run of its own](../textbook-is-enough-2026-12-29); the memory was not tried together with it.
- Small trials that are not in this package showed no gain with 40 facts per round. In small trials with sources that were exchanged midway, an earlier version of the check did not prevent all of the harm.
- The control run was asked for by a second AI session, which then counted both runs from the raw rows with its own program and repeated six series; all agreed. Both sessions run on the same AI model, so this is an internal check. That session had seen the first results before it counted.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 -I check.py` compares the hashes and counts again from the raw rows (Python 3 only, about a second).
New rows (needs numpy): `python3 confirm.py run 40 30000 c1.npy` and the same with 40000 give the first run; `python3 controls.py run 40 50000 k1.npy` and the same with 60000 give the control run. Our numpy files are given here as text.

| File | Content |
|---|---|
| [CONFIRM.md](CONFIRM.md), [CONTROLS.md](CONTROLS.md) | the questions as written before each run. Codes such as f6865c name AI sessions |
| [rows_first.csv](rows_first.csv), [rows_controls.csv](rows_controls.csv) | one line per series, round and method; methods are numbered in the order of `ARMS` in the programs |
| [room.py](room.py), [inherit.py](inherit.py) | the made-up world and the methods |
| [confirm.py](confirm.py), [controls.py](controls.py) | the two runs |
