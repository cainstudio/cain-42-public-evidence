# Five generations in a row (Directive 78): closed without a test, verdict E
29 December 2026. **The planned five-generation test was never frozen and never run. The owner closed Directive 78 with verdict E: not enough evidence.** These are the trial runs that showed why. Trials choose a design; they do not confirm anything.

**The question was:** can a system improve itself five times in a row, and does the part that makes the improvements get better too?

**What the trials showed: with this design, "yes" could not be reached.** One plain search with far less computing solved the tasks as well as, or better than, all five generations.

## The three levels
| Level | What it does |
|---|---|
| Solver | sorts 24 items into 4 groups; the score says how well, higher is better |
| Improver | searches for better solvers |
| Improver of the improver | searches for better improvers; it stays **fixed**, or it is **replaced by its own product** ("self-replacing") |

## Results of six trial chains
| Question | Trial result |
|---|---|
| Did the solver get better? | Yes, from 0.35 to between 0.51 and 0.61. |
| Five steps up in a row? | **No.** One to three steps up per chain, never five. |
| Better than a known method? | **No.** A textbook solver scores 0.609. |
| Better than one plain search? | **No.** A plain search reached on average 0.590 after 300 scores and 0.602 after 1,000. One generation used 44,860. |
| Did the improver get better? | Yes, from a weak start (0.429 to 0.486, self-replacing). But that is only the level of guessing. |
| Can an improver beat guessing? | In 3 of the 6 lines with a **fixed** top level: +0.049, +0.035 and +0.049 on 120 fresh pairs each. Over all six lines this is **not shown**: +0.023, standard error 0.0099; a second session's retest gave +0.013, standard error 0.0095. |
| Did replacing the top level by its own product help? | **No sign of it.** None of these six lines clearly beat guessing. But the fixed lines used about twice the processor time (212 against 94 seconds), so computing explains the difference equally well. |

Both retests use the same six chains. They are not two confirmations.

## What else was tried
- Two earlier made-up worlds were dropped: one was too noisy; in the other, guessing did as well as nearly every search.
- In the third world a first setting was tried on five chains. The improver was never replaced (0 of 10 and 0 of 15 attempts). Those rows are not in this folder.
- The rule allowed three settings. The third was not used: finding a better improver costs thousands of scores, while the solver needs about 1,000 in total.

## Limits
- Trial data from small made-up tasks. The setting was changed after the first trials were seen.
- Six chains cannot decide any of these questions.
- The engine is private. This folder lets you check the arithmetic, not repeat the runs.
- Test keys and programs gave all approvals; no person approved a step.
- Independent replications: 0. Second and third order: not established by these trials. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it
`python3 -I check.py` recalculates the numbers from four tables: `chains.csv`, `plain_search.csv`, `improver_retest.csv`, `improver_retest_second_session.csv`.
