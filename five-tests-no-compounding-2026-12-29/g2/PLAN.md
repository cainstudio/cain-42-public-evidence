# Plan: is CAIN-PS-G2 better than greedy?
**G2 is the rule "archive, mate best".** The parent is drawn at random from the best formulas of each kind (the grid of size and behaviour), as in G1. The second formula, from which a part can be taken, is always the best one found so far; in G1 it was random too. That is the only difference.

**How it was chosen:** 18 rules on 30 development tasks (seeds from 140,000,000), lowest mean waste. Development showed -0.74 points against greedy and -0.27 against G1 (interval of the latter includes zero). As the best of 18, **these gains are too large on average**. They are no evidence.

## Tests
- **Main (Holm over two):** G2 against greedy; G2 against G1. 560 tasks each.
- **Secondary (own Holm family of nine), 150 tasks each except the last:** G2 against OpenEvolve (default; same features), DGM (as published; rescaled), a one-island form of ShinkaEvolve's weighted rule, a lineage rule inspired by HGM (it chooses among cell champions only), the meta-selector, fresh random formulas; greedy against G1 on 560 tasks.
- **Measure:** points of waste above the lower bound on 20 hidden instances of 2,000 items, mean of two worlds. The task is the unit; all arms see the same tasks.
- **Budget:** 1,000 measured candidates per search in every arm.
- **Seeds:** tasks from 200,000,000, hidden instances from 210,000,000, clear of all earlier ranges.
- **Smallest useful gain:** 0.15 points, set before any development score was seen. Spread in development 1.12 points against greedy: 530 tasks give 80% power at 0.025; 560 are used.

## Verdicts
Wilcoxon signed-rank on task means, corrected p below 0.05, and the 95% bootstrap interval:
- **WIN:** interval below zero. The word never stands alone. It always carries one of three: **useful size shown** (interval wholly below -0.15), **smaller than useful** (wholly above -0.15), **useful size not shown** (neither). **MIXED:** the same, but one world is clearly worse. **LOSS:** interval above zero.
- **NO USEFUL GAIN:** none of these, and the interval excludes a gain of 0.15. **INCONCLUSIVE:** it does not.

## Rules of the run
- Fixed size. No look at any score before the last row, no added tasks, no left-out rows.
- Only the frozen files run, in a closed room without network, at most 6 GB. Every start is logged; after a crash only half a last line is dropped.
- A program error stops the run and is reported; a changed program needs a new plan and new seeds.
- Afterwards `recheck.py` calculates every score again and repeats 10 searches of every arm; a second session checks the rows with its own program.
- **A loss or a tie is published like a win.**

## Known before the start
- While the programs were tried out on a copy, one greedy search ran on task 0 of the real seeds. Nobody looked at its score, and the copy is not used.
- A win would be a win for this mixture of archive and best formula, not proof that lineage credit or meta-selection helps.

**Limits:** one task family, chosen by CAIN; parent rules, not whole systems; DGM's and ShinkaEvolve's formulas are written again; our own check, not an outside replication.
