# From small failures to large ones: result
**Four of five planned tests won. From records of small failures only, the software foresaw collapses it had never seen better than simple rules, and named how failures spread in 141 of 160 new networks. Its protection plan was not shown to be better than a simple one.** Everything is simulated; the plan was frozen before the exam.

| Test (99%), 160 new networks | Learned minus rival | Verdict | Predicted |
|---|---|---|---|
| T1 error of predicted damage, against "best simple" | **-0.126** (-0.156 to -0.096) | BETTER | 0.95 |
| T2 error of the tipping size, against "best simple" | **-2.5** failed parts (-3.6 to -1.4) | BETTER | 0.90 |
| T3 damage after protecting four parts, against "worst when hit" | -0.006 (-0.014 to +0.001) | not shown | 0.30 |
| T4 names the right world, more than 75% | **88%** (81 to 94%) | SHOWN | 0.85 |
| T5 error of predicted damage, against the size curve | **-0.096** (-0.128 to -0.066) | BETTER | 0.85 |

| Mean error of predicted damage (share of the network) | Threshold world | Contagion world |
|---|---|---|
| learned | 0.154 | 0.052 |
| size curve | **0.124** | 0.273 |
| adding up single parts | 0.515 | **0.031** |
| black box | 0.394 | 0.047 |
| best simple, chosen on small shocks | 0.310 | 0.147 |

- **No method is best everywhere.** In each world one simple rule beats the software: the size curve in threshold networks, adding up in contagion. The software wins because it is good in both, and because small shocks do not tell which simple rule to trust.
- **The whole is more than its parts, measured:** in threshold networks small shocks damage 9%, large ones 86%. Adding up the parts misses this completely (error 0.52).
- **Weak spots:** it still misses the tipping size by about three failed parts out of eight. It took 19 of 80 contagion networks for threshold networks, never the reverse.
- **Protection:** the plan lowers damage (threshold 0.80 to 0.58), but so does protecting the parts whose failure was followed by most damage. Protecting the parts with most links in the true network, which the software does not know, is better.

**Checks:** programs unchanged since the freeze; six tests; second count by separate code gives the same (`recheck.txt`); 16 networks simulated again part by part by separate code, mean difference 0.003 (`world.txt`).
**Limits:** simulated networks of 50 parts, two ways of spreading, both among the explanations the software may choose from. In a world with a third way it would be wrong. Known techniques; an AI agent wrote everything. No real network, no control of a real system, no claim of intelligence.
