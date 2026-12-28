# FIRME AI RSI 2027: where we stand

Fifteen measures, each on its own. **There is no total and no ranking**, because the numbers measure different things and others do not report them in the same way. State: 28 December 2026.

| # | Measure | Value | Status | Evidence | Main limit |
|---:|---|---|---|---|---|
| 1 | Generations with complete evidence (linked, in an approved campaign's ledger, held-out score, code fixed first) | 1,792 of 3,584 | REPRODUCIBLE | [history](generation-history-2026-12-28) | contents of the records are private |
| 2 | Longest continuous lineage | 8 linked by fingerprint; 16 on the main line, linked by name | REPRODUCIBLE | [history](generation-history-2026-12-28) | short |
| 3 | Generations that improved on held-out tasks | 477 of 3,024 scored; 114 of 744 in the complete system | REPRODUCIBLE | [history](generation-history-2026-12-28) | includes control arms; not tested one by one |
| 4 | Improved again after inheriting an improvement | 111; 26 in the complete system | REPRODUCIBLE | [history](generation-history-2026-12-28) | later gains are much smaller |
| 5 | First-order improvement | +0.0186 [+0.0139, +0.0233] for the learned search at equal compute | PARTIAL | [score tables](data) | own synthetic tasks; doubling the compute helps more |
| 6 | Second-order improvement | recursive minus fixed improver +0.0018 [-0.0008, +0.0044] | NOT ESTABLISHED | [score tables](data) | 16 lineages |
| 7 | Improvement that compounds over generations | chance of another improvement falls from 0.476 to 0.054 | NOT ESTABLISHED, evidence against | [history](generation-history-2026-12-28) | one engine, two kinds of task |
| 8 | New tasks of new families | +0.0146 [+0.0104, +0.0187] | PARTIAL | [score tables](data) | made by us |
| 9 | Transfer of stored knowledge to an unseen family | -0.0141 [-0.0257, -0.0025] | NOT ESTABLISHED, negative | [score tables](data) | first engine |
| 10 | Against twice the compute | -0.0084 [-0.0131, -0.0037] | NOT ESTABLISHED, negative | [score tables](data) | exploratory |
| 11 | Generations inside an approved campaign | 2,704 match the ledger of their signed campaign approval | PARTIAL | [history](generation-history-2026-12-28) | one approval per campaign; entries chained, not signed; key on the same machine; the current engine is not public |
| 12 | Attacks on the public check of generations | all 21 found | LOCALLY TESTED | [tests](generation-history-2026-12-28/test_verify_generations.py) | our own attacks; tests the records, not the engine |
| 13 | Checks by someone outside | an AI auditor ran Scan 13: QUALIFIED | PARTIAL | [Scan 13](audit-scan-13) | worked at our request |
| 14 | External replications | **0** | NOT ESTABLISHED | | the most important gap |
| 15 | Packages that anyone can check from public files | see the [registry](REGISTRY.md) | REPRODUCIBLE | [registry](REGISTRY.md) | shows that the numbers follow from the files, not that they are true |

No outside benchmark: CAIN-42 has no valid result on one yet.

**Status words.** IMPLEMENTED: the code exists. LOCALLY TESTED: our tests pass. REPRODUCIBLE: anyone can recalculate it from public files. INDEPENDENTLY VERIFIED: someone outside checked it. EXTERNALLY REPLICATED: someone outside ran it again. PARTIAL: part of it is missing. NOT ESTABLISHED: not shown. Publishing something on GitHub does not raise its status.
