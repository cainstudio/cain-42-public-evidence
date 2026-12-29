# Can the improver find a better way of producing candidates? (L2, L3, B5, B6, B7)
18 December 2026. Small internal experiments on programs for lists and whole numbers: 8 seeds each, 7 held-out tasks. **Narrow results. Not autonomous invention, not established second-order improvement.**

A program solves tasks by building small programs from a set of rules. One useful rule, `library_reuse`, was **taken out of the starting set**. Can the improver find it again?

| Experiment | Result | Status |
|---|---|---|
| **B5** may change the rules, one random rule at a time | finds the rule in 3 of 8 seeds, tuning of settings in 0 of 8. Solves 0.446 of held-out tasks, **less than tuning (0.482)** | PARTIAL |
| **B6** tries every missing rule first | **8 of 8 seeds.** Solves 0.571; tuning 0.429; start 0.143 | PASS, narrow |
| **B6** cheap pre-test before the full test | same 0.571 and 8 of 8, with **50,523 instead of 107,976** improver operations | PASS, narrow |
| **B7** seven other settings of the pre-test | none better than the default made by people; one costs more | **NULL, not improved** |
| **L2** improver that tests on harder tasks | solves 0.554 against 0.482, with twice the operations | PARTIAL |
| **L3** improver of the improver chooses the harder tests by itself | **2 of 8 seeds, 0 of 8 without it; 3.9 times the operations** | PARTIAL, not reliable |

## Read this before quoting
- **8 of 8 against 3 of 8** compares B6 with the earlier run B5. A random choice of rules inside B6 also found the rule in 3 of 8.
- **B6 finds a rule that people wrote, with a pre-test that people wrote.** With the full starting set there is nothing to gain on these tasks. That is why B7 found nothing.
- **Computing was not equal.** In B6 the "extra search" arm was allowed twice the budget but used 20,775 operations; the winner used 67,134. So it does not show that the gain survives equal computing.
- **L3:** an earlier report says "25 to 38%". The stored rows show 2 of 8, 25%. Against 0 of 8 this could be luck (one-sided p = 0.23). Solved tasks: 0.518 against 0.464.
- **Seeds are few,** the seven held-out tasks are the same in kind, and no other kind of problem was tested. The same project found no growth over generations here.
- An older report gives slightly different totals of operations for B6 (about 128,000 and 71,000). This page uses the rows.

## Check it
`python3 -I recheck.py` calculates every number from the four files with raw rows. It checks the arithmetic; the engine is private, so the experiments cannot be repeated from here. Source: private repository, commit 3d2929c.
