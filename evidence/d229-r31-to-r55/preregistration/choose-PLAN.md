# D229-R54: may CAIN choose its own next question? Fixed before any run of this script.
The directive asks whether CAIN can find worthwhile questions itself. Without a language model it cannot read literature, so the testable part is narrower: **given 12 problem families and a fixed number of searches, does choosing where to spend them beat a fixed order?**
- Strategies, all with the SAME total number of searches (60): fixed order (equal share), random, "lowest first" (always where the best found score is lowest), "measured room" (where the last searches still improved the best, plus a small bonus for little-tried families).
- Primary: mean over the 12 families of the best score reached, CAIN's two strategies minus fixed order, 6 independent repeats, 95% interval. BETTER, WORSE or NOT SHOWN. Also reported: the worst family, because an equal share protects the weakest.
- Engine: G0 only, so this measures the CHOICE, not the engine.
Blocked and stated as such: reading literature, judging novelty, inventing the problem families themselves. The families were written by Claude; CAIN only picks among them.
## Defect found in my own test program, before any real run (31 December 2026)
In the first version the two CAIN strategies searched every family once even when the budget was smaller, so they spent more searches than the fixed order and "won" by +0.92. The budgets were not matched. Repaired: every arm now spends exactly the same number of searches, and the program stops if it does not (assert w.n == N). The first, wrong numbers are not used.
A small trial after the repair (shortened searches, 2 repeats, not the real run) gave both CAIN strategies WORSE than the fixed order, about -0.04 and -0.06. That is a warning, not the result.
