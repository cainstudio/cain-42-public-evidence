# Reproducibility
**Genuine outside submissions: 0. Class E: not reached. All submissions in the tests are invented.**

Results: PASS, FAIL, INCOMPLETE, NOT_APPLICABLE, NOT_VERIFIABLE. A check that stops with an error is INCOMPLETE (`Whole.test_an_error_in_a_check_blocks`).

**Limits, fixed before any submission:**
| Limit | Value | Why |
|---|---|---|
| reported against recalculated mean and median | 0.0015 points | three decimals plus rounding |
| rerun of the same program | 1e-06 points | the same program, seed **and kind of machine** must give the same numbers, see below |
| decimals in the raw rows | 6 | needed for R06 |

**R06, whole bins.** Waste comes from counting bins. The four arms of a cycle are scored on the same instances, so one whole number, the lower bound, must turn all four values into whole numbers of bins. It is searched within 400 around 15870 (home), 16010 (foreign_1), 16510 (foreign_2). All 1,200 groups of our two real data sets pass; of 300 random groups none did. It finds numbers that were changed by hand. It does not find numbers invented with this rule in mind.

**A rerun on another kind of machine can differ without anybody doing anything wrong.** We saw it with our own study: see [PLATFORM_NOTES.md](../PLATFORM_NOTES.md). The limit stays as it is. If `compare` finds differences, the verifier repeats the lines on the kind of machine named in `environment.json`; only a difference there counts as FAIL. If no such machine is available, R10 is NOT_VERIFIABLE, not FAIL.

**Whether the program really does what the specification says** is seen only by a reviewer who runs it again (R10): `qualify.py execute` starts it on explicit permission, with limits, never as root; `qualify.py compare` compares the rows.

| Id | Requirement | How | Settled by | What it cannot see |
|---|---|---|---|---|
| R01 | The plan names the frozen specification and protocol by digest | comparison | program | - |
| R02 | The plan has the frozen parameters | comparison | program | whether the program follows them: R10 |
| R03 | Arms, cycles and worlds are those of the specification | every row | program | - |
| R04 | Every line has its own seed, planned, used as planned, and none of our published seeds | plan against run log | program | - |
| R05 | The raw values are written with at least 6 decimals | every row | program | - |
| R06 | The four arms of a cycle were scored on the same instances: one whole lower bound explains all four values as whole numbers of bins | every group of four | program | a careful forger can invent values that fit |
| R07 | Own implementation: declared, and written without having seen our programs | attestation | program | see I05 |
| R08 | The program in the package is the one in the plan | digest of the program folder | program | - |
| R09 | The run log has a successful run for every line, and every failure is explained | plan against log | program | - |
| R10 | A reviewer ran the submitted program again on some lines and got the same rows | signed review record; the engine never starts submitted code | evidence_verifier | covers only the lines that were run again |
| R11 | Differences from the specification are declared, and were in the plan | plan against attestation | program | undeclared differences: R10 |

| Attack | State | Caught by |
|---|---|---|
| twice the budget for one arm | REJECTED | R02 |
| six cycles instead of eight | REJECTED | R02 |
| seeds other than planned | REJECTED | R04 |
| same seed for two lines | REJECTED | R04 |
| our published seeds | REJECTED | R04 |
| difference declared only after the run | REJECTED | R11 |
| another world in the rows | REJECTED | R03 |
| failed run without a word | REJECTED | R09, S10 |

Tests (`tests/test_all.py`): `Execute.test_compare`, `Execute.test_limits`, `Execute.test_needs_permission`, `Execute.test_not_as_root`.
