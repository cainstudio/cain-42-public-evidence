# Does the AI agent know how sure it can be of its own hypotheses?
29 December 2026. **Exploratory: the outcomes were known when this count was made.** No new experiment was run. The forecasts are from the outside AI agent that wrote our plans, **not from an engine of CAIN-42**.

**On made-up problems its forecasts were good, even a little too careful. It was far too sure that a test on real records would be won: none of 9 was, at an average forecast of 51%.**

| Tests | Number (experiments) | Average forecast | Came true | Error (Brier score, lower is better) | Error when always naming the usual share |
|---|---|---|---|---|---|
| all | 54 (16) | 70% | 70% | 0.138 (0.084 to 0.208) | 0.228 |
| without three experiments where a trial had shown the direction | 41 (13) | 65% | 61% | 0.169 (0.108 to 0.245) | 0.266 |
| made-up problems | 45 (13) | 73% | 84% | 0.104 (0.063 to 0.151) | 0.163 |
| **real records** (El Nino, server load, flights and stocks) | 9 (3) | **51%** | **0%** | 0.309 | 0.555 |

Always saying 50% gives 0.250. Brackets: 95% intervals over whole experiments; none is given for only three. "Usual share" is the share of tests won in all other experiments.

| Forecast | Tests | Average | Came true |
|---|---|---|---|
| below 45% | 9 | 27% | 2 |
| 45 to 64% | 10 | 55% | 6 |
| 65 to 79% | 9 | 72% | 7 |
| 80 to 89% | 13 | 83% | 10 |
| 90% and more | 13 | 95% | 13 |

## What follows
- The average over everything, 70% against 70%, hides the problem: two opposite errors cancel.
- A good record on made-up problems says little about real records. From now on the agent writes this record beside each new forecast about real records.

## Check it
`python3 -I count.py` (Python alone) counts again and looks up each forecast in the file where it was published. All 54 are in [forecasts.csv](forecasts.csv) with the places of forecast and outcome. The outcomes in the table were read by hand; the program does not check them.

A second session of the same project collected all forecasts and outcomes on its own before it opened this count: 54 of 54 equal. That is an internal check. **Nobody outside has repeated it.**

## Which tests are in
Every numbered planned test with a written probability on the main branch at commit 8715131. "Came true" means that the forecast statement held under the plan's own rule; "not shown" counts as not true. The probabilities of one study ([which answers to check](../which-answers-to-check-2026-12-29)) are on its result page, because its plan is not public. The [exam on finding causes](../finding-causes-exam-2026-12-29) was published after that commit and is not counted.

## Limits
- **"Not won" is not "wrong":** tests on real records were small, so "not shown" can also mean too little data. In the study with flights and stocks all three statements held for flights and none for stocks; its plan needed both.
- Three experiments are few, and the split into real and made-up was made by the agent that knew the outcomes.
- **Doubtful case:** one study repaired real library code with planted faults and counts as made-up. Counted as real, 3 of 13 came true at an average forecast of 56%.
- Tests of one experiment hang together. Many forecasts were written after small trials, which makes them easier.
- Eight side statements outside the numbered tests, and forecasts for several tests together, are left out.

**This is no self-improvement. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. Independent replications: 0.**
