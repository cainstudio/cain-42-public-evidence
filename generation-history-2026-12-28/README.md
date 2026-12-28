# 3,584 generations of CAIN-42, counted and checked

**FIRME AI Corporation, 28 December 2026.** This is the finished history of the engine's hundreds of generations: every generation we could identify, its parent, its fingerprint, and whether it brought anything.

- **The generations are real:** 3,472 are linked by fingerprint without a gap, and 2,704 of them also stand in campaign ledgers that start from a signed approval.
- **The engine finds improvements:** 477 of 3,024 scored generations raised the score on tasks that were never used for a decision. In 111 of them, a lineage that had already improved improved again.
- **It does not compound.** After its first improvement, a lineage finds the next one far less often (Stage 13: 48% per generation before, 5% after), and later gains are about a third as large. Knowledge inherited from earlier lineages brought no measurable advantage.

Recursive self-improvement: EXPERIMENTAL. Second-order improvement: NOT ESTABLISHED. AGI: NOT ESTABLISHED. Independent external replications: 0.

## Check it yourself
Python 3.8 or newer, nothing to install, no network, about ten seconds:

    python3 -I verify_generations.py
    python3 -B test_verify_generations.py      # 21 attacks, the untouched package, one known limit

## What was counted
A generation counts only if it has its own fingerprint and a known parent. File names, folders and repeated runs do not count.

| | Generations |
|---|---:|
| **Different generations** | **3,584** |
| linked by fingerprint, in 460 lineages (Stages 11 to 14) | 3,472 |
| main line G0 to G15, linked by name; G0 to G10 were rebuilt byte for byte on 28 December 2026 | 16 |
| only a fingerprint in the ledger, record not kept (old LEGACY control, Stage 12) | 96 |
| *Not counted:* repeats that gave the same record | 320 |

These numbers do not add up to one success figure. Most generations belong to control arms: only 744 of the 3,024 scored ones are from the complete system. The longest linked lineage has 8 generations, the main line 16.

| Evidence | Generations |
|---|---:|
| **A, complete:** linked, in the ledger of a signed campaign approval, scored on held-out tasks, code fixed before the start (Stage 13) | 1,792 |
| **B, one part is missing:** no approval or ledger (Stage 11, Stage 14, main line), no held-out score (Stage 14), or files changed at the start (Stage 12) | 1,696 |
| **G, not checkable** | 96 |

| Outcome of the 3,024 scored generations | All arms | Complete system |
|---|---:|---:|
| tried and rejected | 2,518 | 625 |
| first improvement of its lineage | 366 | 88 |
| **improved again after inheriting an improvement** | 111 | 26 |
| adopted, but not better on held-out tasks | 29 | 5 |

"Improved" means that the search accepted the program on its own test tasks **and** its mean on held-out tasks is higher than its parent's. It is not a separate significance test for each generation.

Main line: G1, G10, G12 and G15 beat their parent on the same tasks; **G13 and G14 were worse**; the others kept the same program.

## Does it compound?
| Stage 13, 224 lineages of 8 generations | Before the first improvement | After it |
|---|---|---|
| Chance of an improvement per generation | 0.476 [0.416, 0.546] | **0.054 [0.043, 0.066]** |
| Mean size of the gain | +0.074 [0.069, 0.079] | +0.021 [0.017, 0.025] |

The mean held-out score of the complete system: 0.772 at the start, 0.843 after one generation, 0.858 after eight. That is a jump and a plateau. Stages 11 and 12 show the same shape. Part of the fall is expected, because easy gains are found first; either way it is the opposite of compounding.

Complete system minus control, equal compute, final held-out score:

| Control | Difference [95%] | Pairs |
|---|---|---:|
| Stage 11, random proposals | +0.023 [+0.002, +0.047] | 8 |
| Stage 12, random proposals | +0.022 [+0.005, +0.039] | 12 |
| Stage 12, nothing inherited, frozen process | +0.014 [+0.002, +0.027] | 12 |
| Stage 12, knowledge from random lineages | -0.003 [-0.007, +0.002] | 12 |
| **Stage 13, nothing inherited, frozen process** | **+0.001 [-0.004, +0.005]** | 32 |
| Stage 13, nothing inherited, adaptive process | +0.001 [-0.004, +0.006] | 32 |
| Stage 13, scrambled knowledge | +0.004 [-0.002, +0.011] | 32 |

The advantage of inheritance seen in Stage 12 did not return in the larger Stage 13.

**Verdicts of the plans that were fixed before the runs:** Stage 11: better than the best fixed method and than random proposals; not shown against the older engine. Stage 12: better than the best fixed method; most other hypotheses, random proposals included, not supported after correction. Stage 13: inheritance does not raise the number of improvement cycles (difference 0.0, p = 0.54), 3 of 9 criteria met. The tables above were calculated on 28 December 2026 without a plan and are not corrected for the number of comparisons.

## Limits
- **One company planned, ran and checked all of this.** Nobody outside has repeated it.
- The complete records contain the invented programs and stay private, like the engine. So you can check the links, the ledgers and the arithmetic, **not** that a fingerprint belongs to its content. We can open single records for an auditor, who can then compare the fingerprint.
- **Only the approval of each campaign is signed, not each entry.** The entries are chained to it, so a single change is found. Someone who rewrites the whole chain, tables included, is not found by this check; compare with the commit of this repository. The signing key was on the machine that ran the campaigns, so it is no outside approval, and one approval covered a whole campaign, not each generation.
- All tasks are synthetic decision problems made by CAIN. A higher score is not "more intelligence" in general.
- Stage 13 was interrupted for 19 minutes and resumed from its records. Up to 9,888 test runs of unfinished generations were lost and are in no ledger.
- Stage 13's own check of its acceptance rule failed: 8.5% false acceptances where 5% was allowed. Some improvements may be luck.
- Older experiments (the E series and Stage 20) also hold generation records. Most name no parent that can be found, so they are not counted here.

## Files
| File | Content |
|---|---|
| `data/generations.csv` | every generation: parent's and own fingerprint, compute, adopted or not |
| `data/held_out_scores.csv` | held-out scores of every program |
| `data/stage12_*`, `data/stage13_*` | signed approval, public key and complete ledger |
| `data/main_line.csv` | G0 to G15 |
| `data/repeats.csv` | 384 generations of Stage 13 run again in Stage 14, all with the same fingerprint |
| `results/summary.json` | output of the check |
