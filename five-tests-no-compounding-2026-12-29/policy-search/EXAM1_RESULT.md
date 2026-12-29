# Exam test 1: result
**CAIN's own exam was too strict: the milder one is better. But no exam at all ended at least as high, and four generations gained no more than one long run.** 96 new chains, 384 runs, equal compute, plan frozen first.

| Arm | Gain over the original policy (95%) | Changes accepted | Of these worse / clearly worse (more than 0.05) |
|---|---|---|---|
| exam 2 (CAIN's old rule) | +0.152 (+0.131 to +0.172) | 106 of 384 | 3 / 0 |
| exam 1 (milder) | +0.182 (+0.163 to +0.200) | 156 of 384 | 12 / 2 |
| raw (accept everything) | +0.207 (+0.186 to +0.227) | 384 of 384 | 124 / 56 |
| flat (one long run, no generations) | +0.187 (+0.168 to +0.205) | | |

| Planned test | Difference | Verdict |
|---|---|---|
| T1 exam 1 - exam 2, 97.5% | +0.030 (+0.015 to +0.046) | **MILDER EXAM BETTER** |
| T2 raw - flat, 95% | +0.020 (-0.006 to +0.046) | **EQUAL WITHIN 0.05** |

- **T1 is one hand-made step in the improvement process,** chosen by the AI agent. CAIN did not improve its own improver. In 49 of 96 chains both exams ended the same.
- **T2: generations did not pay.** Four generations of inheritance were equal for practical purposes to one run with the same compute. There is no compounding: the steps get smaller (0.114, 0.033, 0.030, 0.030 without an exam; slope below 0 in every arm).
- **The exam costs a quarter of the compute and does not earn it back here:** exam 1 - raw -0.025 (-0.051 to +0.001), not planned. What it buys is safety: 2 clearly worse steps instead of 56.

**Checks:** 8 of 8 repeated runs identical, frozen files unchanged, equal compute in all runs, second count with other code.
**Limits:** new tasks, but of the four known kinds; nothing follows for new kinds. The original policy is CAIN's own; no outside tuning method is compared here (outside test 1 does that). Packing scores must not be read (EXAM1_READING.md, point 6).
