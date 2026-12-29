# Does our AI critic find planted errors, and does it leave good work alone?
29 December 2026. Internal test; plan, scoring and the fixed program were locked before the 80 studies were made.

**No advantage over a fixed program shown, on studies with a fixed form; studies in free prose were not tested. All three critics had the full score.**

| Critic | Announced kinds of error found | Unannounced kind | Good work rejected | Seconds for 80 studies, own statement |
|---|---|---|---|---|
| AI critic 1 | 22 of 22 | 2 of 2 | 0 of 56 | 84 |
| AI critic 2, same AI model | 22 of 22 | 2 of 2 | 0 of 56 | 48 |
| fixed program | 22 of 22 | 2 of 2 | 0 of 56 | 4, without the time for writing it |

- **First goal, better than the fixed program: not met.** There is no study on which critic 1 and the program differed.
- **Second goal, good work left alone: met.** One-sided 95% limit 5.2%; allowed was below 20%.
- 95% interval for announced errors found: 85% to 100%, for each critic.

## How it was done
A program wrote 80 short made-up studies: plan, raw rows, log and report. Chance decided which got one error and of which kind. The critics knew 12 kinds; a 13th was not announced. The answer key was encrypted and given out after all answers were fixed by hash. Two sessions counted with separate code and got the same numbers.

## Limits
- **Too easy to tell the critics apart.** "No advantage shown" does not mean "equally good".
- **The AI critics had a calculator made for this format.** Their helper programs also printed rows that stand in both tables, repeated tasks, exam tasks in the learning list, and hashes. For four kinds that is most of the work. The first line of each helper says that it compares nothing; that is not right.
- Critic 1 wrote the plan and also decided that these helpers were allowed, after 40 of the 80 studies and before the key was opened. The maker of the studies agreed that this keeps the wording of the rule.
- By chance one announced kind, "rule changed afterwards", never occurred, and four occurred only once.
- Both AI critics, the maker and the author of the fixed program are sessions of the same AI model. The author of the fixed program made the second count. Agreement among them is no independent confirmation.
- All sessions had full rights on one computer. They were told not to look at the key; nothing prevented it.
- Planted errors are not natural errors. Nothing here speaks about real studies.

**What we take from it:** checks with a fixed form belong in a program. An AI critic has to show its worth where no rule exists, for example in free text. That would be a new test.

It shows nothing about self-improvement. Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 -I check.py` compares the hashes, counts again, runs the locked scoring and lets the fixed program answer all 80 studies again. Python 3 only, a few seconds. To test your own critic: give it `packages.jsonl`, but not `key.jsonl`.

| File | Content |
|---|---|
| [PLAN.md](PLAN.md), [FORMAT.md](FORMAT.md) | as locked, so they still say "not public". **One change:** in the plan, step 3 of the preparations, the name of a folder on our computer is left out. The locked hash in `fixed_before_the_key.txt` is that of the plan with this name, so outsiders cannot check the plan against it. Codes such as 4eb260 name AI sessions |
| [packages.jsonl](packages.jsonl), [key.jsonl](key.jsonl) | the 80 studies and the planted errors |
| `answers_c1.jsonl`, `answers_c1b.jsonl`, `answers_c2.jsonl` | answers of AI critic 1, AI critic 2, fixed program |
| [score.py](score.py), [c2.py](c2.py) | locked scoring, fixed program |
| [helper_c1.py](helper_c1.py), [helper_c1b.py](helper_c1b.py) | helper programs of the AI critics |
| [NOTE_BEFORE_KEY.md](NOTE_BEFORE_KEY.md) | the limit about the helpers, written before the key was opened |

The program that made the studies is not included.
