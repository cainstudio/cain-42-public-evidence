# Keep several models of a system, or choose one?
30 December 2026. **Exploratory: a new count over 96 finished systems** of [the digital twin test](../digital-twin-real-job-queues-2026-12-30). The questions were written down before the only run ([QUESTIONS.md](QUESTIONS.md)), but the main averages of that test were already known. Textbook methods; the program was written by an AI coding agent, not by CAIN-42.

**Averaging several explanations beat betting on the best-fitting one. Over all systems it was not shown better than always using the simplest model. When the true reason was on none of the lists, averaging was still far worse than the simplest model.**

96 small job systems with real waits. A program sees one ordinary run and foretells the mean time after three changes, starting from the measured time. It knows three explanations; in 24 systems the true one, a regular pause, is missing. Error = size of log(foretold / real), smaller is better. The models were simulated again with other random numbers, so the averages differ a little from the older page (0.575 and 0.501 there):

| Way | All 96 | 72 known | 24 with the pause |
|---|---|---|---|
| the model that fits best | 0.571 | 0.455 | 0.918 |
| always the simplest | 0.500 | 0.568 | 0.296 |
| average of all 11 settings, by fit | 0.511 | 0.383 | 0.895 |
| plain average of the three explanations | 0.458 | 0.417 | 0.583 |
| the best-fitting one, but the simplest when an alarm rings | 0.415 | 0.455 | 0.296 |

| Difference, 95% interval over systems | All 96 | 72 known | 24 with the pause |
|---|---|---|---|
| average by fit - best-fitting | -0.060 (-0.087 to -0.032) | -0.072 (-0.108 to -0.037) | -0.022 (-0.044 to 0.000) |
| plain average - best-fitting | -0.112 (-0.155 to -0.069) | -0.038 (-0.075 to -0.001) | -0.335 (-0.420 to -0.249) |
| plain average - simplest | -0.042 (-0.106 to +0.023), not shown | -0.151 (-0.215 to -0.087) | **+0.287 (+0.207 to +0.367), worse** |
| with alarm - simplest | -0.085 (-0.146 to -0.024) | -0.113 (-0.194 to -0.033) | 0.000, the same by construction |

- **Disagreement warns:** the wider the three forecasts lay apart, the more often the error was above 0.5 (area 0.79; 0.80 among the known; chance is 0.50).
- **The truth was often outside:** 111 of 288 real values lay between the lowest and the highest of the three forecasts.

## Limits
- **The row with the alarm is flattering, and its difference to "always the simplest" is not the alarm's merit:** the alarm rang only in the 24 systems with the pause, and there the two are the same. That difference is the gain of choosing in the known systems. What the alarm brings shows against choosing without it, 0.571 to 0.415, all of it from those 24 (0.918 to 0.296); compared afterwards. Its limit comes from an earlier look at the same systems, where it rang in all 24 with the pause and in none of the others. One size of pause.
- Against the plain average the row with the alarm was not shown better over all 96, -0.043 (-0.087 to +0.001), and in the known systems it was worse, +0.038 (0.001 to 0.075); compared afterwards by a second session, which also counted the tables again with its own program: same numbers.
- Twelve comparisons, not corrected. One author for the systems and the models, who knew the kinds.
- That averaging beats choosing is long known. No engine of CAIN-42 took part, and nothing here improved itself.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 -I look.py table rows.jsonl` counts every number from the stored forecasts (Python 3 only, a second). Our output: `look.txt`.
To make the forecasts again (needs numpy, some minutes): `python3 look.py ../digital-twin-real-job-queues-2026-12-30 0`, then 1 and 2; together they are `rows.jsonl`.
