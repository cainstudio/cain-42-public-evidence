# A cheap switch found by search: result

**A one-line rule, found by a program among 4,026 candidates, packs better than best fit on new streams and on four kinds of streams it never saw, at the computing cost of best fit.** It also did better than the look-ahead loop it was meant to replace, which needs about nine times as long.

> Use sum of squares when the commonest size is at most 10% of the last 250 items and at most 625 bins are open; otherwise use best fit.

| Bins above the least possible, percent | Known kinds (192) | Unseen kinds (192) | Seconds per stream |
|---|---|---|---|
| best fit | 5.86 | 6.39 | 0.005 |
| sum of squares | 7.02 | 6.38 | 0.005 |
| **the switch** | **4.53** | **5.41** | 0.005 |
| random switch | 6.25 | 6.42 | 0.005 |
| memory of all 96 training streams | 4.61 | 6.38 | 0.033 |
| look ahead | 4.98 | 5.75 | 0.044 |

| Planned test | Difference (98.75% interval) | Result |
|---|---|---|
| D1 switch - best fit, known kinds | -1.33 (-1.59 to -1.07) | yes |
| D2 switch - best fit, unseen kinds | -0.97 (-1.25 to -0.69) | yes; no unseen kind above +0.10, so it **carries over** |
| D3 switch - random switch, known kinds | -1.72 (-2.34 to -1.10) | yes: the search was worth something |
| D4 switch - memory, "no loss" if the upper end is below +0.10 | -0.08 (-0.28 to +0.13) | **not shown** |

Forecasts of the AI agent: D1 0.75 yes, D2 0.45 yes, D3 0.97 yes, D4 0.55 no. The seconds include small set-up costs. Search: 654 seconds on a busy server.

## Checks and attempts to break it (after the exam, exploratory)
- Other code recounted all 384 streams: 0 different.
- **It is not always better.** On all 4,851 uniform ranges of sizes it is better in 1,752, the same in 2,197 and worse in 902, by 1 point or more in 132 (worst +2.3). On average -0.86. It loses most where the range is centred near half a bin.
- Streams four times as long (20,000 items; the 5,000 items used four times, shuffled in blocks): still better, -1.22 and -0.82.
- The known rule SS' (Csirik and others, 2006) does much worse here (16.85 and 11.26), because it is made for sizes that can fill bins almost perfectly. That is no sign of strength for the switch. **The learning rule SS\* of the same paper was not tested.**

## What it is and is not
Choosing a rule by features is an old idea (Rice 1976; bin-packing hyper-heuristics, for example [Alissa, Sim and Hart](https://arxiv.org/pdf/2203.13392)). Both parts are known rules. We did not find this exact rule in a short search, which is no proof that it is new. **Classification: known methods combined; experimentally better on these simulated streams; not repeated by anyone outside.** The AI agent wrote the search program and the space of candidates. One search, once: this is not self-improvement. Bins of 100 and whole sizes only.
