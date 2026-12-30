# Directives 109 (section 5) and 112, row W32: joint exam plan, FROZEN, 30 December 2026, after two attacks by session f6865c (not run, nothing of the new sets opened)
**Question:** on kinds of real series never used before, are warnings chosen by chances cheaper than simple habits?
**Rule under test (known: cost and loss):** warn if the chance is above 1/(1+c); a needless warning costs 1, a right one 0, a missed event c. The chance comes from the **bell curve of the series' own past misses** (ROOM.md), not from simulated futures: these were equally good and dearer in the first look, so they are only shown beside.
**Data:** the new sets of row W29 by the rule HOME_/d109/SETS.md (the version frozen by session 8e5768; its full hash goes into the freeze list): 15 sources, 24 records, at most 200 series per record, 3 starting points one horizon apart, horizon and season as given there. Records of one source are averaged first; **the unit is the source.** Opened once, both plans frozen before. Nothing is tuned on them (`exam.py`, `futures.py`, `claim.py`).
**Four events** as in ROOM.md: above the highest of the same stretch last season, above the highest and below the lowest of the last season, mean above that of the same stretch last season. If a season is shorter than the horizon (day, quarter, year), "last season" means the whole seasons that cover the horizon. Per record, an event that happens in less than 5% or more than 95% of the cases is left out and named. Series with a gap inside, flat or too short ones are left out and counted by reason. The four events of one series overlap; harmless, because the unit is the source. Records of one source may hold the same series at two frequencies; they are averaged first. A starting point needs 30 finished past windows in its record; otherwise it is left out and counted.

| Claim | Missed event costs | Must be cheaper than BOTH | Forecast |
|---|---|---|---|
| D1 | c = 1 | the better of always and never, **chosen for each kind of event and each record** (known only afterwards), and the same rule with "how often before" | .50 |
| D2 | c = 3 | the same two | .40 |
| D3 | c = 10 | the same two | .15 |

**Fixed order:** D1 first; D2 gets a verdict only if D1 is SUPPORTED, D3 only if D2 is. So every claim may use a 95% t interval over sources, and the chance of any false win stays at 5% at most. SUPPORTED: both intervals below 0. CONTRADICTED: one of them above 0. Otherwise NOT SHOWN. Results are given as differences in units of one needless warning; the percentage saved depends on an arbitrary constant and is not used. If one of the two differences is smaller than 0.02, the note "too small to matter" is added; the verdict stays SUPPORTED and the next claim is opened. **With fewer than 10 sources there is no verdict.**
**First look with the exam's own calculation (first_look.py, seven seen sets, 3 starts, 95%):**
| c | against always/never per event | against counting |
|---|---|---|
| 1 | -.078 (-.157 to +.002), 7 of 7 | -.035 (-.062 to -.009), 6 of 7 |
| 3 | -.074 (-.147 to -.002), 6 of 7 | -.069 (-.118 to -.021), 6 of 7 |
| 10 | -.051 (-.117 to +.015), 4 of 7 | -.140 (-.296 to +.017), 6 of 7 |

Drafts 1 to 3 made one choice for all four events and showed twice the gain (-.170, -.158); found by session f6865c.
**A forecast is the chance that the claim ends as SUPPORTED, the claims before it included.**
**Power by simulation, 12 sources:** D1 .79, D2 .84, D3 .46, each taken alone; if the true gain is only 60% of the first look .26, .31, .10. The forecasts are lower than the power, because D2 and D3 also need the claims before them, our record on real data is 0 of 9, and the first look chose the way.

**Beside, no verdict:** futures; mean of futures and bell curve; counted share of own misses; direct rule; Brier and logarithmic score, miscalibration; second middle forecast; hits and false alarms; events almost always or never happening, counted apart.
**Reported from the first look, no exam:** futures are not needed for these questions (ROOM.md); looking again and the value of waiting bring nothing (ACT.md).
**Not in this plan:** the made-up world with the two traps (every proposal should be refused; good only by luck). It needs its own plan and is not started.
**Limits for the page:** the AI agent knows published results on some of these sets (M3, M4) from its training; the two COVID sets share one event; costs are made up; old values held back, no true forecasts; series of one set share months; nobody acted on a warning; a known rule. **No generations, no second order, no self-improvement, no permission to act: a warning is a proposal.**
**Changed from draft 2 before anything was opened:** at least 10 instead of 15 sources, because the rule gives 14 at most; fixed order of claims; 3 starts. **Before the freeze:** done. The user said yes to one run ("yes do it"). Order: 105 B, this exam, then row W31.
