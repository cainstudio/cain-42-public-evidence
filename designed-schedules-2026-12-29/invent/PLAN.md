# Can the software design a better schedule? (Directive 60)
**Frozen before any problem of the new kinds was solved** (SHA256SUMS). Problem found today: a learned chooser with switching only equalled a simple fixed rule (`../choose/RESULT.md`).

- **What is designed:** a schedule for five exact knapsack methods: which runs first, for how long, which next (1 to 6 steps), with at most one condition on 11 simple numbers of the problem. A stopped method keeps its work. After the schedule all five go on in turn. Answers are always exact; only cost counts.
- **Designer ("evolved"):** a plain evolution of schedules, 3,000 trials, ten separate runs. It sees only problems already solved in the earlier exam (22 kinds, each kind counts the same).
- **Exam:** eight new kinds, 40 groups x 4 problems. Kinds were written before any was solved. Designs are finished before the exam problems are solved.

| Test (98.75%), new kinds, average of ten designs | Prediction |
|---|---|
| T1 evolved cheaper than the fixed rule "branch and bound for t, then all in turn", t tuned | 0.80 |
| T2 cheaper than a greedy schedule (published method of Streeter and Golovin, own version) | 0.70 |
| T3 cheaper than random design with the same 3,000 trials | 0.75 |
| T4 cheaper than the best two-way rule, all 65,000 combinations of condition and first steps weighed | 0.65 |

- **Rehearsal (does not count):** designed on 14 kinds, tested on the eight kinds of the earlier exam: 0.89, 0.92, 0.92, 0.74. Rival T4 was added after a first rehearsal, because only the evolved design could use a condition.
- **Checks:** second count by separate code without numpy; the best design really executed.
- **Not claimed:** schedules of solvers are known since the 1990s; an AI agent wrote the designer. This is not self-improvement: the designer does not change itself.
