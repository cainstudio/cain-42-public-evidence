# Submission CE-f8b66a0f46df9ecde442312a19768db4
**A demonstration with invented data. Not a replication.**

**State: REJECTED.** Designation: none. Independence: I1.

| Question | Answer |
|---|---|
| infrastructure ready | yes |
| submission accepted | no |
| replication verified | no |
| independent replication | no |
| scientific qualification | no |

Result by the rule of the protocol: **INCOMPLETE**. This is about the numbers, not about who produced them.

| | Mean [95% interval] | Median | Better : worse | Corrected p | Effect in standard deviations | Smallest effect found 4 times in 5 |
|---|---|---|---|---|---|---|
| F1 | +1.419 [+1.396, +1.442] | +1.415 | 50 : 0 | 3.8e-09 | +17.20 | 0.033 |
| F2 | +1.071 [+1.039, +1.103] | +1.069 | 50 : 0 | 3.8e-09 | +9.17 | 0.046 |
| F3 | +0.362 [+0.302, +0.419] | +0.365 | 46 : 4 | 6e-09 | +1.72 | 0.083 |
| F4 | +0.020 [-0.012, +0.051] | +0.025 | 28 : 22 | 0.18 | +0.17 | 0.046 |
| F5 | +0.913 [+0.835, +0.996] | +0.852 | 50 : 0 | 3.8e-09 | +3.20 | 0.113 |

## What stands in the way (16)
| Id | Requirement | Result | Seen | Needs |
|---|---|---|---|---|
| I09 | Independence was corroborated by a reviewer, on all eleven topics (level I3) | NOT_VERIFIABLE | level I1 | evidence_verifier |
| E01 | Every file has the SHA-256 in the manifest | FAIL | changed: logs/run.log | submission or infrastructure |
| E07 | The chain names the files that are really there | FAIL | analysis.json: other content; logs/ghost.log: not in the package; results.csv: other content | submission or infrastructure |
| E11 | An outside service shows that the plan existed before the first run | NOT_VERIFIABLE | named service: invented service; a program without network cannot look it up | evidence_verifier |
| E12 | The same package is published in a place CAIN does not control | NOT_VERIFIABLE | named place: invented place | evidence_verifier |
| R06 | The four arms of a cycle were scored on the same instances: one whole lower bound explains all four values as whole numbers of bins | FAIL | 0 of 500 groups fit, first misfit ('1', 1) | submission or infrastructure |
| R10 | A reviewer ran the submitted program again on some lines and got the same rows | NOT_VERIFIABLE | the engine never starts submitted programs; needs the rerun of a reviewer | evidence_verifier |
| S01 | At least 60 complete lines | INCOMPLETE | 50 complete lines | submission or infrastructure |
| S03 | Exactly the planned lines: none left out, none added, no early stop | FAIL | planned 60, in the results 50; left out ('0', '17', '23', '3', '40'); not planned () | submission or infrastructure |
| S05 | The numbers in analysis.json and in the signed attestation are those of the raw rows | FAIL | attestation F1: +0.972, rows give +1.419; attestation F2: +0.654, rows give +1.071; attestation F3: +0.351, rows give +0.362; attestation F4: +0.003, rows give +0.020 | submission or infrastructure |
| S07 | The arms do not differ in cycle 1, where they are still the same search | FAIL | programs p=4.54e-08, results_ignored p=0.124, strategy p=0.496 | submission or infrastructure |
| S09 | The result follows from the rule fixed in the protocol | FAIL | rule gives INCOMPLETE; attestation says REPLICATED; analysis says REPLICATED | submission or infrastructure |
| S11 | A statistical reviewer checked the analysis and the limits | NOT_VERIFIABLE | needs a signed record of the statistical_reviewer | statistical_reviewer |
| Q01 | Four different people with four different keys filled the four roles; none is the replicator; CAIN fills at most the administrator | NOT_VERIFIABLE | no review records | submission or infrastructure |
| Q02 | The adjudicator signed a decision for exactly this submission | NOT_VERIFIABLE | no decision | qualification_adjudicator |
| SYNTHETIC | A demonstration can never qualify | FAIL | marked as synthetic | nothing: this cannot be lifted |

## All checks
| Id | Requirement | Result | Seen |
|---|---|---|---|
| A01 | The package opens safely: no links, no paths out of the folder, within the size limits | PASS | 13 files |
| A02 | All mandatory files are there | PASS | all there |
| A03 | The attestation has every field of the kit template (schema v2) and none is empty or a placeholder | PASS | complete |
| A04 | The study identifier is the frozen one, everywhere | PASS | 2 of 2 documents name feedback-study-2026-12-28 |
| A05 | plan.json and environment.json have their mandatory fields | PASS | complete |
| A06 | run.jsonl, chain.jsonl, results.csv, analysis.json and SHA256SUMS can be read strictly | PASS | all readable |
| A07 | There are no unexpected files | PASS | 13 files |
| A08 | The program is there as source text; nothing in the package is a compiled program or a pickled object | PASS | 1 source files |
| I01 | The replicator declares control, payment, help, ties and access to our programs | PASS | all declared |
| I02 | The replicator is not controlled by CAIN or FIRME AI | PASS | controlled: False; own machines: True |
| I03 | The signing key does not belong to the original team, to an auditor we commissioned, or to a different earlier submitter | PASS | not in the register |
| I04 | Replicator, contact and affiliation are not in the register of the original team | PASS | not in the register |
| I05 | The program does not share its text with our programs | PASS | highest share 0.011 in main.py, limit 0.2 |
| I06 | No trace of our machines, accounts or folders in logs and environment | PASS | 3 files searched |
| I07 | The results are not our published rows | PASS | share of rows also in our tables: 0.0030, limit 0.02 |
| I08 | Payment, help, ties and access that were declared are described | PASS | paid: False; help: none; ties: none |
| I09 | Independence was corroborated by a reviewer, on all eleven topics (level I3) | NOT_VERIFIABLE | level I1 |
| E01 | Every file has the SHA-256 in the manifest | FAIL | changed: logs/run.log |
| E02 | Manifest and package name the same files, each once | PASS | same files |
| E03 | The attestation names the SHA-256 of the manifest and of the plan | PASS | manifest fits: True; plan fits: True |
| E04 | The signature over the attestation is valid for the key in it | PASS | valid |
| E05 | The key was obtained outside the package and belongs to the replicator | PASS | obtained via: invented phone call |
| E06 | The evidence chain is unbroken: numbers, order and digests fit | PASS | 6 records |
| E07 | The chain names the files that are really there | FAIL | analysis.json: other content; logs/ghost.log: not in the package; results.csv: other content |
| E08 | The chain has all mandatory events in order | PASS | plan_published > run_started > run_finished > results_written > analysis_written > packaged |
| E09 | All times fit together: plan before run, run before results, results before signature | PASS | in order |
| E10 | No evidence file appears twice under different names | PASS | 0 copies, all inside program/ |
| E11 | An outside service shows that the plan existed before the first run | NOT_VERIFIABLE | named service: invented service; a program without network cannot look it up |
| E12 | The same package is published in a place CAIN does not control | NOT_VERIFIABLE | named place: invented place |
| R01 | The plan names the frozen specification and protocol by digest | PASS | compared |
| R02 | The plan has the frozen parameters | PASS | as frozen |
| R03 | Arms, cycles and worlds are those of the specification | PASS | as specified |
| R04 | Every line has its own seed, planned, used as planned, and none of our published seeds | PASS | 60 seeds |
| R05 | The raw values are written with at least 6 decimals | PASS | 0 of 2000 values with fewer than 6 decimals |
| R06 | The four arms of a cycle were scored on the same instances: one whole lower bound explains all four values as whole numbers of bins | FAIL | 0 of 500 groups fit, first misfit ('1', 1) |
| R07 | Own implementation: declared, and written without having seen our programs | PASS | own: True; saw ours first: False |
| R08 | The program in the package is the one in the plan | PASS | program folder 8b4084d4df62b41fffe7ca0aaa11022064e383eda8d0e387a5c4b8655c4388a4 |
| R09 | The run log has a successful run for every line, and every failure is explained | PASS | 60 good runs, 0 failed; without a good run: (); failed without a note: (); more than one good run: () |
| R10 | A reviewer ran the submitted program again on some lines and got the same rows | NOT_VERIFIABLE | the engine never starts submitted programs; needs the rerun of a reviewer |
| R11 | Differences from the specification are declared, and were in the plan | PASS | plan: none; attestation: none |
| S01 | At least 60 complete lines | INCOMPLETE | 50 complete lines |
| S02 | No row is missing, none is there twice | PASS | 0 missing (), 0 twice () |
| S03 | Exactly the planned lines: none left out, none added, no early stop | FAIL | planned 60, in the results 50; left out ('0', '17', '23', '3', '40'); not planned () |
| S04 | F1 to F5 calculated from the raw rows by two separate programs agree | PASS | the same |
| S05 | The numbers in analysis.json and in the signed attestation are those of the raw rows | FAIL | attestation F1: +0.972, rows give +1.419; attestation F2: +0.654, rows give +1.071; attestation F3: +0.351, rows give +0.362; attestation F4: +0.003, rows give +0.020 |
| S06 | All five questions are reported, with the planned tests and correction | PASS | not reported: (); not planned: (); planned tests: True |
| S07 | The arms do not differ in cycle 1, where they are still the same search | FAIL | programs p=4.54e-08, results_ignored p=0.124, strategy p=0.496 |
| S08 | No line is a copy of another | PASS | 50 different lines |
| S09 | The result follows from the rule fixed in the protocol | FAIL | rule gives INCOMPLETE; attestation says REPLICATED; analysis says REPLICATED |
| S10 | Lines left out or repeated are declared as they are in the log | PASS | log: repeated (); declared: none |
| S11 | A statistical reviewer checked the analysis and the limits | NOT_VERIFIABLE | needs a signed record of the statistical_reviewer |
| X01 | The attack tests of exactly this version of the engine were run and behaved as expected | PASS | report fits this code |
| Q01 | Four different people with four different keys filled the four roles; none is the replicator; CAIN fills at most the administrator | NOT_VERIFIABLE | no review records |
| Q02 | The adjudicator signed a decision for exactly this submission | NOT_VERIFIABLE | no decision |

## Limits
- Digests and signatures show that nothing was changed and who holds a key. They do not show that the experiment took place.
- Statistical significance is not practical importance and not generalisation; F1 to F5 speak about one small search on one kind of task.
- A03: not whether the statements are true
- A08: an unusual binary format could be missed
- I01: a declaration is not evidence
- I02: a declaration is not evidence
- I03: only keys in the registry
- I04: a false name is not seen
- I05: a translation into another language or a thorough rewrite is not seen
- I06: only known traces
- I09: a corroborated statement can still be wrong
- E01: integrity, not truth
- E04: shows who holds the key, not who that is
- E05: as good as the way the key was obtained
- E06: a chain can be built afterwards in one go
- E09: times are statements of the replicator
- R02: whether the program follows them: R10
- R06: a careful forger can invent values that fit
- R07: see I05
- R10: covers only the lines that were run again
- R11: undeclared differences: R10
- S03: lines dropped before the plan was published are not seen
- S04: both were written by CAIN
- S07: one false alarm in about 330 honest studies
- X01: known attacks only
- Q01: two keys can belong to one person
