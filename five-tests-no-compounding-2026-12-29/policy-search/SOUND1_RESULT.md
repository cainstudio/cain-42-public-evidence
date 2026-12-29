# Sound start test 1: result
**From a good start, evolution beats random search and blind change, but it was not shown to beat doing nothing. By the plan: "evolution adds something" NOT SHOWN.** 48 new chains, 192 runs, equal compute for the three searching arms, plan frozen first.

| Arm | Gain over the old start (95%) |
|---|---|
| **evolve** | +0.384 (+0.362 to +0.406) |
| stay (new start, nothing done) | +0.358 (+0.339 to +0.378) |
| random | +0.320 (+0.295 to +0.345) |
| blind | +0.242 (+0.210 to +0.274) |

| Test | Difference | Chains better / worse | Verdict |
|---|---|---|---|
| **Main: evolve - stay**, 97.5% | +0.025 (-0.005 to +0.055) | 28 / 18 | NOT SHOWN |
| **Main: evolve - random**, 97.5% | **+0.064** (+0.027 to +0.101) | 34 / 13 | **EVOLVE BETTER** |
| evolve - blind, 95%, secondary | +0.142 (+0.110 to +0.174) | 45 / 3 | |
| random - stay, 95%, secondary | -0.039 (-0.063 to -0.014) | 7 / 27 | |

- **New:** in fusion test 1, from the old weak start, blind change did as well as evolution. From a good start selection clearly helps.
- **Why random ends below the start:** it picks the best score of 60 on 96 tasks; part of such a score is luck and is lost on new tasks.
- **Not shown is not "no effect":** a true gain of 0.025 would be found only rarely with 48 chains. It is also small beside the +0.358 that one good start brought.
- **Predictions before the run:** better than stay 0.40 (not shown), than random 0.20 (happened), both 0.12 (did not happen).

**Checks:** 8 of 8 repeated runs identical, frozen files unchanged, second count with other code agrees.
**Limits:** four known kinds of tasks; only six population settings could change, so these numbers must not be set against outside test 1, where the whole space was open. Racing was not in this test. The AI agent chose the start and wrote the test. No recursive self-improvement.
