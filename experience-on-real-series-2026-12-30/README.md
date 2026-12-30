# Five small tests of experience and group work on real data: mostly no gain
30 December 2026 (counted on 29 and 30 December). Exploratory internal tests on old public data, so these are **not forecasts of the future**.

**Experience from another data set helped in 26 of 42 cases and did harm in the other 16, by up to 19%. Learning from the own past was better. A group of methods was not shown to beat one good method, and no rule for choosing the next skill beat equal shares beyond doubt.**
**Known methods, no AI model in the loop. The programs were built by an AI coding agent. First-order learning at most; this is not self-improvement and not general intelligence.**

Tests 1 to 4 use seven usual forecasting methods on real series from seven public data sets, the same as in [the forecast mixtures](../forecast-mixtures-2026-12-30), where learning from several other sets is reported. The unit is the data set. Square brackets are 95% intervals. For errors, minus is better.

## 1. Experience from one other data set
Weights for the seven methods are learned on one set and used on another. Rival: equal weights.

| Rule | Change of the error | Worst set |
|---|---|---|
| one teacher by chance (mean of six) | +0.2% [-2.5, +2.8] | +4.3% |
| the most similar teacher | +2.4% [-5.0, +9.8] | **+19.2%** |
| the teacher that did best on the new set's own past, or none | -5.8% [-12.2, +0.7] | +0.1% |
| **no teacher: learn on the own past** | **-7.4% [-12.7, -2.1]** | -2.2% |

- **Similar by our measure did not mean helpful.** The most similar teacher did worst in this table, but with seven sets the interval is wide.
- **A trial on the own past noticed 15 of the 16 harmful cases,** but also refused 11 of the 26 helpful ones.
- **One case is on the edge.** A second count that learned the weights in another, exact way found 25 helpful and 17 harmful cases, the worst at +20.5%. The trial noticed 16 of the 17 and refused 10 of the 25.
- Equal weights are a weak rival, because they include poor methods. So -7.4% is not a gain over a strong method.

## 2. A group of methods against one method
| All seven with learned weights, against | Change of the error |
|---|---|
| the best single method, chosen beforehand on the other sets | -8.5% [-14.5, -2.5], better in 7 of 7 |
| always "smoothing with trend" | **-1.1% [-9.7, +7.4]**, better in 5 of 7 |

**We first reported only the first line as a gain.** A second AI session pointed out that the choice made beforehand was poor for one set. Against the plain rule in the second line, which was picked after seeing the results, no advantage is shown. Nothing here is a new ability of the group.

**Copies look like agreement.** With 20 copies of one method among the voters, a range meant to hold 80% of the outcomes held 66%. With one vote for each source it held 81%.

## 3. Can a poor forecast be told beforehand?
Partly, but the simplest sign does nearly as well. Five signs together beat "the same doubt for every forecast" by 12.6% [-24.4, -0.7]. Against the mean past error of the same series alone: **-1.6% [-7.3, +4.2], no gain shown.**

## 4. Repairing bad last values
Faults were **planted** in 193 series from four sets; three sets were too short. Mean scaled error:

| Fault | Nothing done | Repaired, unless several in a row |
|---|---|---|
| **none** | **1.144** | **1.196, worse** |
| one wild value | 3.245 | 1.527 |
| wrong unit (times 10) | 41.439 | 1.332 |
| stuck at one value | 7.589 | 1.582 |
| missing, written as 0 | 6.633 | 1.642 |
| **a true lasting shift** | **2.061** | **2.276, worse** |

Repair pays only where such faults really occur, and we do not know how often they do. The planted faults are large, and a strong rival (a usual change detector) is missing.

## 5. Which skill to practise next?
Eight yes/no questions about real handwritten digits share one budget of examples; one of them cannot be learned. 40 random sets of skills, points of correct answers against equal shares (plus is better):

| Rule | 640 examples | 1,600 | 3,200 |
|---|---|---|---|
| weakest skill first | -2.02 | -4.62 | **-5.64** |
| weakest, unless stuck | -0.98 | -1.55 | -2.67 |
| where progress was seen | -1.10 | -2.42 | -1.90 |
| weakest, unless stuck, with free checks | +0.19 [-0.01, +0.38] | +0.11 [-0.09, +0.32] | -1.00 |
| limit: everything known afterwards | +2.20 | +1.93 | +1.58 |

**No rule beat equal shares beyond doubt.** Practising the weakest skill wastes the budget on what cannot be learned. All rules are in [check.txt](check.txt).

## Limits
- Exploratory: rules and rivals were not fixed in public beforehand, and many comparisons were made without a correction for their number.
- Seven data sets are few, and they also taught each other. An interval that includes zero does not prove that there is no effect.
- Half of all series, and the test file of the digits, were set aside and not used here.
- The 40 sets of skills share the same pictures, so they are not independent, and the true intervals in test 5 are wider.
- Skills that build on each other, other learners and other data could give other answers.
- Known ideas: stacking, learning from other series (Montero-Manso and others 2020), curriculum learning. Nothing here is claimed as new.
- **Second count:** another AI session counted from the forecasts in `raw/` with a program of its own, which learns the weights in another way. It got -7.5% for the own past (here -7.4), -8.8% and -1.5% for the group (here -8.5 and -1.1), and the same two numbers for the warning. Every conclusion was the same. **It did not count** the most similar teacher, the copies, test 4 and test 5. That session had also corrected our first report on the group. All sessions run on AI models of the same family, so these are internal checks.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
- `python3 -I check.py` counts these numbers again from the rows (Python 3 only, a few seconds).
- `python3 group.py`, `python3 transfer.py` and `python3 warning.py` make the rows of tests 1 to 3 again from the forecasts in `raw/` (numpy; scipy for the last).
- `python3 bad_values.py` needs the original archives in a folder `data/`, named as in [raw/ARCHIVES.sha256](raw/ARCHIVES.sha256). With them, `python3 room.py` followed by names of sets makes the forecasts again; for three of the seven sets we repeated this and got identical numbers.
- `python3 skills.py optdigits.tra 40` makes the rows of test 5 again. The file of digits is not included.

**Data:** the files in `raw/` and the rows are adapted from the Monash Time Series Forecasting Repository (Godahewa and others 2021), CC BY 4.0, Zenodo records [4656096](https://zenodo.org/record/4656096), [4656014](https://zenodo.org/record/4656014), [4654833](https://zenodo.org/record/4654833), [4656125](https://zenodo.org/record/4656125), [4656135](https://zenodo.org/record/4656135), [4656141](https://zenodo.org/record/4656141), [4656042](https://zenodo.org/record/4656042); `raw/` stays under CC BY 4.0. Digits: optdigits (Alpaydin and Kaynak), UCI Machine Learning Repository.
