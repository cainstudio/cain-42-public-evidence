# How much of a first look survives the locked exam?
30 December 2026. **Exploratory: a count from our own records, collected by hand, with the outcomes known.** No new experiment.

A first look tries an idea on some data. A locked exam tests it once on new data, with the plan fixed before. If first looks mislead us, the exam should show it.

**Where we know that a first look was wrong, an exam had caught it. How many wrong ones passed we cannot know, because on open questions nobody knows the truth. Most gains in this small count held; picking the best of many was the clearest danger.**

The studies are from an AI coding agent working on CAIN-42. No CAIN-42 engine took part in this count.

| How the first look was picked | Pairs, first look at least .01 in size | Share of it left in the exam |
|---|---|---|
| not the best of many | 9 | 0.81 to 1.24 in eight; 0.28 in one, which was a loss |
| looked at only afterwards | 2 | 0.18 and 0.90 |
| best of 18 rules on 30 tasks ([G2](../five-tests-no-compounding-2026-12-29)) | 1 | **turned round:** 0.27 better became 0.10 worse |
| best of 18 settings on the same 150 problems ([memory of earlier problems](../coordination-and-memory-2026-12-29)) | 1 | **gone:** 0.084 better became 0.013 worse (not shown) |

17 pairs from seven studies are in [pairs.csv](pairs.csv). Four first looks were smaller than .01; two of these turned from just below zero to above it.

- **Another best of many also vanished:** a rule for choosing experiments, best of 40, in the [exam on finding causes](../finding-causes-exam-2026-12-29). It was measured in another unit there, so it is not in the table.
- Looks without such a pick shrank too (0.18, 0.28).

## Three ways a gain disappeared
| Cause | Example | What can stop it |
|---|---|---|
| luck in choosing | the three cases above | new data after the choice |
| a rival that was too weak | [forecasts](../forecast-mixtures-2026-12-30): 4% against weak rivals, nothing useful against simple mixtures | somebody else names the rivals |
| a fault only somebody else saw | [digital twin](../digital-twin-real-job-queues-2026-12-30): a wrong sentence fell to a second session's attack | an attack before the exam |

A locked exam with new data stops only the first.

## Limits
- **This count flatters us.** First looks that were dropped without an exam are missing, and only looks with written numbers could be used.
- **The nine pairs are not nine cases.** They come from four studies, so no interval is given. The rows on picking hold one case each.
- Five pairs come from one study that used the same 3,823 pictures in look and exam, only in new orders. Part of the agreement is that, and two of its claims were planned as repeats.
- Most first looks were not published, so outsiders can check the exam column but not every number of the first. The file says which.
- The selection was made by one AI session and attacked by another of the same project, which found a missing case and a conclusion that went too far. Both are corrected here.

This count says nothing about a system that improves itself. Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 -I check.py` counts the table again from `pairs.csv` (Python 3 only). The last column of the file names the package with each exam.
