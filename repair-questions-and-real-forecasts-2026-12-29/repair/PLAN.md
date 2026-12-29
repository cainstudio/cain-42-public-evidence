# When does a program that repairs code repair it correctly? (Directives 46, 48 and 49), written before the exam

**Gap:** a repair program is usually called successful when the tests pass. Known problem: the fix can pass the tests and still be wrong (work on "plausible" against correct patches). We have not measured it, and CAIN has no repair program.

**Program (no language model):** takes a broken function and 3 tests, tries every single small edit (comparison, arithmetic sign, constant +-1, and/or, negated condition, exchanged variable), keeps those that pass.
**Code it did not write:** functions of Python's own standard library. Four are for the pilot, the others for the exam; the list is in `repair.py`. Each bug is one planted edit of the same kinds that breaks at least one of the 3 tests. Up to 12 bugs per function. So a correct single edit always exists; real bugs are harder.
**Correct** means: same answers as the original on 1,000 other inputs. The program never sees them.

| Arm | Choice among the edits |
|---|---|
| random | first one that passes, random order |
| suspicious lines first | first one that passes, lines used by failing tests first (Ochiai score) |
| vote | all that pass; run them on 200 new inputs without known answers; take the biggest group that agrees |
| one random question | one new input with its right answer, then the first that still passes |
| one chosen question | the same, but the input on which the passing edits disagree most |
| chosen question, person sometimes wrong | the same chosen question, but in 2 of 10 cases the answer is that of another passing edit |


The vote is a small "collective" (Directive 48): the voters are the passing edits, which share the same 3 tests and are therefore not independent. The questions stand for asking a person (Directive 49). **No person takes part; the answers come from the original function.**

**Changed after the first pilot, before the exam:** 8 tests left almost nothing to study (15 of 16 bugs repaired correctly by every simple arm), so the exam uses 3 tests.

**Planned tests** (98.75% intervals, bootstrap over functions, 20,000 draws): T1 share of the edits tried, suspicious first - random, below 0. T2 share correct, vote - suspicious first, above 0. T3 share correct, chosen - random question, above 0. T4 share correct, chosen question to a person who is sometimes wrong - no question, above 0.
**Forecasts of the AI agent:** T1 0.85, T2 0.35, T3 0.85, T4 0.7. Share of wrong fixes that pass all 3 tests (first one that passes): about 25%.
**Known methods:** fault localisation, mutation based repair and asking the most informative question are all published ideas. Nothing here is claimed as new.
**Limits known before:** small functions, planted single edits, tests drawn from my own input makers.
