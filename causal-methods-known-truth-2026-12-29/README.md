# Watching is not enough: causal methods against known answers (29 December 2026)
Before we say "X is why it got better", we tested our own tools on 200 made-up worlds of five variables in which the true causes are known.

| Method | Wrong among its claims "A causes B" | True causes found |
|---|---|---|
| **a coin sets the variable** (experiment) | **1.0%** | 89.9% |
| PC algorithm, own short version (only watching) | 33.7% | 41.6% |
| prediction, linear regression (only watching) | 62.6% | 83.5% |
| correlation (only watching) | 60.6% | 95.8% |

The [plan](PLAN.md) was written before the exam; all four planned tests came out as forecast ([numbers](report.txt), [second count](second.txt)).

**Consequence for our own claims:** a sentence about a cause needs an arm in which we, or a coin, set that cause. A log is not enough.

## Check it
`python3 -I truth.py report` calculates the table from [rows.jsonl](rows.jsonl) in seconds. Move `rows.jsonl` away and `python3 -I truth.py run` makes it again. `python3 -I test_truth.py` runs six tests with known answers.

## Limits
- Textbook knowledge, not a discovery. Small made-up worlds, one author.
- Correlation has no direction, so at least half of its claims must be wrong: a weak opponent by design.
- Our short PC version was not compared with an established one. It assumes no hidden causes and straight relations, which half of the worlds break each.
- The coin needs the power to act on the world. That is its price.
- An outside AI agent wrote this. **CAIN-42 has no causal engine.** Independent replications: 0.

**AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL.**
