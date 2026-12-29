# Stop an exam when more information no longer pays: result
29 December 2026. Plan, programs, settings and forecasts fixed at 43340a4 before the test records were opened. Internal replay of finished records; no search was run again.

**Flexible stopping beat a fixed exam length. Value of information was no better than two simple tuned limits, and it broke when the noise changed.**

| Net value a decision, main price | Fusion test 1 (2,800 decisions, 40 seeds) | Tasks used | Pilot 2 (1,560 decisions, 12 seeds) |
|---|---|---|---|
| never change | 0 | 0 | **0** |
| CAIN's exam, 16 tasks, 2 standard errors | -0.0007 | 16.0 | -0.0050 |
| fixed exam, tuned | +0.0066 | 24.0 | -0.0076 |
| two limits, tuned | **+0.0096** | 16.0 | -0.0019 |
| value of information | **+0.0094** | **12.1** | -0.0026 |
| knowing the truth for nothing | +0.0266 | | +0.0071 |

| Planned test (fusion test 1, 97.5% interval) | Difference | Verdict |
|---|---|---|
| T1 value of information - tuned fixed exam | +0.0028 (+0.0023 to +0.0032) | **better** |
| T2 value of information - tuned two limits | -0.0002 (-0.0007 to +0.0002) | **equal for practical purposes** |

## Where it fails
- **Noise doubled on purpose:** worse than the two limits (-0.0038) and no longer better than the fixed exam (-0.0006, -0.0016 to +0.0004). It believed the noise of pilot 1 and stopped too early.
- **Pilot 2, where only 9% of candidates were better (18% in the tuning data):** no exam paid at the main price; refusing everything was best. Every rule kept examining because it expected more good candidates.
- **Too sure in pilot 2:** stated 0.86, observed 0.46. In fusion test 1 it was well calibrated (0.87 / 0.79; error 0.140 against 0.192 for the base rate).
- **Highest price:** it never examined at all, while two limits still earned +0.0040 in fusion test 1.

**Forecasts:** T1 better (0.85) right; T2 equal (0.6) right; beats the limits with doubled noise (0.6) **wrong**; certainty better than the base rate (0.85) right, in pilot 2 only just (0.075 / 0.079); same sign in pilot 2 (0.85) right.

**Reading:** the gain comes from stopping early on bad candidates, not from the value-of-information formula. The next question is whether a rule that learns the share of good candidates and the noise as it goes keeps its gain when they change.

**Checks:** four tests, one of them a plain second version of all rules; `second.py` reads the records again with other random draws: T1 +0.0032 (39 of 40 seeds), T2 -0.0002 (18 of 40).

**Limits:** simulation on recorded differences; 24 tasks stand for the truth. The candidates are all proposals of a search, whereas CAIN's exam is used on the winner of a whole run, so **this does not show that CAIN's exam should be replaced**. The price is the agent's choice. Methods are textbook (sequential tests, value of information) and were chosen by the AI agent, not by CAIN. Nothing was adopted.
AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. Independent external replications: 0.

Repeat: `voi.py tune`, `voi.py test`, `test_voi.py` (numpy, scipy); `python3 -I second.py`.
