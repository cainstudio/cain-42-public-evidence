# Two tests on new real records: warnings not shown cheaper than habits, learned mixtures not shown better than a simple one
30 December 2026. Plans, programs and forecasts were locked before the data were downloaded. **The warnings had looked more hopeful on earlier data; the mixture had already shown no gain over simple mixtures there.**

Real time series from public collections that no program of ours had used before: shop sales, web page views, air quality, weather, car traffic, pedestrians, COVID records, Bitcoin, and the three M forecasting competitions. 15 sources with 24 records were chosen by a written rule; two sources (car parts, solar power) fell out by that rule, because their series are too short. **13 sources, 22 records and 3,867 series remain.** The unit is the source. All intervals are 95%.

These are old values held back from the programs, not forecasts of the real future.

## 1. Are warnings chosen by chances cheaper than simple habits? Not shown
The rule warns when the chance of an event is high enough. A needless warning costs 1, a missed event 1, 3 or 10. The chance comes from the usual size of the method's own past misses (a bell curve). It had to beat both rivals. Minus is better.

| Missed event costs | Against the better of "always warn" and "never warn" | Against "how often did it happen before" | Verdict |
|---|---|---|---|
| **1** | +0.006 (-0.059 to +0.072), cheaper in 9 of 13 | -0.044 (-0.099 to +0.011), cheaper in 9 of 13 | **NOT SHOWN** |
| 3 | +0.006 (-0.043 to +0.055), 6 of 13 | +0.004 (-0.066 to +0.075), 8 of 13 | none |
| 10 | +0.015 (-0.015 to +0.046), 4 of 13 | -0.039 (-0.121 to +0.043), 9 of 13 | none |

- By the locked plan, the second and third row get a verdict only if the row before is won.
- **The first look on seven earlier data sets had been better:** -0.078 (-0.157 to +0.002) and -0.035 (-0.062 to -0.009) for the first row. The lead over "always or never" did not come back; a small lead is not ruled out.
- The first rival is strong: the better of the two habits is picked for each kind of event and each record afterwards. In real life nobody knows it beforehand.
- **Simpler still, looked at afterwards:** warning whenever the middle forecast itself shows the event. At cost 1 it was 0.029 cheaper than our rule on average (-0.010 to +0.068, not shown); at cost 3 it was far worse.
- The AI session had given the first row a chance of 50% to be won, the second 40%, the third 15%.

## 2. Does experience from other data make a better mixture of forecasts? Not shown against the simple one
How much weight each usual method gets was learned on [seven older data sets](../forecast-mixtures-2026-12-30) and then used unchanged. **This part is a description without a verdict;** the plan says why: with 12 to 14 sources a true gain of 2% would be found in only about 13% of such tests. Eight rivals, intervals not corrected for that.

| Learned mixture against | Per cent more error, minus is better | Better in | Second way of counting |
|---|---|---|---|
| **best simple mixture:** equal parts of smoothing, smoothing with trend and pooled regression, picked on the old data | +1.1 (-2.0 to +4.2) | 8 of 13 | also worse |
| **equal parts of the methods that know the season** | -1.9 (-5.9 to +2.2) | 7 of 13 | also better |
| a mixture like that of the M4 competition | -4.9 (-10.0 to +0.2) | 9 of 13 | also better |
| Theta, a well-known method | -1.7 (-9.4 to +6.0) | 6 of 13 | also better |
| plain mean of the seven methods | -2.9 (-7.5 to +1.7) | 7 of 13 | also better |
| median of the seven methods | +0.3 (-8.8 to +9.4) | 6 of 13 | also worse |
| the same learning from three old data sets | -1.1 (-2.0 to -0.1) | 10 of 13 | also better |
| the same learning from one old data set | **-3.7 (-5.0 to -2.3)** | 13 of 13 | also better |

- By the plan the first two rivals count most. Against both, the interval includes zero.
- **Learning from seven data sets was better than from one,** in all 13 sources. Against three the lead is small and would not survive a correction for eight comparisons. The learned mixture was still not shown better than a simple one.
- **The ranges promised too much.** They were meant to hold 80% of the values; they held 58% (M1) to 92% (Dominick shops). Only 4 of 13 sources lay between 70 and 90%.
- The three forecasts of the AI session, with chances of 10, 20 and 35%, all did not come true: a gain of at least 2% over the first rival, the same over the second, and ranges that hold in half of the sources.

## Limits
- 13 sources are few, and some are related: two COVID sets, two of car rides. The intervals are wide; small real gains may exist.
- The AI model behind the sessions knows published results on some of these sets (M1, M3, M4) from its training. Therefore a rule chose the sets and nothing was tuned on them.
- The costs of the warnings are made up, and nobody acted on a warning.
- Known methods. No generations, no second order, no self-improvement, and no CAIN-42 engine took part.
- An AI agent wrote plans, programs and page. A second session attacked both plans and wrote its own counting programs before the download. They were run first, and all verdicts and numbers agree: an internal check.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 -I check.py` compares the hashes of the locked files and counts both tests again from the raw rows (Python 3 only). Our output: [check.txt](check.txt). The second counts (`second_count.py` in both folders) need scipy; the one for part 2 also needs `python3 -I check.py --split FOLDER` first.
The series themselves are not here. They come from the public [Monash forecasting collection](https://forecastingdata.org) (licence CC BY 4.0); [SETS.md](SETS.md) names every record, and `shares/newsets.py` loads them.
In [warnings/PLAN.md](warnings/PLAN.md) and [shares/PLAN.md](shares/PLAN.md), as locked, codes such as f6865c name AI sessions. The home folder of our computer is written `HOME_/` in the public copies; `check.py` puts the original back before it compares the hashes. The files that these programs load from the older data sets are not all here.
