# Outside test 1: result
**CAIN's search for policies lost clearly, to racing and even to random search.** 48 new chains, 144 runs, equal compute allowed (at least 98.7% used), plan frozen first.

| Arm | Gain over the original policy (95%) |
|---|---|
| **racing** (own short version of a known idea) | **+0.440** (+0.411 to +0.470) |
| random search | +0.400 (+0.367 to +0.434) |
| CAIN | +0.186 (+0.154 to +0.217) |

| Test | Difference | Chains better / worse | Verdict |
|---|---|---|---|
| **Main: CAIN - racing** | **-0.254** (-0.293 to -0.216) | 1 / 47 | **RACING BETTER** |
| CAIN - random | -0.215 (-0.258 to -0.171) | 2 / 46 | RANDOM BETTER |
| racing - random | +0.040 (-0.001 to +0.081) | 33 / 15 | not shown |

- **Prediction before the run:** racing better 0.45; CAIN better than random 0.55. The second was wrong: the agent thought too well of CAIN's search.
- **Likely reason, not tested here:** CAIN changes its best policy in small steps from a weak original. Drawing from the whole space reaches better regions at once. `sound1` tests what evolution adds from a good start.
- **What it does to earlier results:** gains over the original policy, and the comparisons of exams and generations (pilot 2, exam test 1), were made inside a search that random sampling beats. They stay valid as comparisons, but say nothing about the best way to find policies.
- **Consequence by the plan:** CAIN should take racing over. That would be the agent adopting a known method, not self-improvement of CAIN. The result does not show that racing is better than plain random search.

**Checks:** 6 of 6 repeated runs identical; frozen files unchanged; second count with other code agrees.
**Limits:** four known kinds of tasks, numeric policies, one search engine. The racing is not the irace program. This is about the search for policies (level 2), not about CAIN's formula search.
