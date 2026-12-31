# Submission intake
**Genuine outside submissions: 0. Class E: not reached. All submissions in the tests are invented.**

## The package
A folder, zip or tar with exactly these files, and the folders `program/`, `logs/`, `documents/`:
| File | Content |
|---|---|
| `ATTESTATION.json`, `.sig` | template of the kit, filled in; Ed25519 signature over the file, 64 bytes or base64 |
| `PLAN.md` | template of the kit |
| `plan.json` | the same for programs: `study`, `replication_id`, `spec_sha256`, `protocol_sha256`, `params`, `lines` (list of `line`, `seed`), `tests`, `correction`, `program_sha256`, `published_utc`, `differences` |
| `environment.json` | `os`, `arch`, `language`, `hardware`, `machine_id_sha256` (digest of the machine id, not the id) |
| `run.jsonl` | one object per attempt: `line`, `seed`, `start_utc`, `end_utc`, `exit`, and `note` if it failed |
| `chain.jsonl` | evidence chain, see the integrity standard |
| `results.csv` | `line,arm,cycle,world,waste_percent`, at least 6 decimals |
| `analysis.json` | `tests`, `correction`, `results` (F1 to F5 with `mean`, `median`, `p_holm`), `result` |
| `SHA256SUMS` | every file except itself, the attestation and the signature |

Fixed texts: `tests` = `wilcoxon signed-rank, two-sided`, `correction` = `holm over F1 to F5`. `params` = `{"budget": {"no_feedback": 1000, "programs": 990, "results_ignored": 990, "strategy": 1000}, "home_cycles": 8, "foreign_cycles": 2, "training": [4, 1000], "check": [20, 1000], "hidden": [20, 2000], "max_nodes": 32, "memory_given": 5}`

**Identifier:** `CE-` and the first 32 digits of the SHA-256 over all names and digests. Folder, zip and tar give the same one.

## States
- **RECEIVED** can become: INCOMPLETE, REJECTED, STRUCTURALLY_VALID
- **STRUCTURALLY_VALID** can become: INCOMPLETE, REJECTED, UNDER_REVIEW
- **UNDER_REVIEW** can become: INCOMPLETE, REJECTED, VERIFIED
- **VERIFIED** can become: QUALIFIED, REJECTED
- **INCOMPLETE** can become: nothing, a new package is a new submission
- **REJECTED** can become: nothing, a new package is a new submission
- **QUALIFIED** can become: nothing, a new package is a new submission

STRUCTURALLY_VALID says only that the files can be read. No state can be skipped (`Decision.test_states_cannot_be_skipped`).

## Requirements
| Id | Requirement | How | Settled by | What it cannot see |
|---|---|---|---|---|
| A01 | The package opens safely: no links, no paths out of the folder, within the size limits | opened file by file, never extracted blindly | program | - |
| A02 | All mandatory files are there | fixed list | program | - |
| A03 | The attestation has every field of the kit template (schema v2) and none is empty or a placeholder | field by field | program | not whether the statements are true |
| A04 | The study identifier is the frozen one, everywhere | comparison | program | - |
| A05 | plan.json and environment.json have their mandatory fields | field by field | program | - |
| A06 | run.jsonl, chain.jsonl, results.csv, analysis.json and SHA256SUMS can be read strictly | strict parsers: no double keys, no NaN | program | - |
| A07 | There are no unexpected files | fixed list and three folders | program | - |
| A08 | The program is there as source text; nothing in the package is a compiled program or a pickled object | file signatures and endings | program | an unusual binary format could be missed |

## Attacks on it
| Attack | State | Caught by |
|---|---|---|
| double key in the attestation | REJECTED | A03 |
| NaN as a number | REJECTED | A06 |
| very deep JSON | REJECTED | A06 |
| attestation is a list | REJECTED | A03 |
| wrong types everywhere | REJECTED | A05 |
| name left empty | INCOMPLETE | A03 |
| template text not replaced | INCOMPLETE | A03 |
| unknown study | REJECTED | A04 |
| older specification | REJECTED | R01 |
| program is not the planned one | REJECTED | R08 |
| unexpected file | REJECTED | A07 |
| compiled program | REJECTED | A08 |
| pickled object | REJECTED | A08 |
| says own program, but saw ours | REJECTED | R07 |
| says CONTRADICTED although the rule gives REPLICATED | REJECTED | S09 |
| attestation names another plan | REJECTED | E03 |
| path out of the folder (tar) | REJECTED | A01 |
| absolute path (tar) | REJECTED | A01 |
| symbolic link (tar) | REJECTED | A01 |
| hard link (tar) | REJECTED | A01 |
| device file (tar) | REJECTED | A01 |
| same name, other case (tar) | REJECTED | A01 |
| path out of the folder (zip) | REJECTED | A01 |
| symbolic link (zip) | REJECTED | A01 |
| zip bomb | REJECTED | A01 |
| 6,000 files | REJECTED | A01 |
| damaged archive | REJECTED | A01 |
| symbolic link in a folder | REJECTED | A01 |
| named pipe in a folder | REJECTED | A01 |
| command in a file name | UNDER_REVIEW | treated as an ordinary name |
