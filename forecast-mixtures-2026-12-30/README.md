# Forecasts: passing on which methods work brings no useful gain over a simple mixture
30 December 2026 (counted on 29 December). Exploratory internal test on old public data that has long been known, so these are **not forecasts of the future**.

**A mixture of forecasting methods, learned on other data sets, beat the usual average by about 4%. Against three simple fixed mixtures the gain disappears: -0.8, +0.5 and +0.3% (minus is better).**
**Known methods, no new one, no AI model in the loop. The programs were built by an AI coding agent. First-order learning at most; this is not self-improvement.**

Seven usual methods forecast 1,307 real series from seven public data sets: tourism, hospitals, the US economy, bank competition, cash machines, road traffic, electricity. Six data sets teach how much weight each method deserves; the seventh is the test, each in turn. Learning sees the first two starting points of each series, counting the last three.

| Mixture | Scaled error, less is better | Learned shares against it |
|---|---|---|
| **shares learned on the six other data sets** | **0.981** | |
| plain mean of the seven methods | 1.016 | -3.3%, better in 5 of 7 sets |
| median of the seven methods | 1.026 | -4.3%, better in 6 of 7 |
| simple: all but "last value" | 0.987 | **-0.8%, better in 5 of 7** |
| simple: last season, trend, Theta, pooled regression | 0.975 | **+0.5%, better in 4 of 7** |
| simple: trend and pooled regression | 0.990 | **+0.3%, better in 4 of 7** |
| shares learned on the test set's own past | 0.945 | +4.7%, better in 1 of 7 |

The percentages are means over the seven sets of the change within each set.

## What we got wrong first
We first reported the 4% as a gain. A second AI session then pointed out that the plain mean and the median contain poor methods, which makes any learned mixture look good. **The rivals were too weak.** We had made [the same mistake](../textbook-is-enough-2026-12-29) a day earlier.
The three simple mixtures were named after the first table had been seen. So they show that the gain is fragile, not that they would win on new data.

## Does more experience help?
Learned from 1, 2, 3, 4, 5, 6 other data sets, against the median: -0.7, -2.9, -4.1, -3.2, -3.9, -4.2%. Six sets beat one in 7 of 7 cases, but six against three only in 4 of 7: **it helps at first and then levels off.** With a single teacher, one data set became 11.4% worse.

## Also negative
Ranges meant to hold 80% of the outcomes held 67% (electricity) to 89% (hospitals).

## Limits
- Seven data sets are few. By a rough estimate of the second session, an exam with twelve would find a true gain of 2% over the median in only 13% of cases.
- Every data set also taught the others, so the seven comparisons are not independent.
- Half of all series were set aside by a fixed rule and were not read out; nothing here was counted on them. A separate planned test on new sources was run later: [new real records](../new-real-records-2026-12-30).
- Seven bank series were too short and left out; that rule was written before any error was seen, but after the lengths were known.
- Weighing forecasts by learned shares is well known (stacking; passing on between series: Montero-Manso and others 2020).
- The second session recounted with a program of its own and got -1.0, +0.2 and -0.1% for the three simple mixtures: the same conclusion. Both sessions run on AI models of the same family, so this is an internal check.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
- `python3 -I check.py` counts every number in the table and the text again from the rows, except the estimate for twelve sets and the second session's numbers (Python 3 only, a few seconds).
- `python3 learn.py` learns all 231 sets of shares again (needs numpy, less than a minute).

`rows.csv.gz` holds outcomes and the seven forecasts, divided by the usual change of each series and rounded to six digits. The program that made the forecasts from the original data is not included, so that step cannot be repeated from here.

**Data:** adapted from the Monash Time Series Forecasting Repository (Godahewa and others 2021), CC BY 4.0, Zenodo records [4656096](https://zenodo.org/record/4656096), [4656014](https://zenodo.org/record/4656014), [4654833](https://zenodo.org/record/4654833), [4656125](https://zenodo.org/record/4656125), [4656135](https://zenodo.org/record/4656135), [4656141](https://zenodo.org/record/4656141), [4656042](https://zenodo.org/record/4656042). The rows stay under CC BY 4.0.
