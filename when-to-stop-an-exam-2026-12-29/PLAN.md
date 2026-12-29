# When does an exam know enough to decide? Directive 45, E01, E02, E03, E15. Frozen before the test records were opened.
**Question:** CAIN decides whether to replace a search policy by a candidate after an exam of fixed length. Is it better to go on only while more information is expected to repay its price?

**Data:** finished records of the level 2 engine (private; the score differences are in records/). Tuning: pilot 1, 1,440 candidates. Test: fusion test 1 (40 seeds, 10 candidates a run) and pilot 2 (12 seeds). Both had been read before for OTHER questions; nobody has looked at them for this one. Truth: the mean of a candidate's 24 recorded differences to its parent; exams draw from these 24. So this is a replay with real noise, not a new search.

**Net value** = true gain if accepted, else 0, minus price x tasks. One main price, 0.0003 a task; 0.0001 and 0.0006 are secondary. The prices were changed once on pilot 1 (the first set was so high that no exam paid).

**Rules:** never change; CAIN's exam (16 tasks, 2 standard errors); fixed exam and two stopping limits, both tuned on pilot 1 for each price; value of information (normal model, prior from pilot 1, not tuned; looks ahead 4 to 92 tasks).

| Planned test, fusion test 1, main price, seeds as the unit, 97.5% bootstrap interval | Verdict |
|---|---|
| T1 value of information - tuned fixed exam | wholly above 0: better; below 0: worse; else not shown |
| T2 value of information - tuned two limits | wholly inside -0.001 to +0.001: equal for practical purposes; wholly above or below 0: different; else open |

**Forecasts of the AI agent:** T1 better 0.85. T2 equal 0.6, better than the limits 0.2, worse 0.3 (can overlap with equal). With doubled noise VOI beats the tuned limits: 0.6. The model states its certainty better than the base rate: 0.85. Pilot 2 has the same sign as fusion test 1 for T1: 0.85.

**Secondary, no verdict:** the other prices, pilot 2, noise doubled on purpose, stated against observed certainty after 16 tasks.

**Limits known now:** sequential stopping and value of information are textbook methods (Wald; Raiffa and Schlaifer; knowledge gradient); nothing is new. Looking ahead to one more batch size is not the best possible rule. Candidates come from the search itself, 24 tasks each; the price is chosen by the agent. Methods and questions are the AI agent's, not CAIN's. Nothing is adopted by this test; a change of CAIN's exam needs the owner's yes.
**Rule:** one run of `voi.py test`. A bug found afterwards is reported with both results.
