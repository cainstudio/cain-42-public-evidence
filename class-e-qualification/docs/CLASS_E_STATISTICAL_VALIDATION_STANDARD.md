# Statistics
**Genuine outside submissions: 0. Class E: not reached. All submissions in the tests are invented.**

F1 to F5 are calculated again from the raw rows, twice: here and with `check_submission.py` of the kit. Both were written by CAIN; the statistical reviewer (S11) is there for what both have wrong.

**Reported for each question:** number of lines, mean, median, spread, 95% bootstrap interval, lines better and worse, Wilcoxon p, Holm-corrected p, effect in standard deviations, the smallest effect this number of lines finds 4 times in 5, trimmed mean, both halves.

**Five words that do not mean the same.** *Significant:* unlikely by chance. *Important:* large enough to matter; no limit was fixed, so none is claimed. *Reproducible:* the same rows come out again (R10). *Robust:* trimmed mean and halves are shown, not judged. *General:* not tested; one small search, one kind of task.

An unclear result stays NOT REPLICATED. A result against us can qualify like any other (`Decision.test_a_result_against_us_can_qualify`).

| Id | Requirement | How | Settled by | What it cannot see |
|---|---|---|---|---|
| S01 | At least 60 complete lines | counted | program | - |
| S02 | No row is missing, none is there twice | counted | program | - |
| S03 | Exactly the planned lines: none left out, none added, no early stop | plan against rows | program | lines dropped before the plan was published are not seen |
| S04 | F1 to F5 calculated from the raw rows by two separate programs agree | this engine and check_submission.py of the kit | program | both were written by CAIN |
| S05 | The numbers in analysis.json and in the signed attestation are those of the raw rows | recalculated | program | - |
| S06 | All five questions are reported, with the planned tests and correction | analysis.json | program | - |
| S07 | The arms do not differ in cycle 1, where they are still the same search | Wilcoxon test at 0.001 for each arm against no_feedback | program | one false alarm in about 330 honest studies |
| S08 | No line is a copy of another | comparison of all values | program | - |
| S09 | The result follows from the rule fixed in the protocol | rule applied to the recalculated numbers | program | - |
| S10 | Lines left out or repeated are declared as they are in the log | log against attestation | program | - |
| S11 | A statistical reviewer checked the analysis and the limits | signed review record | statistical_reviewer | - |

| Attack | State | Caught by |
|---|---|---|
| ten bad lines left out | REJECTED | S01, S03 |
| ten bad lines left out, plan rewritten, 60 of 70 | UNDER_REVIEW | **not caught** |
| single bad rows left out | REJECTED | S02, E07 |
| 12 lines only | INCOMPLETE | S01 |
| stopped early | REJECTED | S01, S03, R09 |
| lines added after looking | REJECTED | S03 |
| one line used twice | REJECTED | S08 |
| reported means are better than the rows | REJECTED | S05 |
| the signed attestation claims a larger effect | REJECTED | S05 |
| the signed attestation claims more lines | REJECTED | S05 |
| F4 not reported | INCOMPLETE | S06 |
| an extra question added afterwards | REJECTED | S06 |
| other test than planned | REJECTED | S06 |
| correction for five questions left out | REJECTED | S06 |
| arms exchanged in the rows, report left | REJECTED | S05, S09 |
| gain added by hand to one arm | REJECTED | R06 |
| winning arm ahead before it learned anything | REJECTED | S07 |
| values rounded to two decimals | INCOMPLETE | R05 |
| repeated line not declared | REJECTED | S10 |

Tests (`tests/test_all.py`): `Compatible.test_columns_arms_worlds`, `Compatible.test_frozen_files`, `Compatible.test_kit_as_in_baseline`, `Compatible.test_published_numbers`, `Compatible.test_readiness_numbers`, `Compatible.test_real_rows_are_whole_bins_invented_are_not`, `Statistics.test_agrees_with_kit_on_many_data_sets`, `Statistics.test_balance_check_on_real_data`, `Statistics.test_false_positives_of_the_rule`, `Statistics.test_rule`, `Statistics.test_ties_do_not_depend_on_noise`, `Statistics.test_wilcoxon_by_hand`.
