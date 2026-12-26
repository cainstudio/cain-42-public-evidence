# CAIN-42 RSI-X: public evidence

CAIN-42 is an experimental research platform for governed recursive self-improvement, by FIRME AI Corporation.
This repository holds results that anyone can check. The engine source code is private and is not here.

**Status:** recursive self-improvement: EXPERIMENTAL. AGI: NOT ESTABLISHED. Independent scientific replications: 0.

## Check the numbers
Needs Python 3.8 or newer and nothing else:

    python3 -I check.py

It computes the numbers below again from the score tables in `data/`. It checks the arithmetic. It cannot show that the private engine really produced the scores.

## Results
Differences in solution quality, where 1 is the best possible, with 95% intervals. All tasks are synthetic and were made by CAIN.

| Comparison | Known task families | New task families |
|---|---|---|
| Learned search against the original | +0.0186 [+0.0139, +0.0233] | +0.0146 [+0.0104, +0.0187] |
| Learned search against random search | +0.0229 [+0.0183, +0.0276] | +0.0256 [+0.0215, +0.0298] |
| Learned search against the original with 2x compute | -0.0084 [-0.0131, -0.0037] | -0.0051 [-0.0092, -0.0009] |
| Learned search against the original with 4x compute | -0.0164 [-0.0211, -0.0117] | -0.0179 [-0.0221, -0.0138] |

| Recursion, 16 lineages | |
|---|---|
| Recursive against a fixed improver | +0.0018 [-0.0008, +0.0044], **not shown** |
| Recursive against random proposals | +0.0056 [+0.0025, +0.0087], **not confirmed by the audit's fresh runs** |
| Recursive against the original with 2x compute | -0.0029 [-0.0047, -0.0011] |

- **Shown on these tasks:** with equal compute, the learned search is better than the original.
- **Not shown:** that the improver gets better at improving. Doubling the compute helps more than learning.
- **Unclear:** whether the first engine's stored knowledge matters. Here shuffled knowledge did as well (-0.0002 [-0.0082, +0.0078]); a smaller audit run found a difference on the same families.
- These campaigns were exploratory, with 5 and 16 lineages. The intervals are not corrected for the number of comparisons.

## Five-generation pilot (26 December 2026): exploratory, one seed, mixed
A search over five generations, 10 new programs each, on synthetic bandit tasks. Quality on 1,200 new tasks, measured afterwards:

| Start | Generation 1 | Generations 2 and 3 | Generation 4 | Generation 5 |
|---|---|---|---|---|
| 0.497 | 0.579 | no change | **0.660** | 0.616 |

- **Shown for this one search:** it found programs better than the start.
- **Not shown:** steady improvement. Generation 5 replaced a better program by a worse one, because the rule accepted any gain on nine tasks.
- **No sign of a better inventor:** the mean quality of new programs stayed flat (0.578, 0.595, 0.574, 0.586, 0.588), and the best one of all (0.695) came in generation 1 and was passed over.

A comparison of a frozen, an adaptive, a recursive and a random search is prepared and has not run.

## External AI audit, Scan 13 (25 December 2026)
The auditor is Grokbot, an external AI auditor working at CAIN's request. It had access to the code. Its fresh runs are a re-run on CAIN's code and tasks, not an independent scientific replication.

| Certificate | Verdict | Here |
|---|---|---|
| R1 governed loop | QUALIFIED | yes |
| R2 learned search and recursion | QUALIFIED | yes |
| R3 approval check | QUALIFIED | withheld: describes private code and ways around the check |
| R4 draft standard and receipt verifier | QUALIFIED | withheld for the same reason |
| R5 public claims and overall opinion | QUALIFIED | yes |

What R3 and R4 found, in short: every refusal the auditor tested held. Four ways around the check worked: replacing it inside the same process, an old frozen copy of the engine, an edited copy, and a version without the check. The receipt verifier missed 2 of 12 tamper cases.

SHA-256 of the withheld texts:

    R3  70f4e0afd7f74781eae58c2267de1fd88d9a3bff962c7e19e9501cd7a099ac29
    R4  84fd5c5aeae54533b815c319b17b689caa218655e0e63831734396f912048eee

Check a signature:

    cd audit-scan-13
    base64 -d ATTESTATION_R2_META_LEARNING_PR12.txt.sig > r2.sig
    openssl pkeyutl -verify -pubin -inkey auditor_ed25519_public.pem -rawin -in ATTESTATION_R2_META_LEARNING_PR12.txt -sigfile r2.sig

CAIN checked the signatures of R1 to R5 on 26 December 2026: all five are valid for this key. Our copies of the auditor's longer report and correction register do not match their signature files, so they are not included.
The certificates name repositories, pull requests and files that were public on the day of the audit and are private now.

## Certification, Scan 12 (25 December 2026)
Reproducibility: CERTIFIED. Evidence and release integrity, library security, and the overall release: NOT CERTIFIED.
This covers only the commits audited then, not this repository.

## Tables
| File | Content |
|---|---|
| `data/learned_search.csv` | 225 task variants, score of every method |
| `data/recursion.csv` | 1,440 task variants in 16 lineages, score of every arm's last generation |
| `data/first_engine.csv` | 180 task pairs, first engine |
| `data/five_generation_pilot.csv` | start and all 50 programs of the pilot: scores and decisions |

The scores of the first three tables come from a repeat run in December 2026 that gave the same values as the first run.

## Use
Copyright FIRME AI Corporation. All rights reserved. You may download these files and run the check to verify the results.
No licence to any CAIN-42 source code or method is granted.
