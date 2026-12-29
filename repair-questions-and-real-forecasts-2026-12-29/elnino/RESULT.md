# The same program on real records of El Nino: result

**Not won.** Equations found by the program from 25 years of real records were no better at 6 months than a very simple rule, and its doubt did not warn of bad forecasts.

| Mean error in degrees, starts from January 2005 | 3 months | 6 months | 9 months |
|---|---|---|---|
| **found equations** | **0.395** | 0.662 | 0.809 |
| straight-line equations | 0.404 | 0.674 | 0.796 |
| 10 most similar past months | 0.431 | 0.673 | 0.759 |
| "fades away" | 0.469 | 0.666 | **0.699** |
| "stays as it is" | 0.505 | 0.805 | 0.935 |
| average | 0.687 | 0.692 | 0.699 |

| Planned test (98.3% interval) | Value | Result |
|---|---|---|
| R1 6 months, found - fades away | -0.003 (-0.161 to +0.144) | **not shown** |
| R2 6 months, found - similar past | -0.011 (-0.086 to +0.073) | **not shown** |
| R3 doubt warns of an error above 0.75 degrees | 0.431 (0.350 to 0.539); chance is 0.5 | **not shown** |

Forecasts of the AI agent: R1 0.2, R2 0.3, R3 0.4; all three did not happen.

- **3 months ahead it looks better** than "fades away" (-0.074, -0.161 to +0.013), but that was no planned test and is not certain. At 9 months it is worse than the simple rules on average.
- **What it wrote:** dT/dt has +0.082 W; dW/dt has -0.204 T. Warm water builds up, the sea warms, the warmth drains the water. That is the shape of a published model (recharge oscillator, Jin 1997), found again from data. It is no discovery and, as a good fit alone, no proof of cause.
- **Why doubt fails here:** the spread between refits measures only uncertain numbers in the equations. The large errors here probably come from what the equations leave out, such as wind bursts. That was not tested.

**Checks:** `second.py` makes the forecasts again from the printed, rounded equations with its own integration and reads the truth again from the source file.

**Limits:** one real system; 21 test years with few El Ninos; both anomalies use averages over years that include test years. Forecast centres use far more data and are not compared. Data: NOAA Climate Prediction Center and NOAA PMEL, files as fetched on 29 December 2026.
