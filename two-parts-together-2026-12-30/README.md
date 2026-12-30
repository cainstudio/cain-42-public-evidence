# Do two parts together give more than the sum of their gains?
30 December 2026. **Exploratory: a second look at finished rows** of [the planned grid-world test](../agent-in-a-grid-world-2026-12-29). No new experiment. The programs were written by an AI coding agent, not by CAIN-42.

**Yes in the known kind of world, for a reason built in: what an agent learns helps only if it can act on it.** In the harder kind it depends on how one counts. This is not a new, emergent ability.

An agent in a small simulated world can learn the ground while it acts, and it can plan again after every step. Points per mission, 1,000 worlds of each kind, 99% intervals:

| | Known kind | Harder kind |
|---|---|---|
| neither part | -0.049 | -0.201 |
| learning alone, against neither | -0.001 (-0.007 to +0.005) | **-0.021 (-0.028 to -0.015), harm** |
| planning again alone, against neither | +0.368 (+0.347 to +0.388) | +0.136 (+0.117 to +0.156) |
| both, against planning again alone | +0.113 (+0.098 to +0.128) | +0.046 (+0.033 to +0.060) |
| **more than the sum** | **+0.114 (+0.099 to +0.129)** | +0.068 (+0.053 to +0.082) |
| more than the sum, goals reached, log odds | +0.233 (+0.176 to +0.295) | **+0.029 (-0.050 to +0.103), not shown** |

## Limits
- Looked at afterwards, without a plan fixed before; many comparisons, not corrected.
- **Not at equal computing:** both parts together need 5.0 against 3.8 milliseconds (known) and 5.5 against 4.0 (harder). Planning again with the extra computing was not run.
- **Floor:** without planning again only 9% and 3% of goals are reached, so learning alone could hardly show a gain.
- In the harder kind the pair reached no more goals, it only entered fewer forbidden cells. About a third of "more than the sum" is there because learning alone does harm.
- One small simulation. Counted twice by AI sessions of the same project, with the same method.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 -I check.py` takes the columns again from the published rows, compares them with `worlds.csv`, and counts every number (Python 3 only). Our output: `check.txt`.
