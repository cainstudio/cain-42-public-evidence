# Forecasting real measurements: result

**None of the three planned tests (1 hour ahead) was won.** The settings came from 21 to 23 December, the 8,640 forecasts are for 24 to 28 December. Below 0 is better.

| 1 hour ahead, planned | Difference | Result |
|---|---|---|
| W1 fused - last value | +0.020 (-0.067 to +0.105) | not shown |
| W2 fused - best part (again the last value) | +0.020 (-0.066 to +0.108) | not shown |
| W3 self-correcting - fixed ranges | -0.199 (-1.001 to +0.637) | not shown |

**Described only, not planned as tests:**
- 10 minutes ahead the fused forecast had about 8% less error than the last value (1.316 against 1.436).
- 6 hours ahead it had about 14% less error than the last value (1.297 against 1.509), but the linear part alone was as good (1.270). Fusion did not beat its strongest part there.
- Ranges meant to hold 80% of the time held 66 to 67% with a fixed width, because the machine changed after the choosing days. The self-correcting ranges held 80.1%, 80.0% and 74.3%. They were wider at times, so the planned score did not show an advantage.

**What this is:** the first forecasts here that were scored against real measurements instead of a simulation. One server, five days, 20 blocks of 6 hours. The methods are textbook methods; the AI agent wrote the plan and the program. No planning, control, counterfactuals or governed actions were tested. The hourly live forecasts are in `live.jsonl`; `python3 -I world.py score` counts only those written before their outcome.

**Checked twice:** other code recounted the scores, and all 2,160 processor outcomes equal the server's own text report (`second.txt`).
