# Architecture
**Genuine outside submissions: 0. Class E: not reached. All submissions in the tests are invented.**

```
package -> safe.unpack -> checks.intake -> evidence, independence, reproducibility, statistics
                                                          |
trust store (registry.json) + signed review records -> decide.settle -> decide.decide -> reports
```
| Part | File |
|---|---|
| Frozen requirements, limits, states | `classe/frozen.py` |
| Untrusted input: archives, JSON, CSV | `classe/safe.py` |
| Five check engines | `classe/checks.py` |
| Review records, independence level, decision | `classe/decide.py` |
| One run, reports | `classe/pipeline.py` |
| Signatures without extra packages | `classe/ed25519.py` |
| Tools for replicators | `classe/seal.py` |
| Controlled execution, never called by the checks | `classe/execute.py` |
| Command line | `qualify.py` |

54 requirements, all mandatory. 48 are settled by the program, 6 only by people with signed records.

**Four things that are kept apart.** Integrity: nothing was changed (E01 to E03, E06, E07). Authenticity: who holds the key (E04, E05). Provenance: what came from what, and when (E06 to E09, E11). Scientific validity: whether the finding holds (R and S, and only as far as they reach).

**Compatibility.** The kit in `class-e-replication-kit` is unchanged (`D201_BASELINE.txt`). This standard asks for five more files than the kit; a package made with the kit alone is INCOMPLETE and gets a list. Tests (`tests/test_all.py`): `Compatible.test_columns_arms_worlds`, `Compatible.test_frozen_files`, `Compatible.test_kit_as_in_baseline`, `Compatible.test_published_numbers`, `Compatible.test_readiness_numbers`, `Compatible.test_real_rows_are_whole_bins_invented_are_not`.
