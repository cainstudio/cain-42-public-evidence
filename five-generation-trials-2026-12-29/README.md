# Five generations in a row (Directive 78): closed without a test, verdict E
29 December 2026. **The planned five-generation test was never frozen and never run. The owner closed Directive 78 with verdict E: not enough evidence.** These are the trial runs that showed why. Trials choose a design; they do not confirm anything.

**The question was:** can a system improve itself five times in a row, and does the part that makes the improvements get better too?

**What the trials showed: with this design, "yes" could not be reached.** On average, one plain search with far less computing did better than five generations.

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
| Did replacing the top level by its own product help? | **No sign of it.** None of these six lines clearly beat guessing. The fixed lines used about twice the processor time (212 against 94 seconds). More search is probably not the reason, see "Correction". |

Both retests use the same six chains. They are not two confirmations.

## Correction, 29 December 2026
An earlier version of this page said that more computing explains the advantage of the fixed lines equally well. We have now counted the work in five later chains of the same setting. In the search for a better improver, the self-replacing lines used **1.06 to 1.25 times as many** tests as the fixed lines, and still only 0.36 to 0.81 times the processor time: their tests are cheaper. So a lack of search does not explain it there. The fixed lines did run more final checks of new candidates, because they found more of them. **Update, 30 December 2026:** [a planned test with 60 new chains](../fixed-or-replaced-improver-2026-12-30) has answered whether replacing the top level does harm: yes, a little, in this small world.

## The first setting: the improver never changed
| Line, 2 chains | Solver after generation 1 | after generation 5 |
|---|---|---|
| self-replacing | 0.511, 0.538 | 0.599, 0.606 |
| fixed top level | 0.603, 0.350 | 0.603, 0.578 |
| improver drawn by chance | 0.592, 0.600 | 0.614, 0.606 |
| only the solver changes | 0.598, 0.610 | 0.609, 0.610 |
| hand-made improver | 0.606, 0.615 | 0.609, 0.615 |
| one plain search, computing of all five | - | 0.602, 0.607 |

The improver was replaced in 0 of 10 generations of the self-replacing line. Simpler lines were already near 0.6 after one generation. That is why the setting was changed.

## What else was tried
- Two earlier made-up worlds were dropped: one was too noisy; in the other, guessing did as well as nearly every search.
- The first setting also ran on three chains of the second session: the improver was replaced in 0 of 15 generations. Those rows are not in this folder.
- The rule allowed three settings. The third was not used: finding a better improver costs thousands of scores, while the solver needs about 1,000 in total.

## Limits
- Trial data from small made-up tasks. The setting was changed after the first trials were seen.
- Six chains cannot decide any of these questions.
- The engine is private. This folder lets you check the arithmetic, not repeat the runs.
- Test keys and programs gave all approvals; no person approved a step.
- Independent replications: 0. Second and third order: not established by these trials. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it
`python3 -I check.py` recalculates the numbers from six tables: `first_setting.csv`, `search_computing.csv`, `chains.csv`, `plain_search.csv`, `improver_retest.csv`, `improver_retest_second_session.csv`.
