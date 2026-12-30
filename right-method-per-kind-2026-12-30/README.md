# How much could the right method for each kind of problem bring?
30 December 2026. **Exploratory: a second look at finished rows** of [the planned coordinator test](../coordination-and-memory-2026-12-29). No new experiment. The programs were written by an AI coding agent, not by CAIN-42.

**Nothing is shown.** Even told the kind of problem for free, choosing the best arrangement for each kind was not shown to beat one good method for all, and organising several methods was not shown to beat the right single one.

320 problems of 8 kinds, nine arrangements of classical search methods, equal work. The arrangement is chosen on nine tenths of the problems of a kind and scored on the rest. Log scale, **minus is better**, 99% intervals:

| Comparison | Difference |
|---|---|
| best arrangement per kind, against tabu search alone | -0.106 (-0.226 to +0.044) |
| right single method per kind, against tabu search alone | -0.079 (-0.199 to +0.025) |
| any arrangement per kind, against the right single method | -0.027 (-0.130 to +0.114) |
| only organisations of several methods, against the right single method | +0.059 (-0.089 to +0.212) |
| the coordinator, against the right single method | +0.039 (-0.079 to +0.164) |
| the coordinator with feedback, against without | -0.015 (-0.044 to +0.014) |

**Corrected before publication:** our first version treated the choice as given and called the first row shown (-0.207 to -0.008). When the choice is made again in each of the 2,000 draws, it is not.

## Limits
- Looked at afterwards, on rows already used for other tests.
- An upper view: the choice was told the kind. A system would have to find it out and pay for that.
- "Single method" means the three with a column of their own: annealing, tabu search, kick and climb. Five methods took part.
- One form of problem, no engines of CAIN-42. "Not shown" does not mean that there is no gain.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 -I check.py` compares `arrangements.csv` with the published rows and counts the table again, in about ten seconds (Python 3 only). Our output: `check.txt`.
