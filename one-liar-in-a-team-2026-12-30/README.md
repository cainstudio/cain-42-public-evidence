# Is sharing still worth it when one member lies?
30 December 2026. **Exploratory: a second look at finished rows** of [the planned rover test](../agent-in-a-grid-world-2026-12-29). No new experiment. The programs were written by an AI coding agent, not by CAIN-42.

**In the known kind of world, one liar among three turned the gain of sharing into a loss, unless the members checked who said what.** In the harder kind that harm did not show.

Three simulated rovers tell each other what they learned about the ground. In about a third of the 1,000 worlds of each kind, one of them reports it wrongly. Points per mission against three rovers that work alone, 99% intervals:

| | Worlds | Shares and checks who said it | Shares and believes all |
|---|---|---|---|
| known kind, nobody lies | 653 | +0.030 (+0.021 to +0.039) | +0.030 (+0.020 to +0.040) |
| **known kind, one of three lies** | 347 | +0.015 (+0.002 to +0.027) | **-0.030 (-0.046 to -0.014), worse than alone** |
| harder kind, nobody lies | 682 | +0.021 (+0.009 to +0.033) | +0.020 (+0.007 to +0.032) |
| harder kind, one of three lies | 318 | +0.018 (+0.003 to +0.034) | +0.029 (+0.009 to +0.050) |

- **Checking against believing all** was a planned test: with a liar +0.044 in the known kind, supported; -0.011 in the harder kind, not shown.
- When nobody lied, checking cost nothing we could see (-0.0002 and +0.0012).

## Limits
- Looked at afterwards, without a plan fixed before. Many comparisons, not corrected for their number.
- One kind of lie, a shifted report about the ground, by one member. Clever lies, secret agreements and pressure were not tried.
- The score includes the liar's own missions.
- All members had the same task. This says nothing about members with different aims.
- One small simulation. Two AI sessions of the same project counted with separate programs; all numbers agree. That is an internal check.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 -I check.py` takes the columns again from the published rover rows, compares them with `worlds.csv`, and counts every number (Python 3 only). Our output: `check.txt`.
