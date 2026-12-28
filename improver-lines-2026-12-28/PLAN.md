# Plan, fixed before the first real run (28 December 2026, CM-RSI-070)

**Why.** The archive study of the same day improved ten settings of a small search. The improved settings beat the first ones, but settings changed at random did as well, and there was only one line of improvers. That says little about whether the improving works. Here there are twelve separate lines.

**Status.** Local study outside the engine. It adopts nothing in any ledger and supports no adoption. No language model.

**The same as before:** task (online bin packing, small formulas), two worlds, search program, ten settings, the way settings are changed, 1,000 measured candidates per search.

**Improving the improver, in each line.** Three generations. Each: 15 changed improvers and the present one, 6 searches each; the best 5 get 12 more; the best 2 get 24 more; the winner meets its parent on 40 unused tasks and replaces it only if t > 1.67. Weibull world only. The next generation starts from the adopted one.

**Final test.** 30 unused tasks per line and world, all arms on the same tasks: the first improver; the first with double compute; the incumbents after generations 1, 2 and 3; **random changes** (as many changes as the line adopted, none chosen by results; a new draw for every task). If a line adopts nothing, its difference is zero and it stays in.

**The unit is the line: 12 numbers, not 360.** Two-sided t-test over lines, 95% intervals, Holm correction over four questions, 5%:
- Q1 generation 3 better than the first improver (weibull)?
- Q2 generation 3 better than random changes (weibull)? *Only this one shows that choosing by results does something.*
- Q3 generation 3 better than generation 1 (weibull)? *Only this one shows that improvement continues.*
- Q4 Q1 in the uniform world, which the improver search never sees.

**Second-order improvement counts as shown here only if Q1 and Q2 are both BETTER; continued improvement only if Q3 is BETTER as well.** Everything else is secondary, without correction. The price of the improver search is reported.

**At most this could show:** a better choice of ten settings for a small search on one kind of problem. Not an agent rewriting itself, not open-ended improvement, no comparison with another system.

**Seen before:** the archive study (seeds below 1,000,000) and trial runs with 60 candidates at seeds from 30,000,000, plus one search of 1,000 there for the time. Real seeds start at 2,000,000 (search), 5,000,000 (confirmation), 8,000,000 (final test) and are untouched. The number of lines was chosen for the computing time, not from a power calculation.

No changes after the start. Any later look is called exploratory.
