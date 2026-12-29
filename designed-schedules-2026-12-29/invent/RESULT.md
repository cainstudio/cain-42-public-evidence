# The software designed a better schedule: result
**All four planned tests won. On eight kinds of problems it had never seen, schedules designed by evolution were 7 to 14% cheaper than every rival, with exact answers every time.** The gain is small, on one type of problem, and the idea of such schedules is not new.

| Planned test (98.75%), 310 groups, 1,184 problems | Cost ratio | Verdict | Predicted |
|---|---|---|---|
| T1 / tuned fixed rule | **0.92** (0.88 to 0.96) | BETTER | 0.80 |
| T2 / greedy schedule (published method, own version) | **0.86** (0.83 to 0.89) | BETTER | 0.70 |
| T3 / random design with equal trials | **0.93** (0.90 to 0.96) | BETTER | 0.75 |
| T4 / best two-way rule out of all tried | **0.91** (0.87 to 0.94) | BETTER | 0.65 |

Typical cost in microseconds: evolved 171 (ten runs: 162 to 181), random design 185, fixed rule 186, two-way rule 189, greedy 200, learned chooser 224, all in turn 559, perfect choice 112.

- **What it found (best design on the training problems):** if the capacity is small (up to about 4,480), try branch and bound for only 44 microseconds, then the table over weights. Otherwise branch and bound for 1.2 ms, then the two-halves method, then more branch and bound.
- **Where it helps:** mostly "root" (647 against 876) and "two sizes" (96 against 121). On "value steps of weight" and "rare treasures" the fixed rule was slightly better.
- **The workflow:** a failure (the learned chooser only equalled a fixed rule), a design space, a rehearsal, a stronger rival, a frozen plan, an exam, real execution.

**Checks:** separate code without numpy gives the same four results (`second.txt`). The best design was really executed on 593 exam problems: no wrong answer, cost within the expected range (`really-run.txt`).
**Left out:** 96 of the 1,280 problems, ten whole groups among them, because no method solved them within 50 ms.
**Limits:** knapsack only, five methods. Cost is counted steps under the assumption that a stopped method can continue later; the real execution started it again and counted the same way. The one-time effort of designing (3,000 trials) and the time to look at a problem are not counted. The eight new kinds were written by the same AI agent that wrote the designer. One deviation: `DEVIATIONS.md`.
**Not shown:** a new idea in science (schedules of solvers are long known; no full literature search was done), self-improvement (the designer does not change itself), success elsewhere.
