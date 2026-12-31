# Independence
**Genuine outside submissions: 0. Class E: not reached. All submissions in the tests are invented.**

| Level | Means |
|---|---|
| I0 | not established: evidence against it, or not even declared completely |
| I1 | declared, nothing corroborated |
| I2 | evidence was reviewed, something is still open |
| I3 | corroborated by a reviewer on all 11 topics, within the documents that were looked at |

Only I3 allows Class E. Different names or employers never lead beyond I1.

**Topics:** affiliation, relationship to team, ownership, infrastructure, execution environment, credentials, source ancestry, access to original, collaboration, conflicts, provenance. For each, the evidence verifier signs what kind of evidence there is (`self_declaration`, `documentary_evidence`, `technical_evidence`, `independent_corroboration`), what was found (`clear`, `concern`, `unresolved`) and the digest of the document. Evidence that is not in the package or in `review/documents` counts as a declaration.

**Conflicts of interest** of replicator and reviewers are collected in `conflicts.json` of every report.

**The registry** (`registry.json`) holds names, keys and machines of the original team. It now has the public names and the key of the auditor of Scan 23. Machines and the team's own keys are **not registered yet**: until they are, I03 and I06 see little.

**Common source text.** I05 compares runs of 12 tokens, with names, numbers and texts ignored, in both directions; limit 20%. Checked against Python's own library: no file is accused. Before the final version two data tables were; runs with fewer than 5 different tokens are ignored since.

| Id | Requirement | How | Settled by | What it cannot see |
|---|---|---|---|---|
| I01 | The replicator declares control, payment, help, ties and access to our programs | attestation | program | a declaration is not evidence |
| I02 | The replicator is not controlled by CAIN or FIRME AI | attestation | program | a declaration is not evidence |
| I03 | The signing key does not belong to the original team, to an auditor we commissioned, or to a different earlier submitter | registry | program | only keys in the registry |
| I04 | Replicator, contact and affiliation are not in the register of the original team | normalised names | program | a false name is not seen |
| I05 | The program does not share its text with our programs | 12-token runs without names and numbers | program | a translation into another language or a thorough rewrite is not seen |
| I06 | No trace of our machines, accounts or folders in logs and environment | markers and registered machine hashes | program | only known traces |
| I07 | The results are not our published rows | row by row | program | - |
| I08 | Payment, help, ties and access that were declared are described | attestation | program | - |
| I09 | Independence was corroborated by a reviewer, on all eleven topics (level I3) | signed review record | evidence_verifier | a corroborated statement can still be wrong |

| Attack | State | Caught by |
|---|---|---|
| our program, unchanged | REJECTED | I05 |
| our program, variables renamed | REJECTED | I05 |
| our program inside a lot of other code | REJECTED | I05 |
| our results as their own, shuffled | REJECTED | I07 |
| affiliation: CAIN Studio | REJECTED | I04 |
| founder as replicator | REJECTED | I04, E05 |
| key of the original team | REJECTED | I03 |
| key of the commissioned auditor | REJECTED | I03, E04 |
| key of another submitter | REJECTED | I03 |
| machine of the original team | REJECTED | I06 |
| our folders in the log | REJECTED | I06 |
| controlled by CAIN | REJECTED | I02 |
| paid, payer not named | REJECTED | I08 |
| tie not declared at all | INCOMPLETE | A03, I01 |

Tests (`tests/test_all.py`): `Ancestry.test_foreign_code_is_not_accused`, `Reviewers.test_attacks_on_the_review`.
