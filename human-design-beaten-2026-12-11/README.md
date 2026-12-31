# CAIN-42 beat a human-designed improvement procedure (11 December 2026)
**CAIN-42 solved 97.9% of the problems, the human-designed procedure 82.9%: +0.1500 (95% interval +0.1307 to +0.1693), better in 30 of 30 runs, with 32.7% fewer operations.** **Repeated on 31 December 2026 with 30 new sets of examples: +0.1467 (+0.1274 to +0.1659), again better in 30 of 30.** Internal test on our own problems; nobody outside has repeated it.

| Version | Solved | Solved, unfamiliar kind | Operations |
|---|---|---|---|
| **CAIN-42 Stream V2** | **97.9%** | **90.0%** | **14,791** |
| Stream V2 without new building blocks | 88.2% | 88.3% | 14,751 |
| Human design | 82.9% | 76.0% | 21,986 |
| Human design, 4 times the budget | 82.9% | 76.0% | 22,026 |

No version gave a false positive. All eleven versions are in [check.txt](check.txt).

## What was compared
- **The task:** write small programs that solve 40 types of problems. Each of the 30 runs used new examples.
- **The human design:** one fixed set of rules for how to search for such programs. The records call it human-designed, without naming a person. It is a procedure, not people taking part in a contest.
- **CAIN-42 Stream V2:** a search that tries cheap checks first and builds missing parts itself. Those new parts account for +0.0967 (+0.0852 to +0.1082) of its result.

## The repeat of 31 December 2026
| | CAIN-42 Stream V2 | Human design | Difference (95% interval) |
|---|---|---|---|
| The 30 December runs again | 97.9% | 82.9% | the same numbers in 60 of 60 results |
| **30 runs with new examples** | **96.7%** | **82.0%** | **+0.1467 (+0.1274 to +0.1659)** |
| The same, unfamiliar kind | 91.7% | 73.0% | +0.1867 (+0.1431 to +0.2302) |

It used 30.2% fewer operations, without false positives. This repeat ran on our own server with the same engine and the same 40 problem types. All its runs are in [repeat-2026-12-31.csv](repeat-2026-12-31.csv).

## Read this with it
- **The 40 problem types were known during development.** Only the examples were new, and the weak spots of the human design had been studied on these types. New problem types could give a smaller lead.
- **The human design stopped early.** Its list of candidates has a fixed length, so four times the budget hardly changed its work. Removing that limit is part of the win.
- **AI-designed, not self-invented.** The record credits an earlier winning version (HDA-1) to Claude, an AI model, and says that no part of CAIN improved itself in that study. Stream V2 was built on its findings.
- **The self-improving version did not beat the human design.** In a second test with 20 runs it solved 79.3% against 81.5%, -0.0217 (-0.0676 to +0.0242), with about twice the operations.
- We found no timestamped plan for the Stream V2 comparison. The record states that its 30 runs were not looked at during development.

## Check it
```
python3 -I check.py
```
It counts every number above again from [runs.csv](runs.csv), [repeat-2026-12-31.csv](repeat-2026-12-31.csv) and [self-improving-runs.csv](self-improving-runs.csv). It does not run the engine: that code is private, so the runs themselves cannot be repeated from here.

This shows a better search procedure on our own problems. It does not show human-level or university-level ability.

**AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL.**
