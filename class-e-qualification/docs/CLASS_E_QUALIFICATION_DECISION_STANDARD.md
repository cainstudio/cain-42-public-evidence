# Decision
**Genuine outside submissions: 0. Class E: not reached. All submissions in the tests are invented.**

| Rule | Enforced by |
|---|---|
| No complete evidence, no qualification | every requirement must be PASS |
| No verified independence, no claim of an independent replication | I09 needs level I3 |
| No frozen protocol, no valid replication | R01 to R03 |
| No valid statistics, no positive conclusion | S01 to S11 |
| No independent verification, no Class E | Q01, Q02 and the signed records |

QUALIFIED needs PASS for all 54 requirements. `Decision.test_qualified_can_be_reached_and_every_single_gap_blocks_it` shows that the state can be reached, and tries every requirement with FAIL, INCOMPLETE, NOT_VERIFIABLE and missing: 216 cases, all blocked. A package marked as synthetic never qualifies.

Faults of our own infrastructure (S04, X01) block, but do not reject a submission.

**Five separate answers in every decision:** infrastructure ready, submission accepted, replication verified, independent replication, scientific qualification. The result by the rule (REPLICATED, CONTRADICTED, NOT REPLICATED) stands beside them.

A designation reads "Class E for feedback-study-2026-12-28 only".

| Id | Requirement | How | Settled by | What it cannot see |
|---|---|---|---|---|
| X01 | The attack tests of exactly this version of the engine were run and behaved as expected | report bound to the digest of the code | program | known attacks only |
| Q01 | Four different people with four different keys filled the four roles; none is the replicator; CAIN fills at most the administrator | review records, trust store | program | two keys can belong to one person |
| Q02 | The adjudicator signed a decision for exactly this submission | signed review record | qualification_adjudicator | - |

Tests (`tests/test_all.py`): `Decision.test_a_result_against_us_can_qualify`, `Decision.test_attack_report_must_fit`, `Decision.test_qualified_can_be_reached_and_every_single_gap_blocks_it`, `Decision.test_requirements_table`, `Decision.test_states_cannot_be_skipped`, `Decision.test_synthetic_never_qualifies`.
