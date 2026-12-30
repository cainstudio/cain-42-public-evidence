# Workflow
**Genuine outside submissions: 0. Class E: not reached. All submissions in the tests are invented.**

| Step | Who | What |
|---|---|---|
| 1-2 | replicator | read [SPEC.md](../../class-e-replication-kit/SPEC.md) and [the protocol](../../class-e-replication-kit/CLASS_E_PROTOCOL.md) |
| 3 | replicator | write an own program; publish plan and time stamp |
| 4 | replicator | run; add chain events when they happen: `qualify.py record FOLDER run_started 2027-01-31T12:00:00Z` |
| 5-6 | replicator | `qualify.py seal FOLDER`, enter the digest, sign with an own tool |
| 7 | replicator | publish in an own place, tell CAIN in an issue |
| 8 | administrator | `qualify.py check PACKAGE --out REPORT` |
| 9 | evidence verifier | look at identity, ties, time stamp; sign the eleven topics |
| 10 | evidence verifier | run some lines again on a throw-away machine; sign R10 |
| 11 | statistical reviewer | check analysis and limits; sign S11 |
| 12 | adjudicator | read everything; sign QUALIFY or REFUSE with a reason |

**Who may do what.** The original team writes the specification and answers in public; it decides nothing. CAIN may be the administrator. Verifier, statistical reviewer and adjudicator are three people outside CAIN, and none is the replicator (Q01).

**A review record** is `ROLE.json` with `ROLE.json.sig` (base64) in the review folder; documents go into `documents/`. Fields: `submission_id`, `role`, `name`, `public_key` (hex), `conflict_present`, `conflicts`, `date_utc`, `checks` (id to `result`, `statement`, `evidence` digests), for the verifier `independence.topics`, for the adjudicator `decision` and `reason`. Examples: `tests/fixtures.py`, `review()`.

Which checks each role settles: evidence verifier: I09, E11, E12, R10; statistical reviewer: S11; qualification adjudicator: Q02.

**Nobody has been appointed yet.**
