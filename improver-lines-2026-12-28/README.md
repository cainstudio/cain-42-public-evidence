# Does the improver itself get better? Twelve lines, 28 December 2026

**Not shown.** The improved improvers were a little better on average, but after correction for four questions the difference could be chance. Doubling the compute helped more than four times as much.

**Editor and target, measured apart.** The *target* is a small formula that packs items into bins. The *editor* is the search that writes such formulas; it has ten settings. Here only the editor was improved, for three generations, in twelve separate lines. Then every editor had to write new formulas for tasks it had never seen, with the same compute. The score is the waste of those formulas.

| Question, fixed before the run | Waste saved, points [95% interval] | p, corrected | Verdict |
|---|---|---|---|
| Q1 Is the improved editor better than the first one? | +0.147 [+0.015, +0.280] | 0.127 | not shown |
| Q2 Is it better than an editor changed at random? | +0.095 [+0.001, +0.190] | 0.146 | not shown |
| Q3 Is generation 3 better than generation 1? | +0.036 [-0.018, +0.090] | 0.170 | not shown |
| Q4 Is Q1 also true in a world it never saw? | +0.111 [-0.018, +0.241] | 0.170 | not shown |

- **Few improvements were found:** 5 of 36 generations were adopted, 3 of them in the first round. Seven of the twelve lines adopted nothing and count as zero.
- **In all five lines that adopted a change, the final editor beat the first one** in the world it was improved in. That is a hint, not a result.
- **Price:** 10,064 searches went into improving the editors. **Simply doubling the compute** saved +0.657 [+0.583, +0.730] points; the improved editors were clearly worse than that (-0.509 [-0.660, -0.359]).
- The plan called for all of Q1, Q2 and Q3 before we may speak of continued second-order improvement. None was met.

**What it cannot show.** A small open program, not the CAIN-42 engine; one kind of problem; ten settings, not an agent that rewrites itself. The number of lines was chosen for the computing time, so a small real effect can have been missed. Planned, run and checked by us; nobody outside has repeated it. AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL.

## Check it
Plan and programs were fixed first (`PLAN.md`, `FROZEN.sha256`, `FROZEN_AT`). Needs Python 3, numpy, scipy and a C compiler.

    python3 analyse.py results       # the numbers above
    python3 recheck.py results       # a second program: all 36 decisions, the four intervals, 48 of the 4,320 scores calculated again
    python3 -m unittest test_archive

**One thing to know before you run `analyse.py`.** It writes `results/analysis.json` again, over the copy that `SHA256SUMS` lists. The file is frozen, so we do not change the program. On this machine the new copy came out byte for byte the same; on the Scan 16 auditor's machine it did not, and `SHA256SUMS` and `check_evidence.py` then failed on that one file. A different Python or numpy version is enough to change how a number is printed. **If that happens, nothing is wrong with the evidence:** restore the file with `git checkout results/analysis.json` and check again. `recheck.py` reads the rows and writes nothing.

Our run: 36 decisions, 0 wrong; 48 scores, 0 different (`results/recheck.txt`). The second program uses the same search code to repeat a score, so it finds changed records but not a mistake in the search itself. `recheck.py` was written after the run.

**Before this:** [the same question with one line](../archive-study-2026-12-28). There random settings did as well as the improved ones.
