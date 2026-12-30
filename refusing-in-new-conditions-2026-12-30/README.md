# Can an agent learn to refuse when conditions are really new? A look that failed
30 December 2026. **Exploratory, no locked plan, 12 streams.** It follows [the planned test on handwritten digits](../changing-conditions-digits-2026-12-30), where an agent did no better than refusing every question when conditions were really new. Textbook methods; the programs were written by an AI coding agent, not by CAIN-42.

**Nothing gained.** We suspected that the agent is too sure because it corrects its confidence too late. We corrected it with how often its given answers had really been right. That did not help.

Points per picture against the published agent, 95% intervals, not corrected for the number of comparisons:

| | Really new | Really new, a wrong answer costs 3 | All conditions |
|---|---|---|---|
| corrected by the answers given | -0.003 (-0.013 to +0.008) | -0.002 (-0.017 to +0.013) | 0.000 (-0.001 to +0.001) |
| the same, by age of the models | +0.001 (-0.011 to +0.014) | +0.014 (-0.007 to +0.035) | -0.002 (-0.003 to 0.000) |
| told the condition (no real rival) | +0.211 (+0.142 to +0.279) | +0.465 (+0.322 to +0.607) | +0.015 (-0.012 to +0.042) |

An agent that is told the condition gains a lot. That is an upper limit; it does not prove that a rule without this hint can get there.

## Limits
- The pictures come from the training file of the planned test; the examination file was not touched.
- A second look at new streams was foreseen and not run, because there was no gain to confirm.
- Only two ways of correcting confidence. "Nothing gained" does not mean that no way exists.
- Counted by one program of the author; a second session repeated the count from the rows with the same method.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 -I check.py` counts every number from `rows.csv` (Python 3 only). Our output: `check.txt`. The agent itself is not in this folder, so the runs cannot be repeated from here.
