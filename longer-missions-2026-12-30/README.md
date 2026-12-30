# What happens when a mission gets longer?
30 December 2026. **Exploratory: a second look at 20,000 simulated missions that were already finished** ([the planned test](../missions-that-survive-crashes-2026-12-29)). No new experiment. The programs were written by an AI coding agent, not by CAIN-42.

**In these simulations longer missions needed a person more often. With the same number of planned faults at every length, the whole reason was one fixed rule: one step that nobody can check = one question.** Where every step could be checked, no loss with length was shown.

A mission has 4 to 8 steps (write, send, pay) and 1 to 3 planned faults, whatever its length. In 5% of the steps nobody can see whether they happened.

| Way of going on | 4 steps | 8 steps | Difference in points (99%) |
|---|---|---|---|
| finished correctly without a person: check first, with key | 77.6% | 63.1% | **-14.5 (-17.1 to -11.9)** |
| the same: repeat only if safe | 63.0% | 50.4% | **-12.6 (-15.4 to -9.7)** |
| the same: save progress (usual) | 47.5% | 47.3% | -0.2 (-3.1 to +2.7) |
| asks a person: check first, with key | 18.0% | 33.7% | +15.7 (+13.2 to +18.2) |
| **only missions where every step can be checked:** check first, with key | 94.6% | 95.1% | +0.5 (-0.9 to +2.0) |
| the same: repeat only if safe | 76.8% | 76.0% | -0.8 (-3.6 to +2.1) |

- **Mostly arithmetic.** With 5% such steps, 18.5% of the missions with 4 steps and 33.7% of those with 8 have at least one. By the same rule, not measured, it would be 87% at 40 steps.
- **Is the question needed?** 5,220 missions had such a step, and all of them ended in a question in every way that checks or asks. In 4,045 (77.5%) nothing had gone wrong there. The program does not believe an "ok", on purpose, because an ok can be false. Believing it would spare up to 4,239 questions and be wrong in 194 of them (4.6%). Which is better depends on what a wrong finish costs. Going on and reporting the step as "not proven" was not tested.
- **"Every step can be checked" does not mean "no questions":** repeat only if safe still asks in 23% to 25% of those missions.
- **"Save progress" does not fall, but only because it never looks:** at every length about half of its missions were wrong or did something irreversible twice.

## Limits
- The number of faults did not grow with the length. In real work it probably would, and faults do cost: from 1 to 3 faults -4.5 points (check first, with key) and -16.8 (repeat only if safe).
- We chose the faults, their shares and the 5%. The percentages say nothing about real software.
- The number of steps and the uncheckable steps in the table come from our unpublished generator. A reader can check the arithmetic, but not that table.
- Looked at afterwards, without a plan fixed before. Two AI sessions of the same project made the table separately from the same generator; both agree. That is an internal check.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 -I check.py` counts every number again from `missions-by-length.csv` (Python 3 only). Our output: `check.txt`.
