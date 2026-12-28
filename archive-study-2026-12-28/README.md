# Can a search improve the way it searches? A small open study, 28 December 2026
**Complete: plan, code, every raw result.** It is a separate small program, not the CAIN-42 engine; anyone can run it. No language model, no approval path, no adoption in CAIN-42. The plan was fixed before the first real run (`PLAN.md`, `FROZEN.sha256`).

**Task:** small formulas decide where items go into bins (online bin packing, our own instances). Less waste is better. 1,000 candidates per search, 100 paired tasks in each of two worlds.

| Main question | Waste saved, points [95% interval] | Corrected p | Verdict |
|---|---|---|---|
| H1 archive against greedy search | -0.15 [-0.46, +0.16] | 0.33 | not shown |
| H2 archive against random search | +0.28 [+0.06, +0.51] | 0.038 | better |
| H3 improved improver against the first one, new tasks | +0.36 [+0.12, +0.60] | 0.016 | better |
| H4 the same in a world it never saw | +0.27 [+0.02, +0.52] | 0.063 | not shown after correction |

**Read H3 with care.** A control whose ten settings were changed **at random** did as well as the improved improver: difference -0.04 [-0.32, +0.23]. So the first settings were easy to beat, and **this does not show that the improvement process found something special.** Only the first of three improver generations was accepted; the next two brought nothing. There was one improver line.

**It does not show** an agent that rewrites itself, sustained recursion, or anything about other systems. Second-order improvement of CAIN-42: NOT ESTABLISHED. AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. Independent external replications: 0.

## Check it or run it again
Needs Python 3, numpy and a C compiler.

    python3 analyse.py results       # the numbers above
    python3 recheck.py results       # a second program: 80 of the 1,600 scores calculated again, 24 saved archives checked
    python3 -m unittest test_archive # tests of the archive

**One thing to know before you run `analyse.py`.** It writes `results/analysis.json` again, over the copy that `SHA256SUMS` lists. The file is frozen, so we do not change the program. On this machine the new copy came out byte for byte the same; on the Scan 16 auditor's machine it did not, and `SHA256SUMS` and `check_evidence.py` then failed on that one file. A different Python or numpy version is enough to change how a number is printed. **If that happens, nothing is wrong with the evidence:** restore the file with `git checkout results/analysis.json` and check again. `recheck.py` reads the rows and writes nothing.

Our own run: 80 scores, 0 different; 24 archives, 0 broken links (`results/recheck.txt`). **We would welcome a repeat by someone else:** open an issue with your numbers, also if they differ.
