# When does a program that repairs code repair it correctly? Result

**One well-chosen question raises correct repairs from 80% to 95.5%.** 312 planted bugs in 26 functions of Python's own library; 3 tests per bug; no language model in the program.

| Way to choose among the edits that pass the tests | Correct repairs |
|---|---|
| first that passes, random order | 250 of 312 (80.1%) |
| first that passes, suspicious lines first | 249 (79.8%) |
| vote of all passing edits | 256 (82.1%) |
| one random question | 265 (84.9%) |
| **one chosen question** | **298 (95.5%)** |
| the same question, answer wrong in 2 of 10 cases | 280 (89.7%) |

| Planned test (98.75% interval) | Difference | Result |
|---|---|---|
| T1 share of edits tried, suspicious lines first - random | -12.4 points (-15.7 to -9.1) | yes, less work |
| T2 correct, vote - no vote | +2.2 (-1.0 to +6.1) | **not shown** |
| T3 correct, chosen - random question | +10.6 (+4.2 to +17.6) | yes |
| T4 correct, chosen question to a person who is sometimes wrong - no question | +9.9 (+2.9 to +18.3) | yes |

Forecasts of the AI agent: T1 0.85 yes, T2 0.35 no, T3 0.85 yes, T4 0.7 yes; wrong repairs that pass: 25%, measured 20%.

- **Passing the tests is not the same as correct:** one repair in five passed all tests and was wrong.
- **When to ask:** in 206 of 312 cases the passing edits agreed with each other on 200 new inputs. A question would tell nothing there, and none of the wrong first repairs was among them.
- **Why the vote does not help (Directive 48):** the voters come from the same three tests. Many agreeing wrong edits outvote the right one.
- **A question can also harm (Directive 49):** with wrong answers it helped in 42 cases and spoiled a correct repair in 11.

**Checks:** shares counted again with other code (`second.txt`). The whole exam was run again with a limit on processor time (`steady.txt`): the same edits were chosen in all 312 cases. One verdict changed, for all six ways alike: a busy server had made one correct repair look wrong. The table shows the original run; the repeat gives one more correct repair in each row.

**Limits:** small functions; planted single edits, so a correct single edit always exists; real bugs are harder. **No person took part:** the "person" is the original function. Known before: patches that pass and are wrong ([Smith and others 2015](https://www.cs.washington.edu/homes/brun/pubs/pubs/Smith15fse.pdf)), choosing the input that separates candidate programs ([Jha and others 2010](https://people.eecs.berkeley.edu/~sseshia/pubs/b2hd-jha-icse10.html)), asking developers about patches ([InPaFer](https://arxiv.org/abs/2004.08746v2)). Nothing here is new to science, and nothing improved itself.
