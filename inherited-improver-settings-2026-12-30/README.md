# Does a program get better at getting better when it inherits its own way of improving? Not shown here
30 December 2026. Internal test; plan, programs and forecasts were locked before the seed was drawn.

**Inheriting the improver's own settings was not shown to help, and five generations ended level with one long search of the same length. Inheriting the agent did beat starting anew each time, at the same number of runs but with 1.7 times the processor time.** The world had little room left to improve, so this is a weak test of the first two questions.

A program tunes the settings of a rover that senses, plans, acts and learns in [a made-up grid world](../agent-in-a-grid-world-2026-12-29). Seven ways of tuning, each with at most 4,800 runs of a world, failed tries included. 48 chains for each way; the final agents were examined on 100 new worlds of each kind. Points per mission; intervals 98.75%.

| Planned test | Known kind of world, decides | Harder kind, shown apart | Forecast "supported" |
|---|---|---|---|
| **B1** five generations, against one long search | +0.002 (-0.007 to +0.012): **not shown** | +0.000 (-0.020 to +0.021) | 5% |
| **B2** inheriting the agent, against starting anew in each generation | +0.021 (+0.008 to +0.033): **supported** | +0.023 (+0.001 to +0.045) | 85% |
| **B3 second order: inheriting the improver's settings,** against the same changes without inheriting them | -0.003 (-0.012 to +0.006): **not shown** | -0.004 (-0.018 to +0.009) | 3% |
| **B4** five generations, against random settings with successive halving | +0.016 (+0.009 to +0.024): **supported** | +0.019 (+0.003 to +0.035) | 75% |

| Mean score after generation | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| five generations | -0.112 | 0.368 | 0.432 | 0.446 | 0.453 | 0.456 |
| the improver also changes and inherits its settings | -0.112 | 0.268 | 0.400 | 0.431 | 0.441 | 0.448 |
| the same without inheriting them | -0.112 | 0.268 | 0.419 | 0.437 | 0.445 | 0.452 |
| one long search, by share of the budget | -0.112 | 0.360 | 0.428 | 0.445 | 0.449 | 0.453 |
| random settings | -0.112 | 0.410 | 0.429 | 0.434 | 0.437 | 0.439 |
| new start each time | -0.112 | 0.327 | 0.413 | 0.427 | 0.432 | 0.435 |
| built by hand, then tuned | 0.456 | 0.459 | 0.459 | 0.456 | 0.457 | 0.456 |

## What goes with these numbers
- **Little room.** Most of the gain came in the first fifth of the budget. In its last fifth the long search gained +0.005 (-0.002 to +0.011), which cannot be told from zero. By the rule of the plan, **B1 cannot be decided in this world.** Generations or second order may still help elsewhere; this world did not show it.
- **An agent built by hand was as good before any tuning** (0.456) as five generations were at the end.
- **Five improvements in a row did occur, and prove nothing here:** in 2 of 48 chains of the plain generations, in 4 of 48 with an inherited improver, and also in 4 of 48 without inheriting it. Counted after the exam, without a test for each step: [steps.txt](steps.txt).
- **What the improver could change about itself:** three numbers, namely how large its steps are, how often it flips a switch, and how many worlds it tries a change on first. It did not write programs.
- **Processor time was not equal,** only the limit of runs: on average 19.6 seconds for five generations, 20.4 for one long search, 16.9 for random settings, 11.4 for new starts, 16.3 and 16.9 for the two ways of B3. So the winners of the two supported tests also had more processor time: 1.7 times for B2, 1.16 times for B4. **Neither shows an advantage at equal time.** The long search used 4,767 runs on average, the others of the four tests 4,800.

## How it was run
- All 48 chains ended; none broke off or was repeated.
- **The run was paused once** (30 December, 01:22 to 02:32 UTC) so that another count could finish. The program has no time limit and draws all chance numbers from the seed, so a pause cannot change a row.
- The AI session that ran the exam saw three rows of the first chain while checking the format. Nothing was changed afterwards.

## Limits
- One small simulation. World, agent, improver and exam were written by sessions of the same AI model.
- A second AI session wrote its own count before the seed was drawn; it was run first. Both counts give the same means, verdicts and, within 0.0001, the same intervals. Both are internal.
- Known search methods. No language model and no CAIN-42 engine took part, and no person approved the generations.
- **No result here may be called compounding or recursive self-improvement of CAIN-42;** the plan said so before the exam.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 -I check.py` compares the hashes and counts again from the raw rows; `python3 -I steps.py` counts the improvements (Python 3 only). `second_count.py` needs numpy and scipy; its output is in [second_count.txt](second_count.txt).
New rows: `gcc -O3 -march=native -o loop loop.c -lm; ./loop line 208599333 0 48 100 > rows.txt` (we used gcc 15.2.0; other computers need not give the same digits).
[PLAN.md](PLAN.md) is as locked. Codes such as f6865c name AI sessions.
