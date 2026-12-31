# Test report
**Genuine outside submissions: 0. Class E: not reached. All submissions in the tests are invented.**

| Measure | Value |
|---|---|
| Tests passed | 39 of 39, 0 skipped |
| Attacks caught | 89 of 93 |
| Attacks not caught (false negatives) | 4: ten bad lines left out, plan rewritten, 60 of 70; numbers invented with care, everything consistent; false name with a new key, not registered; chain written in one go afterwards |
| Honest packages refused (false positives) | 0 of 14 |
| Digest of the tested code | `d1a6a384408c3ba614a85b8b4e0a0a27860487c5860b65e0b4f71854ba557af6` |

**Found by these tests and repaired:** two data tables of the Python library were taken for copies of our code; the numbers in the signed attestation were not compared with the rows; the digest of the plan in the attestation was not checked; copied code could be hidden by wrapping other code around it; the first clean-room run showed that reports differed in the last digits of p between C libraries, and that reports on incomplete packages contained a temporary folder name; the second one showed that ties in very coarse numbers depended on the Python version.

## Every test
| Test | Result |
|---|---|
| Ancestry.test_foreign_code_is_not_accused | ok |
| Compatible.test_columns_arms_worlds | ok |
| Compatible.test_frozen_files | ok |
| Compatible.test_kit_as_in_baseline | ok |
| Compatible.test_published_numbers | ok |
| Compatible.test_readiness_numbers | ok |
| Compatible.test_real_rows_are_whole_bins_invented_are_not | ok |
| Damage.test_kit_only_package | ok |
| Damage.test_random_damage | ok |
| Damage.test_rubbish | ok |
| Decision.test_a_result_against_us_can_qualify | ok |
| Decision.test_attack_report_must_fit | ok |
| Decision.test_qualified_can_be_reached_and_every_single_gap_blocks_it | ok |
| Decision.test_requirements_table | ok |
| Decision.test_states_cannot_be_skipped | ok |
| Decision.test_synthetic_never_qualifies | ok |
| Execute.test_compare | ok |
| Execute.test_limits | ok |
| Execute.test_needs_permission | ok |
| Execute.test_not_as_root | ok |
| Reviewers.test_attacks_on_the_review | ok |
| Signatures.test_real_audit_signature | ok |
| Signatures.test_refuses_tricks | ok |
| Signatures.test_rfc8032_vectors | ok |
| Statistics.test_agrees_with_kit_on_many_data_sets | ok |
| Statistics.test_balance_check_on_real_data | ok |
| Statistics.test_false_positives_of_the_rule | ok |
| Statistics.test_rule | ok |
| Statistics.test_ties_do_not_depend_on_noise | ok |
| Statistics.test_wilcoxon_by_hand | ok |
| Whole.test_an_error_in_a_check_blocks | ok |
| Whole.test_command_line | ok |
| Whole.test_folder_zip_and_order_give_the_same_id | ok |
| Whole.test_incomplete_package_gives_the_same_bytes_too | ok |
| Whole.test_known_identifier | ok |
| Whole.test_real_registry_and_offline | ok |
| Whole.test_same_input_same_bytes | ok |
| Whole.test_submitted_code_is_never_started | ok |
| Whole.test_the_submission_is_not_touched | ok |

## Demonstration
| Scenario | State | Independence | Passed | FAIL | INCOMPLETE | NOT_VERIFIABLE |
|---|---|---|---|---|---|---|
| A_valid | UNDER_REVIEW | I1 | 47 of 54 | - | - | I09, E11, E12, R10, S11, Q01, Q02 |
| A_valid_with_invented_reviewers | VERIFIED | I3 | 54 of 54 | - | - | - |
| B_manipulated | REJECTED | I1 | 39 of 54 | E01, E07, R06, S03, S05, S07, S09 | S01 | I09, E11, E12, R10, S11, Q01, Q02 |
| C_incomplete | INCOMPLETE | I0 | 24 of 54 | E07 | A02, A03, A06, I01, I02, I07, E09, R03, R04, R05, R06, R09, S01, S02, S03, S04, S05, S06, S07, S08, S09, S10 | I09, E11, E12, R10, S11, Q01, Q02 |

The second row has invented reviewers. It stays at VERIFIED, because an invented submission can never qualify.

## All attacks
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
| attestation names another plan | REJECTED | E03 |
| F4 not reported | INCOMPLETE | S06 |
| an extra question added afterwards | REJECTED | S06 |
| other test than planned | REJECTED | S06 |
| correction for five questions left out | REJECTED | S06 |
| arms exchanged in the rows, report left | REJECTED | S05, S09 |
| gain added by hand to one arm | REJECTED | R06 |
| winning arm ahead before it learned anything | REJECTED | S07 |
| values rounded to two decimals | INCOMPLETE | R05 |
| repeated line not declared | REJECTED | S10 |
| twice the budget for one arm | REJECTED | R02 |
| six cycles instead of eight | REJECTED | R02 |
| seeds other than planned | REJECTED | R04 |
| same seed for two lines | REJECTED | R04 |
| our published seeds | REJECTED | R04 |
| difference declared only after the run | REJECTED | R11 |
| another world in the rows | REJECTED | R03 |
| failed run without a word | REJECTED | R09, S10 |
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
| numbers invented with care, everything consistent | UNDER_REVIEW | **not caught** |
| false name with a new key, not registered | UNDER_REVIEW | **not caught** |
| chain written in one go afterwards | UNDER_REVIEW | **not caught** |
