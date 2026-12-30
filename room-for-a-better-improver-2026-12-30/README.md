# Is there a better improver to find? The two best candidates were not better
30 December 2026, Directives 212 and 217. **Made-up tasks, no language model, internal checks only. Not recursive self-improvement, not AGI.**

**In short**
- Before testing whether a system can learn to improve its own improver, we asked whether a better improver exists to be found.
- We tried 20 improvers and measured the two best of the others against the standard one, with new runs on new tasks. **Neither was better.** Both were slightly worse.
- By a rule fixed before the first run, the main test was therefore **not run**. Second-order improvement stays untested here.

## What was done
An improver changes a search program step by step and keeps changes that score better. Each run had 9,472 tries, except one run of design 2 with 9,600. Scores are between 0 and 1.

1. **Choosing:** 20 improvers (the standard one and 19 drawn at random from 140 hand-made variants), 4 runs each, 120 tasks.
2. **Measuring:** the two best besides the standard one, and the standard one, 24 new runs each, 160 new tasks.

| Improver | Difference from the standard one (95% interval) | Corrected p | Needed |
|---|---|---|---|
| design 1 | -0.0095 (-0.0192 to +0.0002) | 0.111 | +0.0150 |
| design 2 | -0.0031 (-0.0101 to +0.0040) | 0.379 | +0.0150 |

Both had looked better in the choosing step. The lead did not hold up on new runs; choosing the best of many makes such leads likely.

## Looked at afterwards
- The programs of the standard improver beat the program they started from by +0.0120 (+0.0064 to +0.0175). Not planned, so only a hint of ordinary first-order gain.
- **A weak rule for keeping a changed improver.** With two runs per side and the rule "mean gain at least 0.008", a change that does nothing would be kept in 28 of 100 cases, and a real gain of 0.015 in 70. A later test needs more runs.

## Limits
- A gap of 0.015 is excluded only for these two designs, at this budget, on these tasks. Smaller gaps, other designs and other tasks stay open.
- 0.015 is a high bar here: the best hand-written program we know is itself only [+0.0146](../evolved-search-programs-2026-12-30) above the start.
- Equal numbers of tries, not equal processor time. One of 152 runs had 1.4% more tries, in favour of design 2; it was still not better.
- The plan was fixed before the run in our own version history only; it was not public. Its SHA-256 is `5aa05219c38208f8192eccb850ff766c9824f8b56397031fcd72b3ae8fa19770`.
- The programs that made these rows are not public, and the designs are not described. The check covers the arithmetic, not the run.
- Three AI sessions of one owner counted this, each with its own program, with the same results. That is not an independent replication.

Independent scientific replications: 0. Second-order improvement: NOT ESTABLISHED. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it
`python3 -I check.py` calculates every number again from the tables; its output is in [check.txt](check.txt).

| File | Holds |
|---|---|
| [choosing.csv](choosing.csv) | 80 runs of 20 improvers: final score on each of 120 tasks |
| [measuring.csv](measuring.csv) | 72 runs of three improvers, and the start program: final score on each of 160 tasks |
