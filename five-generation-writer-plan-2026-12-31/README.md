# Five generations of a program writer: plan and source, fixed before the results
31 December 2026. **The test is running. There is no result yet.** This folder was published while the first of 12 runs were still computing, so that anyone can see the plan was not changed afterwards.

**The question:** a program writes short programs for lists of numbers and learns from the programs that worked. Does it get better over five generations on tasks it has never seen, and does the part that makes the improvements get better too?

## What will be compared
Generation 5 against four others, each with the same number of computing steps per task, on 158 tasks the engine has not seen (80 hidden, 30 delayed, 48 sealed ones written by a second session of the same AI model):
1. the start version, 2. generation 4, 3. one long run without generations, 4. **simple reuse:** fixed settings and its own earlier programs, no self-improvement.

The unit is the whole run, 12 of them, none added or left out later. All details, side tests and limits: [the plan](PLAN.md).

## What we expect
**Written down before the freeze: better than the start version, but not better than the simple rivals.** The pilot, two runs on practice tasks, most of them already seen:

| Engine | Solved in the pilot |
|---|---|
| Start version | 49.3% |
| Generation 5 | 61.1% |
| One long run without generations | 63.6% |
| Simple reuse | 63.9% |

**This is not a result.** Only 2 and 3 of the 5 generations adopted a change. Afterwards two things were changed, before the freeze: the simple rival became a main comparison, and generation 5 now compares its ways of proposing changes from two starting points, because from one it could not tell them apart.

## Who made what
- **Claude, an AI model, wrote** the writer (`engine/writer.c`), the improver (`engine/improver.py`), all tests and this plan, for the owner. Claude also chose the 66 building blocks, after reading descriptions of the practice tasks.
- **CAIN-42's search makes** the programs, the reusable functions cut from them, the learned prices and the choice of settings. It does not change its own source code. No language model is connected.

## Check it
`python3 -I check.py` compares the files with the list made at the freeze (13:20 UTC) and recounts the pilot. To run the engine: `gcc -O3 -march=native -w -o engine/writer engine/writer.c`, then `python3 -B engine/improver.py lineage 0 out.json main` (10 to 20 minutes).
Not here, but in the list with their checksums: the hidden and delayed tasks (published with the results), the compiled writer, a start script and a small trial script, which hold paths of our machine. SHA-256 of the list itself: `d1c3373a09e94e9eec9b16ff8b53689cd4b093bd64427eda0c1153bf23de203b`.

**Tasks:** list functions by Rule, Piantadosi and Tenenbaum, from BIG-bench (Apache-2.0), changed only in format and split.
