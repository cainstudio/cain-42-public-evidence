# Do five joined generations build on each other? Inheritance yes, improving the improver no
30 December 2026. Internal test in a made-up world. Plans, programs and forecasts were locked before each run.

**A program that handed its checked library of parts on for five generations solved 69 of 100 new tasks. Starting empty each time solved 34, plain search 22, and one learner that got all the data at once 40. Letting the improver change and inherit its own settings added nothing.**

**Growth was possible by construction:** big parts of these worlds are made of small parts, and cutting out recurring parts ("library learning") is a known method. This shows inheritance of parts. It does not show a system that improves its own improving, and says nothing about real tasks.

## Cycle 1: 48 worlds with recurring parts, 24 without
Task: find the program behind input/output examples. 100 new tasks per world in five depths, 20,000 operations per task for every arm except "plain search". The exam was drawn only after all chains were sealed. Points of 100; intervals 99% (five planned tests).

| Planned test at generation 5 | Difference | Result |
|---|---|---|
| **P1** library handed on, against starting empty each generation | **+35.1** (+28.6 to +41.7) | supported |
| **P2** against plain search that also spends the learning operations | **+47.5** (+42.1 to +52.8) | supported |
| **P3** against one learner with the same tasks and measurements at once | **+28.9** (+23.5 to +34.3) | supported |
| **P4** the improver also changes and inherits its settings | **-0.2** (-1.4 to +1.0) | no useful difference |
| **P5** starting with improver settings learned in another world | **-2.9** (-7.2 to +1.4) | not shown |

Controls, read first (95%): learning against no learning +48.3 (+44.2 to +52.3). In worlds without recurring parts exactly 0. Random parts of the same length -19.2, so the content matters.

**What each generation opened.** Tasks solved by the inheriting line, of 100 per depth:

| Generation | Depth 1 | Depth 2 | Depth 3 | Depth 4 | Depth 5 |
|---|---|---|---|---|---|
| no learning | 98 | 3 | 1 | 0 | 0 |
| 1 | 97 | 62 | 2 | 0 | 0 |
| 2 | 96 | 82 | 20 | 1 | 0 |
| 3 | 96 | 90 | 53 | 9 | 0 |
| 4 | 95 | 94 | 75 | 38 | 2 |
| 5 | 95 | 98 | 85 | 59 | 4 |

- **Five gains in a row in 16 of 48 worlds,** not in all.
- **Improving the improver:** the best of 36 random settings was not better than the default either (-3.6, -7.4 to +0.2). We found no room for it here. That does not prove it never helps.
- **The measuring gate helped.** Taking changed proposals without measuring them cost 10.5 points (6.2 to 14.7). Never forgetting a part cost 5.7 (4.1 to 7.4). Both are described comparisons, not planned tests.
- **Easy tasks** may have suffered a little: depth 1 went from 98.1 to 95.4, but this is uncertain (-2.7, about -5.8 to +0.4). Tables: `experiment/retention.txt`, `cycle2/retention3.txt`.

## Cycle 2: a repair that failed
Planned after the numbers of cycle 1 were known; 100 new worlds. To protect the easy tasks, the first 20% of the same limit was searched without the library. Intervals 97.5%.
- Easy tasks: -0.5 (-3.1 to +2.1), **not shown**. All tasks: **-3.7** (-6.4 to -1.0), **worse**. The repair was rejected, as forecast.
- **Our mistake, found when a second session measured it again:** if the repaired solver's first answer failed the hidden examples, it got a second try with the library. The plan did not say so, and no other arm had this. It could only help the repair, which lost anyway, so the rejection stands. The program is left as it ran.
- Cycle 1 held on these new worlds: learning against no learning +46.8 (+44.1 to +49.5, 95%); five gains in a row in 46 of 100.

## Cycle 3: a quarter of the operations
40 new worlds, 5,000 operations per task, nothing tuned for it. Intervals 98.3%.
- Handing on against starting empty **+14.9** (+10.5 to +19.3), against one learner with all data **+7.4** (+2.8 to +11.9), against plain search **+18.5** (+14.5 to +22.5): **all three supported.**
- The growth nearly stops early: 25.4, 33.0, 37.1, 38.1, 38.7 points in generations 1 to 5. None of 40 lines gained five times in a row (counted afterwards).
- **Easy tasks were forgotten here:** depth 1 fell from 97.5 to 90.1 (-7.4, about -12.5 to -2.2, 95%; counted afterwards, not planned). Our explanation, not tested: with more parts to try, a small limit runs out before the easy answer is found.

## What goes with these numbers
- **Crash.** All lines of cycle 1 were sealed, then the exam program stopped: two worlds had no new tasks left at depth 4 or 5. The repair and a second count without these worlds were fixed in writing before any score existed ([DEVIATION.md](DEVIATION.md)). No verdict changes with 46 worlds.
- **Operations were not equal in learning:** 13.0 million for the inheriting line, 16.4 for starting empty, 15.8 for one learner. The winner used the fewest. Plain search spent 11.9 million in the exam. Processor times of cycle 1 were lost in the crash.
- **"The steps get larger" was withdrawn as a test before the run,** because the scale ends at 100 and even a perfect learner could not pass. The raw number is -3.1 (-4.6 to -1.6).
- **Approval:** a throwaway test key of the project signed one approval per run. No person approved single generations.
- **Attacks on the gate:** 30 of 34 were refused, 4 worked ([attacks](attacks/)). Learner and gate run in one process, so a hostile learner could cheat. The learner here is our own fixed code.

## Limits
- One made-up world, one kind of task. Tasks of another kind, real tasks, language models and third order: **not run.**
- No CAIN-42 engine and none of its products took part.
- World, learner, gate, exam, attacks and both counts were written by sessions of the same AI model. The second count, with a separately written program and without knowing the first, agrees for all three cycles.
- A second session also measured cycle 1 completely again with its own world generator and its own search: 4,032 generations and 3,816 exam rows, no difference ([full_check.txt](verifier/full_check.txt)). Cycles 2 and 3 were measured again too; all numbers were confirmed once the second try described under cycle 2 was built in. Refused proposals could not be checked, because their parts are not stored.
- Verdict: **EXPERIMENTAL.** Recursive self-improvement is not shown.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
- `python3 -I check.py` checks the hashes, follows all chains to their sealed ends and counts all three cycles again (Python 3 only).
- `python3 -I check.py --again 3` also builds the search program with gcc and measures the exam of three worlds anew.
- New run: `gcc -O3 -march=native -shared -fPIC -o kernel/search.so kernel/search.c`, then `python3 experiment/run.py FOLDER NAME 48 20000` (needs openssl). NAME makes the worlds; a new exam is drawn each time. The original exam crash is still in this locked program; `experiment/exam_repaired.py` holds the repair.
- [ANSWERS.md](ANSWERS.md) answers the directives one by one and says what was not done. [PLAN.md](PLAN.md), [plan of cycles 2 and 3](cycle2/PLAN.md), [how the parts are joined](SYSTEM.md), [what exists in CAIN-42 and what holds it back](ARCHITECTURE.md). Codes such as e85a32 name AI sessions.
