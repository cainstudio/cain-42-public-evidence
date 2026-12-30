# Joining sound, pictures, a table, a chart and notes: what does each added step bring?
30 December 2026, Directive 104. **Planned exam, run once.** Made-up scenes, ordinary signal processing, known methods, no AI model. The programs were written by an AI coding agent, not by CAIN-42.

**One of the two added abilities was useful over all these made-up scenes, the other only where sources contradict each other. Settings the program found by its own search were not usefully better than settings found by random search.** These are stages of building, not generations. The exam says nothing about recursive self-improvement or understanding.

## The task
Each scene has short pictures, a sound, a table, a chart and written notes about four things. The program answers about 35 questions: what happened when, where, in which order, which value is right. It may answer "unknown". 560 scenes: 14 kinds with 40 each, most with one planted fault. One point for a right answer, minus one for a wrong one.

| Stage | What it adds |
|---|---|
| 1 | sound, table and notes, without the pictures or the chart |
| 2 | joins all sources by name and time |
| 3 | corrects a wrong clock, names contradictions, says "unknown" |
| 4 | looks up a weak trace from one source again in the other |
| 5 | stage 4 with settings the program found by its own search |

## Result
Points per scene, 99% intervals. A gain had to reach 0.5 points to be called useful; that was fixed beforehand. **Two AI sessions counted separately, each with its own program and its own reading of doubtful questions. All five verdicts agree, the points do not.**

| Planned comparison | First count | Second count | Verdict in both |
|---|---|---|---|
| stage 3 against a textbook way of joining | +0.74 (0.47 to 1.01) | +0.61 (0.36 to 0.86) | **useful only where sources contradict each other** |
| stage 3 against stage 2 | +0.75 (0.48 to 1.02) | +0.62 (0.37 to 0.87) | **useful only where sources contradict each other** |
| stage 4 against stage 3 | +1.92 (1.58 to 2.25) | +1.96 (1.62 to 2.30) | **useful gain** |
| stage 5 against stage 4 | +0.31 (0.19 to 0.42) | +0.36 (0.23 to 0.49) | no useful gain |
| stage 5 against random search | +0.21 (0.10 to 0.31) | +0.27 (0.16 to 0.38) | no useful gain |

**Where stage 3 helps and where it harms:** with a planted contradiction it won about 2.5 to 3.0 points. **In all other scenes it was slightly worse, by 0.15.** So its average depends on how many contradictions we planted: 4 of 14 kinds.

In all five comparisons the later stage also gave fewer wrong answers.

**Why the points differ:** the first count gives a point for each contradiction named and takes one for a false alarm; the second does not count that as a question. This alone is worth about 0.2 points in the first two rows. **Without it the first count would be about +0.55, close to the limit of 0.5.** The other cause is how an honest "unknown" is counted when the order of two events is doubtful. The second program was fixed before the exam ended, and both results were fixed by fingerprint before either was opened. It also tried three other readings; none changed a verdict.

**Forecasts of the plan:** all five verdicts were right. The first two gains came out smaller than the forecast +1.0, the other three larger.

## Beside it, no verdict planned
- **140 scenes that break the agreed format:** the gain of stage 3 is not shown there (both intervals include 0). Stage 4 gained again (+1.79 and +1.82).
- **Commands hidden in notes, chart and table:** 450 of 450 answers stayed the same.
- **Sure and wrong:** in the first count stage 5 was wrong in 43 of 14,232 answers it held at least 90% sure, stage 1 in 317 of 11,640.

## Limits
- One small made-up world. The program knows the format of the scenes. Nothing here speaks for real photographs, speech or films.
- Joining wins partly by design, because the sources were given different information.
- The textbook rival cannot correct a clock. Part of the lead of stage 3 is an added ability, not better weighing.
- Several AI sessions of the same project planned, built, attacked and counted. That is an internal check.
- The program that answers and the maker of the scenes are not public, so the exam cannot be repeated from here; only the counting can.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 -I check.py` scores all raw answers with both scoring programs and makes the comparisons again (Python 3 only, a few seconds). Our output: `check.txt`.
- `raw/answers.jsonl.gz`: 700 scenes, one per line, with the truth and the answers of all nine ways.
- `score_first_count.py`, `score_second_count.py`: the two scoring programs, unchanged.
- `DECISIONS.md`: how the second count reads doubtful questions, written before any count.
- `first_count.txt`, `second_count.txt`: the two outputs as they were fixed before opening, sha256 `8c748ac2...` and `b213c4d3...`.
