# What does more compute buy? A scaling study, 28 December 2026
**Complete: plan, code, every raw result.** A small open search, not the CAIN-42 engine. No language model, no adoption in CAIN-42. The plan was fixed before the first real run (`PLAN.md`, `FROZEN.sha256`).

**Result: more compute helped on every task at home, by less each time. The programs it found did not carry over to other worlds.** There, a simple known rule (best fit) was better on average on all 60 tasks.

**Task:** small formulas decide where items go into bins. 60 new tasks in each of two home worlds, 250 to 16,000 candidates per search, tested on new instances and in four foreign worlds.

| Question | Waste saved, points [95% interval] | Tasks better : worse | Corrected p | Verdict |
|---|---|---|---|---|
| P1 16 times the compute, at home | +1.41 [+1.26, +1.56] | 60 : 0 | < 0.0001 | helps |
| P2 does a doubling bring less later? | +0.33 [+0.25, +0.41] | 51 : 9 | < 0.0001 | yes, less |
| P3 best result against best fit, foreign worlds | -11.38 [-15.41, -7.80] | 0 : 60 | < 0.0001 | **worse: no transfer** |
| P4 16 times the compute, foreign worlds | +15.99 [+5.67, +27.50] | 32 : 28 | 0.058 | not shown |
| P5 eight separate searches against one, equal compute | -0.32 [-0.40, -0.24] | 8 : 52 | < 0.0001 | worse |
| P6 fewer candidates, four times the exam, equal compute | -0.89 [-1.07, -0.72] | 4 : 56 | < 0.0001 | worse |

**Read P3 and P4 with care.** The averages are driven by collapses: with 16,000 candidates, 25 of 120 winners were at least 20 points worse than best fit in some foreign world. The median loss is 3.5 points. In two foreign worlds, winners from the "uniform" home were a little better than best fit.

**The curve at home:** waste falls from 4.04% (250 candidates) to 3.02% (1,000), 1.99% (4,000) and 1.61% (16,000). The last doubling saved 0.14 points.

**Only a look, not a planned test:** five improvers that had been improved earlier led the first one by 0.29 points at 1,000 candidates and by nothing (-0.02) at 8,000.

**It does not show** recursion, general intelligence, or anything about the CAIN-42 engine or other systems. Second-order improvement of CAIN-42: NOT ESTABLISHED. AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. Independent external replications: 0.

## Check it or run it again
Needs Python 3, numpy, scipy and a C compiler.

    python3 analyse.py results          # the numbers above
    python3 recheck.py scaling .        # a second program that shares no code with the analysis
    python3 -m unittest test_scale      # tests of the programs

Our own second check: 6 of 6 planned results the same, 30 scores calculated again, 4 whole searches run again, 0 different (`results/recheck.txt`). The same project wrote it. **We would welcome a repeat by someone else:** open an issue with your numbers, also if they differ.
