# Small look for Directive 141: how far ahead does forecasting still pay? (exploratory)
Written 30 December 2026 before the first run. Data: public rows of `forecast-mixtures-2026-12-30` (old data, overall results known). One run, no choice afterwards.
- Steps ahead of each data set are cut into three equal parts: near, middle, far. Only the last three starting points count.
- Forecast: **median of the seven methods** (the usual average, not the mixture picked later).
- Rivals: "last value" (nothing changes) and "last season". Change of the mean error in percent within each set, mean over 7 sets, 95% t interval (unit: data set).
- Ranges for 80%: width from the first two starting points, for each step ahead; share of outcomes held in near, middle, far.
- Also: far minus near for both, paired over the sets.
