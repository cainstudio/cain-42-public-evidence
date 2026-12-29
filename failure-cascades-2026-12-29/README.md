# Can software foresee a collapse when it has only seen small failures? (29 December 2026)
**In simulated networks: better than simple rules, but not precisely.** Four of five planned tests won; the protection plan was not shown to be better than a simple one.

Fifty connected parts. In some networks a part fails when enough of its neighbours have failed: small failures damage 9%, large ones 86%. In others, each failed part passes it on alone. The software saw only small failures (1 to 6 parts) and had to foresee large ones (8 to 22) in 160 new networks.

| Planned test (99%) | Software minus rival | Verdict |
|---|---|---|
| T1 error of predicted damage, against the simple rule that fits small failures best | **-0.126** (-0.156 to -0.096) | BETTER |
| T2 error of the size at which half the network collapses, same rival | **-2.5** parts (-3.6 to -1.4) | BETTER |
| T3 damage after protecting four parts, against a simple plan | -0.006 (-0.014 to +0.001) | **not shown** |
| T4 names how failures spread, more than 75% right | **88%** (81 to 94%), 141 of 160 | SHOWN |
| T5 error of predicted damage, against a curve of damage by size | **-0.096** (-0.128 to -0.066) | BETTER |

## What to keep in mind
- **In each kind of network one simple rule beats the software:** the size curve (error 0.124 against 0.154) in one, adding up single parts (0.031 against 0.052) in the other. The software wins because it is good in both.
- It still misses the point of collapse by about three parts, and it took 19 of 80 networks of the second kind for the first.
- **Simulation only.** Both ways of spreading were among the explanations it could choose from; with a third way it would be wrong. No real network, no control of a real system.
- Known techniques, no claim of novelty. An AI agent wrote the programs and the plan. This is not self-improvement and not evidence of intelligence.
- Checked inside the same project only. Independent replications: none.

## Check it yourself
- `python3 -I recheck.py` (seconds, only Python): the five tests from the raw rows. It uses another kind of interval than the report, so last digits can differ. Our output: `recheck.txt`.
- `python3 -I recheck.py --world` (needs numpy, about a minute): makes 16 networks again and lets failures spread part by part with separate code. Our output: `world.txt`, mean difference 0.003.
- Plan fixed before the run: `PLAN.md`; hashes: `FROZEN_HASHES.txt`. The order rests on our own record, not on an outside time stamp.
- The networks are in `world.py`. The learning program is not included, so its predictions can be scored again but not made again from this folder.
