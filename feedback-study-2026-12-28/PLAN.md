# Plan, fixed before the first real run (28 December 2026, CM-RSI-075)

**Question.** Does what one research cycle found out make the next cycles better, or does a memory only look useful?

**Status.** Local study outside the engine, with the same small search as before. It adopts nothing in any ledger and supports no adoption. No language model.

**Set-up.** 60 separate lines. Each line is eight cycles in a row on new weibull tasks, then one cycle in each of two foreign worlds. Four arms on the same tasks, 1,000 measured candidates per cycle in all of them:
- **No feedback:** every cycle starts from best fit.
- **Programs:** the winner of a cycle is checked on instances no search has seen. Only if it beats best fit there does it enter the memory as a finding. The next cycle begins by measuring the five best findings. Checking costs 10 candidates, taken from the budget.
- **Programs, results ignored:** the same amount of memory and the same price, but filled with a random kept program instead of the winner, and five are drawn at random. *This is the control that matters: it separates evidence from mere starting material.*
- **Strategy:** the memory only counts which kinds of change made programs better, and gives those kinds more tries (between a quarter and four times).

**Unit: the line, 60 numbers.** Score: waste on hidden instances. Wilcoxon signed-rank test, two-sided, Holm correction over five questions, 5%, with mean, bootstrap 95% interval and median; MIXED if mean and median disagree in direction.
- F1 Programs against no feedback, cycles 2 to 8?
- F2 Programs against results ignored, cycles 2 to 8? **Only F1 and F2 together show that evidence helps.**
- F3 Does the advantage over no feedback grow from cycles 2-4 to cycles 6-8? *Only this one points to compounding.*
- F4 Strategy against no feedback, cycles 2 to 8?
- F5 Programs against no feedback in the foreign worlds?

**Secondary, no correction:** each cycle, each foreign world, how many winners descend from memory, how many winners fail the check, what the strategy arm learned.

**At most this could show:** that a simple memory helps one small search on one kind of problem. Not an agent that invents hypotheses, not the CAIN-42 engine, not second-order improvement: what is passed on is knowledge, and the way of learning stays fixed.

**Seen before:** the earlier studies and a trial with 5 lines and 100 candidates at seeds from 71,000,000 (F1 to F5 all undecided there). The scaling study (CM-RSI-074) was still running when this was written; its results had not been looked at. Real seeds: 90,000,000 (search), 100,000,000 (hidden), 790,000,000 (checks), all untouched. The number of lines was chosen for the computing time.

No changes after the start. Any later look is called exploratory.
