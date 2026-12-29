# Repeat this result yourself: a packing loop that looks ahead

**Claim to test:** on simulated streams of items, a loop that tries four known packing rules ahead, and chooses again every 250 items, uses fewer bins than always using best fit. In our run: 0.90 points fewer (99% interval 0.59 to 1.21), on 96 streams.

**We tried it on a second set of 96 new streams** ([output](original/second-streams.txt)), after our plan and only to test this package:

| Question | First set, planned | Second set |
|---|---|---|
| C0 look ahead better than best fit | **yes**, -0.90 (-1.21 to -0.59) | **yes**, -0.97 (-1.32 to -0.61) |
| C1 choosing again better than choosing once | yes, -0.60 (-1.11 to -0.09) | **not shown**, -0.27 (-0.76 to +0.23) |
| C2 true information better than information from another stream | yes, -0.54 (-0.94 to -0.15) | yes, -0.49 (-0.83 to -0.15) |
| C3 random mixing better than best fit | not shown | not shown |
| C4 cheap version better than best fit | **not shown**, -0.15 (-0.31 to +0.01) | **not shown**, -0.17 (-0.36 to +0.02) |

So the win itself and the value of true information held twice. That adapting during the stream helps is less certain than our first set suggested.

**You need** Python 3.10 or newer. No other package, no network, no account, no trust in us: the whole program is about 100 lines in `closed_loop/loop.py` and `causal/causal.py`.

```bash
python3 -I reproduce.py same         # calculates our 672 rows again and compares each one
python3 -I reproduce.py new 31415    # the real test: 96 streams nobody has seen; choose your own number
```
Each takes one to five minutes. `python3 -I verify.py` checks our rows with a second program that packs and calculates in its own way (about a minute). `SHA256SUMS` finds changed files; it does not show that a result is true.

**What would speak against us:** in `new`, line C0 says "not shown", or the difference is above zero. C1 and C2 explain why the loop wins; C4 is a cheap version. The plan, written before our run, is `original/PLAN.md`.

**Better still:** do not use our program. Everything needed to write your own is in [SPEC.md](SPEC.md).

**Please report** ([form](REPORT_FORM.md)) what you ran, your Python version, your number, the full output and every difference, also if it goes against us. Say whether you have any tie to the project.

**Limits**
- All of this was run inside one project. You have only our word that the plan was written before the run.
- One simulated task. The streams come from our generator.
- The loop does about eight times more packing work than best fit. It is not a gain at equal compute.
- Choosing among known rules by simulation is an old idea. An outside AI agent wrote this loop and the test. It does not show that CAIN-42 improves itself.
- `same` only shows that the program gives the same numbers again. It is not a replication.

**State:** repeated by nobody outside the project. Independent external replications: 0. AGI: not established. RSI: experimental.

An earlier test on 96 other streams, with more fixed rules, is in `closed_loop/` ([plan](closed_loop/PLAN.md), [numbers](closed_loop/report.txt)). `python3 -I test_package.py` damages copies of our rows and checks that each damage is noticed. No licence has been chosen yet: you may read and run this for checking; ask before reusing the code.
