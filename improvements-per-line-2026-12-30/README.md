# How many improvements did one line of generations ever make?
30 December 2026. **Exploratory: a new count over finished rows** of [the history of 3,584 generations](../generation-history-2026-12-28). No new experiment. The counting program was written by an AI coding agent, not by CAIN-42.

**Most lines improved once and then stood still. No line improved more than three times, and none five times in a row.**

396 lines of 6 or 8 generations with scores on tasks never used for a decision. An improvement means: adopted, and a higher mean score than the parent on those tasks.

| Number of lines with | 0 | 1 | 2 | 3 | 4 or more |
|---|---|---|---|---|---|
| **improvements in one line,** all 396 | 30 | 267 | 87 | 12 | **0** |
| the same, 96 lines of the complete system | 8 | 64 | 22 | 2 | **0** |
| **longest run without a break,** all 396 | 30 | 335 | 29 | 2 | **0** |

- **No line ended below its start,** 365 ended above it. This count does not compare with lines that inherit nothing.
- **The exam lets worse programs through now and then:** 29 adopted steps were worse than their parent on the held-out tasks, 5 of them in the complete system.

## Limits
- Counted afterwards, without a plan fixed before.
- **It does not say how much room the tasks had left.** Standing still can come from the engine or from the tasks.
- The lines share tasks and starting programs, so they are not 396 independent trials. 300 of them are control arms.
- A higher mean is no significance test for a single step, so some of the second and third improvements are luck. Stage 13's own check let 8.5% of false acceptances through where 5% was allowed.
- Tasks made by the project itself; the engine is private. Not counted: Stage 14, which has no held-out scores, 96 generations without a kept record, and the main line G0 to G15.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 -I check.py` counts again from the published generations, compares each line with `lines.csv` and the output with `check.txt` (Python 3 only, about a second).
