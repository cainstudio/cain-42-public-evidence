# How far ahead does forecasting still pay?
30 December 2026. **Exploratory: a second look at finished rows** of [the forecast mixtures](../forecast-mixtures-2026-12-30). The questions were written down before the only run ([QUESTIONS.md](QUESTIONS.md)); the overall results of that test were known. Old public data, so **no forecast of the future**. Textbook methods; the program was written by an AI coding agent, not by CAIN-42.

**A usual average of seven methods beat "nothing changes" near and far. Its lead over "same as last season" was not shown far ahead.** Both are easy rivals.

1,307 real series from seven public data sets. The steps ahead of each set (6 to 12 weeks or months) are cut into three equal parts. Change of the error of the median forecast, minus is better, 95% intervals over the seven sets:

| Steps ahead | Against "nothing changes" | Against "same as last season" | 80% range held |
|---|---|---|---|
| near | -21.3% (-43.7 to +1.1) | -29.4% (-52.7 to -6.1) | 80.2% |
| middle | -23.8% (-44.2 to -3.4) | -19.0% (-38.2 to +0.2) | 80.4% |
| far | -17.7% (-29.9 to -5.6) | **-7.0% (-28.6 to +14.7)** | 82.4% |

- **For weekly electricity use the average was worse** than last season from the middle on: +16% and +41%.
- **The ranges hold 80% only on average:** 63% to 71% for electricity, 73% to 77% for road traffic, up to 93% for cash machines.
- The lead over last season shrinks with distance by 22 points (1 to 44). That is only a hint, and expected: without one of four of the seven sets the interval includes 0.

## Limits
- Against three simple mixtures the same data [showed no useful gain](../forecast-mixtures-2026-12-30).
- Seven data sets, many comparisons, not corrected. Both rivals are also members of the median; without them the result is nearly the same (counted by the second session, not in this folder).
- A second AI session of this project counted the whole table with its own program: same numbers. That is an internal check.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 -I check.py` counts every number from the rows in `forecast-mixtures-2026-12-30` (Python 3 only, a few seconds). Our output: `check.txt`.
