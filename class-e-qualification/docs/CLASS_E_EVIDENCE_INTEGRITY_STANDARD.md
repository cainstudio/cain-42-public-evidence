# Evidence: integrity, authenticity, provenance
**Genuine outside submissions: 0. Class E: not reached. All submissions in the tests are invented.**

**Chain.** One JSON object per line in `chain.jsonl`: `n` (1, 2, ...), `prev` (digest of the record before, 64 zeros at the start), `event`, `replication_id`, `utc`, `artifacts` (file name to SHA-256), `digest` (SHA-256 of the record without `digest`, keys sorted, no spaces). Mandatory events in this order: plan_published, run_started, run_finished, results_written, analysis_written, packaged. `replication_id` is chosen in the plan; the submission identifier is calculated from the finished package and cannot be inside it.

**What holds it together:** signature -> attestation -> SHA256SUMS -> every file, the chain included.

**A chain does not show that the evidence is true.** Its owner can write it in one go afterwards. Only an outside time stamp of the plan (E11) shows that something existed before the run.

**Keys.** A key inside the package proves nothing about its owner. E05 passes only if the reviewers registered it from another source and wrote down which.

| Id | Requirement | How | Settled by | What it cannot see |
|---|---|---|---|---|
| E01 | Every file has the SHA-256 in the manifest | recalculated | program | integrity, not truth |
| E02 | Manifest and package name the same files, each once | comparison | program | - |
| E03 | The attestation names the SHA-256 of the manifest and of the plan | recalculated | program | - |
| E04 | The signature over the attestation is valid for the key in it | Ed25519 | program | shows who holds the key, not who that is |
| E05 | The key was obtained outside the package and belongs to the replicator | trust store kept by the reviewers | program | as good as the way the key was obtained |
| E06 | The evidence chain is unbroken: numbers, order and digests fit | recalculated | program | a chain can be built afterwards in one go |
| E07 | The chain names the files that are really there | recalculated | program | - |
| E08 | The chain has all mandatory events in order | fixed list | program | - |
| E09 | All times fit together: plan before run, run before results, results before signature | comparison | program | times are statements of the replicator |
| E10 | No evidence file appears twice under different names | digests | program | - |
| E11 | An outside service shows that the plan existed before the first run | a reviewer looks it up | evidence_verifier | - |
| E12 | The same package is published in a place CAIN does not control | a reviewer looks it up | evidence_verifier | - |

| Attack | State | Caught by |
|---|---|---|
| one number changed | REJECTED | E01 |
| number changed, manifest made anew | REJECTED | E03, E07 |
| manifest made anew, signed with another key | REJECTED | E04 |
| log removed | REJECTED | E02 |
| raw results removed | INCOMPLETE | A02, E02 |
| file added after sealing | REJECTED | E02 |
| manifest lists a file twice | REJECTED | E02 |
| same evidence under two names | REJECTED | E10 |
| chain: record changed | REJECTED | E06, E08 |
| chain: record removed | REJECTED | E06, E08 |
| chain: last record removed | REJECTED | E08 |
| chain: records in another order | REJECTED | E06 |
| chain: a record twice | REJECTED | E06 |
| chain made anew without the plan | INCOMPLETE | E08 |
| chain made anew, points to a file that does not exist | REJECTED | E07 |
| chain made anew, times backwards | REJECTED | E06 |
| raw results replaced, chain left as it was | REJECTED | E07 |
| chain of another replication | REJECTED | E06 |
| plan dated after the run | REJECTED | E09 |
| signature missing | INCOMPLETE | A02, E04 |

Tests (`tests/test_all.py`): `Damage.test_kit_only_package`, `Damage.test_random_damage`, `Damage.test_rubbish`, `Signatures.test_real_audit_signature`, `Signatures.test_refuses_tricks`, `Signatures.test_rfc8032_vectors`.
