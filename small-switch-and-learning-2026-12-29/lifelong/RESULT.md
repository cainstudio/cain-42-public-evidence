# Learning four worlds one after another: result

**All three planned tests were won.** Taught four packing worlds in sequence, the plain learner forgot; keeping ten old streams per world prevented most of that, and the learner was clearly better than one fixed rule.

| Planned test (98.3% interval, points of wasted bins) | Difference | Result |
|---|---|---|
| F1 plain learner: loss on earlier worlds at the end - right after learning them | +0.585 (+0.485 to +0.687) | it forgets |
| F2 keep 10 - plain, all four worlds at the end | -0.312 (-0.384 to -0.243) | keeping examples helps |
| F3 keep 10 - one fixed rule | -0.679 (-0.847 to -0.502) | useful |

| At the end, points above the best of four rules | All | Triangle | Two humps | Tiny items | Near a third |
|---|---|---|---|---|---|
| plain | 0.706 | 0.532 | 0.767 | 0.015 | 1.509 |
| **keep 10** | **0.393** | 0.177 | 0.711 | 0.009 | 0.677 |
| hold on to important weights | 0.522 | 0.449 | 0.693 | 0.020 | 0.924 |
| own net for each world | 0.343 | 0.156 | 0.696 | 0.009 | 0.510 |
| all at once (no sequence) | 0.312 | 0.157 | 0.566 | 0.010 | 0.515 |
| taught only the first world | 1.045 | 0.689 | 0.967 | 0.606 | 1.920 |
| one fixed rule (best fit) | 1.073 | 2.327 | 1.265 | 0.011 | 0.688 |

**Described only:**
- With ten kept streams a little is still forgotten (+0.078, +0.033 to +0.122), and learning everything at once stays better by 0.082.
- One net per world did at least as well as keeping examples (-0.051, -0.102 to 0.000), but it has to store four nets.
- On a world not yet taught, the learner was better than the best fixed rule of the first three worlds (-1.045, -1.336 to -0.762).

Forecasts of the AI agent: F1 0.85, F2 0.8, F3 0.75; all three yes.

**Checks:** 24 orders, 144 courses, 120 fresh streams per world; the averages were recounted and a tenth of the packing results made again with other code (`second.txt`).

**Limits:** simulation, one small net, one task, four worlds. The three tests treat streams as the source of chance and average over orders, so they say nothing about other kinds of worlds. Forgetting and replay are textbook knowledge; nothing here is new to science. The AI agent wrote learner, plan and analysis. The learning method itself did not change, so this is **not** self-improvement. It is not connected to CAIN's memory or to MCPGate.

**Added the same day:** on 120 other new streams per world, an ordinary regression kept as running sums, which cannot forget by design, did better than the net that keeps ten examples: 0.112 against 0.251 (described comparison, `../paradigm/RESULT.md`). Replay helps this net, but the net is not the best method here.
