# Evolved search programs: no significant improvement, and the improver itself was never tested
30 December 2026, Directives 195, 211 and 216. **Made-up tasks, no language model, internal checks only. Not recursive self-improvement, not AGI.**

**In short**
- A planned test let programs improve search programs for three generations. The results were **not significantly better than the start**.
- No line ever built one accepted step on another. So nothing could add up over generations.
- The system changed its own way of improving 32 times, **at random and without checking whether the new way was better**. The test therefore says nothing for or against second-order improvement.
- The check that accepts new programs was too weak: a real gain of 0.015 would have been accepted about 1 time in 5.

## What was done
A search program gets 20 tries to find a good point in a small puzzle; its score is between 0 and 1. Starting from one program, each of 16 lines (seeds) made 10 changed programs per generation. A change was accepted if it gained at least 0.008 on 30 practice tasks and the 95% interval was above 0. At the end all were scored on 30 other tasks.

| Way of making changes | Result against the start (95% interval) | Corrected p | Accepted, of 480 | Lines with 0 / 1 / 2 accepted steps |
|---|---|---|---|---|
| settings only | +0.0026 (-0.0021 to +0.0072) | 1.00 | 8 | 9 / 7 / **0** |
| random new structure | +0.0071 (-0.0035 to +0.0177) | 1.00 | 5 | 13 / 3 / **0** |
| directed by fixed rules from its records | +0.0028 (-0.0032 to +0.0088) | 1.00 | 2 | 15 / 1 / **0** |

Each way used the same 933,120 tries. The directed way was not better than random structure: -0.0043 (-0.0120 to +0.0034).

## Found in the audit afterwards
These points were not planned and are described, not tested.

- **A weak acceptance check.** Chance that a real gain of 0.015 is accepted: 21% with 30 tasks, 51% with 120, 80% with 300.
- **Some accepted steps were probably luck.** 3 of the 14 accepted programs were also scored with other random numbers, 32 times. They gained 0.0085, 0.0346 and 0.0471 where they were accepted, and -0.0004, -0.0107 and +0.0001 elsewhere. Three programs are too few for a conclusion.
- **Hand-written programs.** Of five, compared with the start on 480 other tasks, one looked better: +0.0146 (0.0026 to 0.0266). Corrected for five comparisons p = 0.051. It needs 43 times the processor time, most of its gain comes from one of four kinds of task, and no system found it.

## Limits
- The result does not show that improvement is impossible here: good changes may have been thrown away.
- The three ways share the same 16 seeds and tasks. The 11 lines with an accepted step come from only 7 seeds.
- The 30 final tasks were the same for every seed and were made by a fixed program in the same process. They cannot be used for a later test.
- The plan was fixed before the run by our own file times only; it was not public. Its SHA-256 is `13add4ef4a5843d17ef66a5ad0dfd72227b91999970b6f7bf3643e15f3a5a285`.
- One of our own records gives 127 failed steps instead of 133. The table here has all rows.
- The program that made these rows is not public. The check covers the arithmetic, not the run.
- Several AI sessions of one owner counted this, each with its own program, with the same results. That is not an independent replication.

Nobody outside has repeated this test (Class E: open). Second-order improvement: NOT ESTABLISHED. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it
`python3 -I check.py` calculates every number again from the tables; its output is in [check.txt](check.txt).

| File | Holds |
|---|---|
| [candidates.csv](candidates.csv) | all 1,440 changed programs: gain, spread, accepted or refused |
| [final.csv](final.csv) | final score per way, seed and generation, and whether the way of improving was changed |
| [fixed_programs.csv](fixed_programs.csv) | five hand-written programs and the start on 480 tasks |
