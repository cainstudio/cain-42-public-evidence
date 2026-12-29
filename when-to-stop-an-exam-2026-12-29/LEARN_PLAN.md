# Does an exam rule get better if it learns the noise and the usual gain while it runs? Frozen before any new run.
Asked by the user after RESULT.md, where value of information broke when the noise changed.

**Rule:** value of information as before, but its beliefs about noise, mean gain and spread of gains start at pilot 1 values (counted as 64 exams) and are updated after every exam from that exam alone, never from the truth. Every tenth decision takes at least 8 tasks, so that it cannot stop learning.

**Tuning:** all rules on the same material: pilot 1, pilot 2 and 12 seeds of fusion test 1, each as recorded, noise x2, noise x0.5, gains -0.1, gains +0.1. The range for the learning rule was widened once, because its best value lay at the edge. The best speed is slow: 64 old exams against streams of 40. Chosen: fixed 24 tasks, t > 1; limits 0 and 3 from 12 to 48 tasks; learning 64 and 10. In tuning: learning +0.0064, limits +0.0055, fixed +0.0019.

**Test data:** 24 new runs of the unchanged search engine, seeds 9101 to 9124, three algorithms, four families, 45 candidates, 64 tasks each (the mean of the 64 is the truth). One stream of 40 decisions a seed, 16 random repeats. Six worlds: as recorded; noise x1.5, x3, x0.4; gains -0.15, +0.15. These sizes were not used in tuning. The changed worlds are artificial.

| Planned test: mean net value over the six worlds, 24 seeds, price 0.0003, bootstrap, error 0.05 shared by three | Forecast of the AI agent |
|---|---|
| L1 learning - the same rule without learning | better: 0.5 |
| L2 learning - two tuned limits | better: 0.4 |
| L3 learning - never change | better: 0.7 |

Interval wholly above 0: better; wholly below: worse; otherwise not shown.
**Side comparisons, no verdict:** the unchanged world alone, the fixed exam, and a version that learns fast (8 old exams, every third decision). Forecast: the fast version is worse than the slow one, 0.65.
**Limits known now:** textbook methods (empirical Bayes, sequential tests), chosen by the AI agent. A world stays the same within a stream; sudden changes are not tested. Level 2 candidates only, not CAIN's exam of run winners. Nothing is adopted.
**Rule:** one run of `learn.py test`.
