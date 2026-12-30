# Can a digital twin foretell what a change does to a real system?
30 December 2026. **Exploratory:** no plan was locked before, one run, and the main comparison was added after a second session's attack.

**On average the simplest twin did best, once it started from the measured time (found afterwards). Letting the twin guess the hidden structure was not shown to help. When the real system had a part the twin did not know, its guess was wrong and did harm; an alarm noticed that in all 24 cases.**

**Known methods (queue simulation, model choice). All programs were written by an AI coding agent. This is not self-improvement, and no CAIN-42 engine took part.**

## What was done
- **Real side** ([real.py](real.py)): 96 small job systems. Worker threads really take jobs from a queue and really wait; the times come from the clock. 300 jobs per run, 115,200 in all. The jobs are waits, not useful work.
- **Four hidden kinds,** 24 systems each: plain; jobs share a lock; jobs slow each other down; all workers pause regularly. **The pause was left out of the twin's list on purpose.**
- **The twin** ([twin.py](twin.py)) sees one ordinary run, never the kind. It foretells the mean time a job spends in the system after three changes: 1.4 times the jobs; two workers instead of three; twice the jobs with twice the workers.
- **"From the measured time"** means: the measured time before the change, plus the twin's own forecast of the difference.
- **Error:** size of log(foretold / real), averaged over the three changes. 0.58 is about a factor of 1.8.

## Result
| Forecast | All 96 | Plain | Lock | Slow | Unknown pause |
|---|---|---|---|---|---|
| nothing changes | 0.751 | 0.403 | 0.854 | 1.237 | 0.509 |
| textbook queue formula | 0.731 | 0.249 | 0.909 | 0.942 | 0.824 |
| correlation only | 0.608 | 0.315 | 0.699 | 1.014 | 0.404 |
| simplest twin | 0.655 | 0.182 | 0.680 | 0.875 | 0.884 |
| twin that chooses a structure | 0.584 | 0.237 | 0.560 | 0.599 | 0.940 |
| **simplest twin, from the measured time** | **0.501** | 0.175 | 0.673 | 0.857 | **0.298** |
| twin that chooses, from the measured time | 0.575 | 0.229 | 0.552 | 0.595 | 0.923 |

| Choosing a structure minus not choosing, both from the measured time (minus: choosing helps) | 95% interval |
|---|---|
| all | +0.074 (-0.019 to +0.167), not shown |
| slow | -0.262 (-0.424 to -0.100), helps |
| lock | -0.121 (-0.273 to +0.031), not shown |
| plain | +0.055 (-0.002 to +0.111), not shown |
| unknown pause | **+0.625 (+0.488 to +0.763), harms** |

- **A wrong explanation does the harm, not the missing part.** The simplest twin lacks the pause too, and does well there.
- **The alarm** asks whether the twin reproduces the run it was built from. It rang in 24 of 24 systems with the pause and in 0 of 72 others.
- **A quiet alarm does not mean a good forecast:** among the known kinds it says nothing about the size of the error (0.51, where 0.50 is chance).
- The right structure was chosen in 37 of 72 systems of the known kinds.
- The choosing twin is too sure of itself: its 95% range holds in 64%.

## What we got wrong first
Our first text said "an incomplete twin is worse than none". A second AI session of this project found that a simple rival was missing, the twin that starts from the measured time, and that this rival refutes the sentence. Its program is [anchor.py](anchor.py); the first session recalculated the main number separately (0.497 against 0.501, other random numbers).

## Limits
- One AI session wrote the real systems and the twin, and knew three of the four kinds. That favours the twin.
- Many comparisons, no correction. The best row was found afterwards.
- The truth is one run of 300 jobs per change, some near full load. Part of each error is chance: even a simulator told the truth has 0.251 on the 72 systems of the known kinds.
- The correlation rival is weak: for "twice of both" it always says "no change".
- One size of pause (60 of every 400 ms). A smaller one might not ring the alarm.
- Other programs were running on the computer, so waits can be a little longer than ordered.
- Both sessions use AI models of the same family on the same computer: an internal check.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
- `python3 -I check.py` recalculates the tables from the raw times and the stored forecasts (Python 3 only, a few seconds).
- New forecasts from our raw times (numpy): `gunzip -k real-*.gz`, then for 8, 40 and 72 `python3 twin.py real-8.jsonl > out-8.jsonl`, then `python3 score.py out-*.jsonl` and `python3 anchor.py`. `score.py` draws its intervals at random, so they differ slightly from this page.
- New real runs: `python3 real.py 8 40 > real-8.jsonl` (about three minutes). The times will differ, because the clock is real.
