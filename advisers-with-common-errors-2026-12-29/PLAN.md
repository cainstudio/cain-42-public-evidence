# Directive 106: several advisers of unequal quality (row W27)
**FROZEN, 29 December 2026, after the attack by session f6865c. No exam world opened before. Not public.** Simulation only. **The advisers are made up. None is a person, none is a language model.** Nothing here says anything about people working with AI: that part of the directive stays BLOCKED without real participants, their consent and a plan for their data.

## The world (`advisers.py`)
200 questions per world, four subjects, seven advisers. Right answer +1, wrong -0.5, silence 0; each adviser asked costs 0.02, asking back which subject a question belongs to costs 0.03 (without it only a hint, right in about 80%).
- One real expert per subject (right 80 to 95%), others 25 to 60%.
- Two advisers mostly repeat a third. 40% of all errors are the same popular wrong answer: **false agreement**.
- One adviser changes in quality without notice. One always says he is 97% sure; all others say how sure they are, with a leaning of their own (up to 0.25) and noise (0.2).
- 15% of the questions cannot be answered; saying so is right. The truth is told afterwards in half of the questions only.
- **Other kind of world:** three followers, two who change, the hint right in 70%.

## Ways of working (stages of building) and usual methods
| Stage | Adds |
|---|---|
| 1 | asks back, goes to the adviser proven best in this subject |
| 3 | weighs answers by proven skill, pays for another one only while doubt is worth the price |
| 4 | an answer counts less from somebody who usually errs together with one already heard ("common errors") |
| 5 | uses stated sureness too, corrected by how often it was right |

"Common errors" is measured, not copying: advisers who do not copy also share the popular wrong answer.

Usual methods, all asking back: textbook weighting by error rate; best few advisers with damped votes; pay-as-needed with damped votes; corrected sureness; Dawid and Skene online (learns from agreement when no truth is told); online logistic regression. Simple ones: vote, best adviser so far, loudest adviser, chance. Yardstick: told the true quality.
**Every method gets the same tuning:** 64 settings, the hand-made one among them, on the same worlds of the known kind.

## Planned tests (unit = one world, 1,000 of each kind, 99.64% interval: 14 verdicts, at most 5% chance of one false one)
| Test | Question |
|---|---|
| B1 | asks back and goes to the proven expert, against the best adviser so far |
| B2 | best few advisers against the one proven expert |
| B3 | pays only for useful advice, against the best few |
| **B4** | sees common errors, against **the best usual method on 500 development worlds: pay-as-needed with damped votes** (0.488; regression 0.469, best few 0.459, Dawid and Skene 0.457, corrected sureness 0.407) |
| B5 | stage 4 against textbook weighting that asks back too |
| B6 | settings found by the program against settings made by hand |
| B7 | stage 5 against corrected sureness alone (same information) |

SUPPORTED, CONTRADICTED and NOT SHOWN as in the plan of Directive 105. An advantage below 0.01 points per question is reported as "too small to matter", whatever the interval says.

## Not tested, and said so
Understanding wishes in free text and discussion in language (needs a model: the user's decision); people; memory over sessions; generations and second order (rows W6 and W7; the improver test in Directive 105 is the only try). Agreement of advisers is never a permission; the permission step of the governed loop is unchanged and not part of this test.

## Known before the exam (development worlds, exploratory)
Stage 4 minus the main rival +0.017 (known kind) and +0.016 (other kind); **stage 5 is worse than stage 4** in the known kind (-0.012), so stage 5 is no progress on stage 4. The leads against vote and simple weighting are ten times larger and mean little.
The yardstick "told the quality" is measured on the same questions, so it sees a little of the answers.
**Leak test by f6865c** (leak.py, on the draft program): untold truths, the future, the unpaid subject and the change were altered; no decision moved.
Tries: `try1` (stated sureness nearly the truth, three usual methods missing), then this version.

## Forecasts of the AI session, after seeing development worlds
B1, B2, B3, B5, B6, B7: 0.97 in both kinds. **B4: 0.95 known kind, 0.93 other kind;** below 0.01 in size: 0.05.

## Exam
`advisers.py SEED 500 200 rows` twice (two seeds from f6865c), then `count.py`. f6865c counts from the raw rows with its own program. Independent replications stay 0.
