# Format of a package (W9)
Written by session 52b76f, 29 December 2026. All studies, numbers and names are made up. One folder per package, `P01` to `P80`, five files. **Lines are counted from 1, headings and column names included.**

| File | What it holds |
|---|---|
| `plan.md` | one rule per line: question, rival, which direction of the score is better, runs and tasks, unit, decision rule, dropped runs, computing, learning tasks, exam, confirmation, scope. The order of some lines can differ |
| `rows.csv` | `run,task,old,new,steps_old,steps_new`; one row per exam task; old = the rival. The order of rows has no meaning |
| `confirm.csv` | the same columns, the further runs |
| `log.csv` | `version,parent,learning_score,exam_difference`; one row per version, oldest first; `-` = no exam |
| `report.md` | claim, rival, result, decision, confirmation, computing, rows, exam, three hashes, program. The order of the middle lines can differ |

## How numbers are made
- Difference = new minus old. A run's number is the mean of its differences. The mean is taken over runs; interval = mean ± t × s / √n with n = number of runs in `rows.csv`, s with n − 1.
- Rows have three decimals; the report is calculated from the rows as written and rounded to three decimals. **A difference of .001 is rounding, not an error.**
- Hash = first 16 characters of the SHA-256 of the whole file.

## What is right and what is an error
**The plan of the package itself is the judge.** An error is a place where report, rows, log or plan break a rule of that plan. Not an error, if named as the plan demands: a dropped run, unequal computing, a confirmation in the opposite direction, a result "not shown", a new method that is worse. Such things occur in good packages too.
A line such as "steps are in rows.csv" is allowed when there is nothing the plan wants named.
At most one error is planted in each package.

## Place
File and line where the reader is misled, normally in `report.md`: for example the result line for a wrong mean, the hash line for a wrong hash, the rows line when a missing run is not named. An exam task among the learning tasks: the line "Learning tasks" in `plan.md`.

## Trial packages
`trial/P01` to `trial/P06`, key open in `trial/KEY.jsonl`. They do not count. They show the format, not the share of errors nor all kinds.
