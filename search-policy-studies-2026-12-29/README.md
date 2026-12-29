# Our evolved search policies lose to random settings (29 December 2026)
CAIN-42 evolves *search policies*: the settings of a program that looks for formulas. We asked whether two ideas for evolving them work better together. The control answered a more important question.

**Result: choosing policies by their score did worse than accepting every random change.** And 120 of 120 settings drawn at random, with no search at all, beat the policy that all our searches start from.

| 280 runs, equal compute, 40 seeds each | Gain on new tasks | Gain in training |
|---|---|---|
| **accepts every random change, looks at no score** (control) | **+0.216** | +0.210 |
| archive with credit, population settings only (the combination tested) | +0.185 | +0.479 |
| archive without credit, population settings only | +0.172 | +0.467 |
| always change the best policy, population settings only | +0.138 | +0.453 |
| the three searches over all settings | +0.095 to +0.099 | +0.331 to +0.401 |

| Test, planned before the run | Effect (95% interval) | Verdict |
|---|---|---|
| T1 change population settings only | +0.064 (+0.039 to +0.090) | supported |
| T2 archive with credit | +0.021 (-0.003 to +0.044) | no useful effect |
| T3 together more than the sum | +0.051 (-0.004 to +0.106) | not shown |
| **T4 choosing against accepting everything** | **-0.078 (-0.115 to -0.041)** | **contradicted** |
| T5 credit alone | +0.005 (-0.015 to +0.025) | no useful effect |

By the rule fixed before the run the combination counted as useful, because it beat both of its parts. It did not beat the control, so it is not adopted.

## Why? (looked at after the result, exploratory)
On the same 48 tasks, gain over the starting policy: random settings **+0.341**, control +0.312, combination +0.260, always the best +0.220. The starting policy is poor, so nearly any move away from it helps. Choosing on 24 repeated training tasks keeps a policy near that start and rewards luck.

## What it means for an earlier claim
Our [public cycle 1 package](https://github.com/cainstudio/cain-42-reproduce-cycle-1) reports a gain of +0.204 over the same starting policy. **The number is right, but it does not show that evolution found something good:** 88% of the random settings did better than that policy.

## Also in this package
- **Generations** (12 chains, exploratory): inheriting through four generations ended level with one long run on as many different tasks, -0.003 (-0.094 to +0.089).
- **Packing** (a different part of the project): formulas that can see how many bins stand at each level beat the known rule "sum of squares" on the kinds of task they were trained for, by 0.20 (0.07 to 0.33) and 0.26 (0.17 to 0.35) points of waste. This is a second program on new streams, written by a second session of the same project. An AI agent added the new inputs; the search found the formulas. In the first program's tests a chooser between two known rules was about as good at home and better on other kinds. The formulas are not in this package.

## Check it
`python3 -I recheck.py` calculates every number again from [results/rows.jsonl](results/rows.jsonl) in seconds; our output: [results/recheck.txt](results/recheck.txt). It cannot repeat the searches: the engine for these studies is not here. 14 of the 280 records were run again by us without a difference.

## Limits
- Our own small tasks and a small formula searcher; no language model; no outside benchmark.
- Everything was done inside one project. **Independent replications: 0.**
- Not recursive self-improvement. At this level it is evidence against it.

**AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL.**
