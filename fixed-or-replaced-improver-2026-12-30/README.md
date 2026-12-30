# Should the top level of a self-improving system be replaced by its own product?
30 December 2026. A planned test: plan, programs and both analyses were locked before the first of the 60 chains.

**No, not in this test. Replacing it made the result worse, by a small amount: 0.0098 on a scale from 0 to 1 (95% interval 0.0055 to 0.0140).** This is one small piece of evidence against the simplest picture of recursive self-improvement, in which a system puts each better improver to work on improving itself.

## What was compared
| Level | What it does |
|---|---|
| Solver | sorts 24 made-up items into 4 groups |
| Improver | searches for better solvers |
| Top level | searches for better improvers |

Every chain ran for five generations with three lines on the same random numbers. In the **fixed** line the top level always stays the same textbook evolution. In the **replaced** line each newly found improver also becomes the top level. A third line was like the second, without the limit on search that made the comparison fair.
We then compared the improvers the lines ended with, on 100 fresh scores each. The plan asked that the top level of the replaced line search at least as much as that of the fixed line.

## Result
| Fixed minus replaced, plus means that fixed is better | Difference |
|---|---|
| **planned measure, all 60 chains** | **+0.0098** (+0.0055 to +0.0140), p below .001 |
| without the 5 chains in which the replaced line searched less than planned | +0.0108 (+0.0064 to +0.0153) |
| second scoring by another session, new random numbers | +0.0113 (+0.0070 to +0.0155) |
| second scoring, without the 5 chains | +0.0122 (+0.0077 to +0.0166) |

- **Is it large enough to matter?** We had called 0.01 useful beforehand. The loss is about that large; whether it reaches it is open.
- In 25 chains the fixed line ended with the better improver, in 8 the replaced line, and in 27 both ended with the same one.
- **The solvers did not differ:** -0.0030 (-0.0074 to +0.0013) in the last generation. The better improver brought no better solver here (exploratory).

## Read this beside it
- **Search was not short.** The top level of the replaced line made on average 1.21 times as many search tests. In 5 of 60 chains it made less than 0.98 times as many; the plan allowed 6.
- **Other computing was not equal.** The replaced line used less than half the processor time (205 against 445 seconds per chain) and 5% fewer tests of all kinds together. Its tests are cheaper, and it had fewer new candidates to examine. So this is a comparison at equal search, not at equal processor time.
- The limit on search changed nothing: the third line gave exactly the same improvers as the second.

## Beside the plan, exploratory
| | fixed | replaced |
|---|---|---|
| final improver against plain guessing | +0.0169 (+0.0122 to +0.0215) | +0.0071 (+0.0032 to +0.0110) |
| share of chains that found a new improver, generation 1 to 5 | 0.62, 0.43, 0.23, 0.18, 0.15 | 0.62, 0.30, 0.15, 0.02, 0.03 |

**Both lines beat guessing, by little. The replaced line almost stopped finding improvers after generation 3.** An improver that is good at improving solvers need not be good at improving improvers. That would explain it, but we did not test it.

## Limits
- One small artificial world, one kind of replacement, one attempt per generation. A textbook method solves these tasks as well as the best solver evolved here.
- **This says nothing about five generations that build on each other.** [Directive 78](../five-generation-trials-2026-12-29) stays closed: not enough evidence.
- The question came from six earlier trial chains. They are not counted here.
- [A test in another small world](../inherited-improver-settings-2026-12-30) asked a related question: does it help to inherit the improver's own settings? No advantage was shown. The two tests differ too much to confirm each other.
- Planned, run and checked by AI sessions of one owner: an internal check. The engine is private, so you can check the arithmetic but not repeat the runs. Programs, not a person, gave the approvals during the runs.
- Independent replications: 0. Second-order improvement: NOT ESTABLISHED. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## How it was checked
All 60 chains finished. Each was started once; there were no restarts. Two sessions wrote separate analyses before the run, and the fingerprints of both results were stored before either was opened. Both came to the same verdict. The rule was: if they differ, the weaker one counts.

## Check it
`python3 -I check.py` recalculates every number from `scores.csv` (the raw scores of both scorings) and `work.csv` (tests and processor time of every generation). In the files `self equal` is the replaced line, `self` the third line and `guess` plain guessing. The programs that were found are not included, only a number that shows which of them are the same.
