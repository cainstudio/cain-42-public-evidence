# When does agreement mislead?
30 December 2026. **Exploratory: a second look** at the 2,000 made-up worlds of [the test with seven advisers](../advisers-with-common-errors-2026-12-29). The questions were written down before the only run ([QUESTIONS.md](QUESTIONS.md)). No people, no language model; the programs were written by an AI coding agent, not by CAIN-42.

**When four of seven advisers agreed, they were right in 83 to 86% of the cases if the group held no copies, and in 29 to 49% if it did.** That copies make agreement look stronger is long known.

Seven advisers answer 200 questions per world, with five possible answers. Two (known kind) or three (other kind) mostly repeat another one.

| How often is the largest group right? | Known kind | Other kind |
|---|---|---|
| 3 of 7 agree | 30% | 24% |
| 4 of 7 agree | 54% | 31% |
| 5 of 7 agree | 75% | 60% |
| 6 of 7 agree | 89% | 81% |
| all 7 agree | 95% | 92% |
| **4 agree, no copies in the group** | **83%** (82 to 84) | **86%** (85 to 88) |
| **4 agree, copies in the group** | **49%** (48 to 50) | **29%** (28 to 30) |

In 23% and 40% of all questions at least four agreed and were wrong. When the largest group was wrong, somebody else was right in 94% and 90% of the cases.

| Way of deciding | Largest group wrong: finds the right answer | Largest group right: loses it |
|---|---|---|
| counts less who errs together | 44% and 39% | **9% and 10%** |
| the best few | **50% and 43%** | 16% and 16% |
| the one proven expert | 42% and 36% | 21% and 19% |

## What a second session added, on 2,000 new worlds
- **Repeated:** every share in the two tables came out within one percentage point ([five.txt](second_session/five.txt)). Same simulation and same AI model, so this is an internal check.
- **Against our own method:** where at least four agreed on something wrong and somebody else was right, counting common errors found the right answer less often than the best usual method, by 7.7 points (99% interval 6.8 to 8.6) and 2.0 (1.1 to 2.9). It wins overall because it leaves a right majority less often, by 5.9 and 5.8 points ([look2.txt](second_session/look2.txt)).
- **Who is in the group explains only a small part of the gap:** with equal shares of groups that hold the expert for the subject it falls from 36 to 32 points and from 60 to 55 ([expert.txt](second_session/expert.txt)). Other causes are not ruled out.

## Limits
- The size of these numbers follows from how many advisers were made to copy. Other worlds give other numbers.
- Copying was known to this count, not to the ways of deciding.
- Ties for the largest group (12% and 4% of the questions) are left out of the shares. Saying nothing counts as not right.
- Many numbers, no correction, no verdicts.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 -I check.py` counts every share of the two tables from `worlds.csv` (Python 3 only). Our output: `check.txt`.
`python3 look.py` makes the worlds again from the published program and writes `worlds.csv` (needs numpy); its output is `look.txt`. The programs in `second_session` need `advisers.py` and `tuned.json` from the package named above beside them; `look.py` there is run with `1000`.
