# Plan, fixed before the first real run (28 December 2026, CM-RSI-074)

**Question.** What does more compute buy a small search that improves programs: does it keep paying, does the result carry over to worlds it never saw, and what holds it back?

**Status.** Local study outside the engine. It adopts nothing in any ledger and supports no adoption. No language model. `search.py`, `archive.py`, `pack.c` are unchanged from the twelve-line study.

**Set-up.** 60 new tasks in each of two home worlds (weibull, uniform). Score: waste of the found formula on 20 hidden instances. One search of 16,000 measured candidates is marked at 250, 500, 1,000, 2,000, 4,000, 8,000 and 16,000; its first part is exactly the shorter search (tested). Every winner is also tried in **four foreign worlds** (other sizes or other bins), never used in any search.
- **Equal compute, separate searches:** 8,000 candidates as 1, 2, 4 or 8 searches; the winner is taken on training data only.
- **Equal compute, careful exam:** 16,000 instance measurements as 16,000 candidates x 1 instance, 4,000 x 4, 1,000 x 16 or 250 x 64. Processor time differs a little and is reported.
- **Improved improvers:** the five that were adopted in the twelve-line study, 40 tasks, up to 8,000 candidates. Exploratory only: five improvers.

**Unit: the task, 60 numbers** (both home worlds averaged). Wilcoxon signed-rank test, two-sided, Holm correction over six questions, 5%. Reported with mean, bootstrap 95% interval and median. If mean and median point in different directions, the verdict is MIXED.
- P1 Does 16 times the compute help at home?
- P2 Does a doubling bring less later (1,000 to 4,000 against 4,000 to 16,000)?
- P3 Is the 16,000 winner better than plain best fit in the foreign worlds? *Only this one shows transfer.*
- P4 Does 16 times the compute help in the foreign worlds?
- P5 Are eight searches of 1,000 better than one of 8,000?
- P6 Is an exam with 16 instances and 1,000 candidates better than 4 instances and 4,000 candidates?

**Secondary, no correction:** the curve per doubling, winners that are replaced by a worse one, winners better at home but worse abroad, training score against hidden score, kinds of program kept, each world alone, each foreign world alone. Collapses: winners at least 20 points worse than best fit in any foreign world.

**At most this could show:** how one small search on one kind of problem scales. Not recursion, not the CAIN-42 engine, not intelligence in general. The foreign worlds are still bin packing.

**Seen before:** the two earlier studies and a trial with 6 tasks and 64 instead of 1,000 candidates at seeds from 70,000,000. **The trial already hinted that winners can collapse in foreign worlds** (P3 and P4 clearly negative there), so for these two the direction was no surprise. A plain second packer (`sanity.py`) repeated 30 trial scores, 0 different. Real seeds start at 40,000,000 (hidden: 50,000,000) and are untouched. The number of tasks was chosen for the computing time.

No changes after the start. Any later look is called exploratory.
