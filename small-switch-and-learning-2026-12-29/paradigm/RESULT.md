# A brain-inspired memory against ordinary methods: result

**The brain-inspired memory lost clearly. The best cheap method was an ordinary regression kept as running sums.** 120 new streams per world, plan fixed first.

| Loss above the best of four rules, points | All | Triangle | Two humps | Tiny items | Near a third |
|---|---|---|---|---|---|
| hyperdimensional, one pass | 1.021 | 2.246 | 1.269 | 0.007 | 0.563 |
| hyperdimensional, corrected in five passes | 0.231 | 0.293 | 0.264 | 0.007 | 0.360 |
| **running sums (regression, 36 numbers per stream)** | **0.112** | 0.130 | 0.107 | 0.007 | 0.206 |
| five nearest of all 600 training streams | 0.109 | 0.125 | 0.116 | 0.006 | 0.188 |
| net that keeps ten old streams per world | 0.251 | 0.129 | 0.437 | 0.008 | 0.430 |
| one fixed rule (best fit) | 1.021 | 2.246 | 1.269 | 0.007 | 0.563 |

| Planned test (97.5% interval) | Difference | Result |
|---|---|---|
| P1 hyperdimensional - one fixed rule | 0.000 (0.000 to 0.000) | **not shown: it always chose best fit** |
| P2 hyperdimensional - running sums | +0.909 (+0.760 to +1.065) | **worse** |

Forecasts of the AI agent: P1 0.7 (wrong), P2 0.15 (it did not happen).

- **Why it failed:** the codes of two different streams are 70% alike, so the sum mostly holds what all streams have in common, and that says "best fit". Centring the codes or finer levels may help; that would be a new test.
- **Useful by-product, described only:** running sums cannot forget, because sums do not depend on the order, and they also beat the net that keeps old examples (0.112 against 0.251; difference +0.139, +0.070 to +0.212). For this small task the forgetting problem of `../lifelong` has a simpler answer than replay.
- **Checks:** averages counted again; the regression solved with a different method, 0 of 480 choices differ (`second.txt`).
- **Limits:** our own simple version of hyperdimensional computing, one task, one order of the worlds for the two order-dependent arms. Simulated on an ordinary processor: nothing about special hardware, energy or brains. All methods are known. No other kind of computing from the directive was tried.
