# Can a program find the equations of an unfamiliar system and notice when it is wrong? (Directive 50), written before the exam

**Gap:** the forecasts so far (`../world`) used fixed forms on one kind of data. Nothing yet writes a model of an unfamiliar system, predicts it from new starting points and says when not to trust it.

**Program:** sees four short noisy records (1%) of a system with 1 to 3 variables. It writes equations: change over a short window = sum of terms up to second degree; small terms are dropped; how many is chosen by leaving out one record at a time. This is a published method (sparse identification, SINDy by Brunton, Proctor and Kutz; with windows and repeated fits: weak form, Ensemble-SINDy). The code is our own, plain Python.
**Doubt:** 11 further fits on redrawn records; how far their forecasts are from the main one.
**Systems:** 14 textbook kinds, 10 random settings each. For 8 kinds the right equations can be written with these terms; for 6 they cannot (sine, cube, saturation). The program is not told which.
**Test:** 50 steps ahead from 3 usual and 3 unusual starting points (1.3 to 2 times as far from the middle as any seen start). Error 1 = as large as the usual variation; limit 3.
**Compared with:** all terms kept; straight-line equations; the three most similar past states, step by step; "stays as it is".

**Planned tests** (98.3% intervals, bootstrap over kinds): Y1 usual start, found equations - similar past, below 0. Y2 unusual start, the same, below 0. Y3 doubt separates bad predictions (error above 0.5) from the others better than chance (area above 0.5).
**Forecasts of the AI agent** (the pilot with 28 other systems was seen; it is not counted): Y1 0.6, Y2 0.65, Y3 0.97.
**Simulated systems only.** A second part on real records has its own plan.
