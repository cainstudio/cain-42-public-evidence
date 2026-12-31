# What carries over to a new problem, and when old assumptions break: five first measurements
31 December 2026. **Exploratory, internal. These are test worlds and textbook methods. No self-improving system was run here, so this is no evidence of recursive self-improvement.**

**Knowledge can carry over between unlike problems, but in this test it mostly did harm (10 of 12 pairs). The largest gap we found lies elsewhere: noticing that your own assumptions no longer hold.** We measured this to learn what a self-improving system would have to beat, before we test ours on it.

## 1. Carrying a solver over mostly hurts
Four unlike families with exactly known best answers: shortest tours, cheapest cover, sharing work between machines, choosing sites. A solver tuned on one family was used unchanged on another. Gain over a simple start rule, scale 0 to 1, mean of 8 rounds (standard error):

| Used on | tuned on tours | cover | machines | sites | all four |
|---|---|---|---|---|---|
| Tours | +0.028 (0.002) | -0.007 (0.006) | -0.009 (0.004) | -0.103 (0.050) | +0.014 (0.002) |
| Cover | +0.140 (0.054) | +0.350 (0.002) | **+0.269** (0.018) | -0.072 (0.023) | +0.341 (0.002) |
| Machines | -0.029 (0.045) | -0.042 (0.069) | +0.141 (0.004) | -0.043 (0.036) | +0.138 (0.004) |
| Sites | -0.083 (0.061) | -0.110 (0.036) | -0.003 (0.011) | +0.036 (0.002) | +0.019 (0.004) |

Ten of the twelve pairs of different families are below the start rule, but several of these are too small or uncertain to count alone. "All four" used twice as many runs.

## 2. Combining helps, and a very simple rule is hard to beat
Mean over the four families, 13 rounds, 95% interval:
- Two foreign solvers combined against one: **+0.0365** (+0.0234 to +0.0497), better in 13 of 13 rounds.
- "Try all eight options briefly, keep the best" leaves little for a clever method: +0.0146 (+0.0103 to +0.0189) after 16 runs, +0.0034 (+0.0025 to +0.0044) after 256.

## 3. The same cause helps, a lookalike misleads
Four yes/no variables, 543 possible networks of cause and effect, 2,000 worlds. Right network found after 20 samples:

| Method | Percent |
|---|---|
| only watching | 26.4 |
| random experiments | 34.1 |
| most informative experiment each time | **61.2** |
| lookalike (one cause turned round) carried over, trusted almost blindly | **42.8** |
| the same lookalike, trusted half | 59.9 |
| same cause carried over, trusted half | 99.8 (it starts with the right answer) |

## 4. A fair textbook learner leaves little room
Now causes also interact (only together, cancelling, blocking) and the rules are hidden. Error when two variables are forced at once, which was never tried before; 39 worlds, 40 samples, lower is better:

| Method | Error (standard error) |
|---|---|
| "causes simply add up" | 0.107 (0.006) |
| learns the rules from earlier tasks, 36 settings | 0.049 (0.003) |
| learns the rules, fine-grained | **0.024** (0.002) |
| limit: true rules known | 0.015 (0.002) |

Above the coarse learner there seemed to be much room. **Most of it was our own coarse grid:** only 0.009 is left above the fine-grained one.

## 5. Broken assumptions are costly and often go unnoticed
The solver knows the ordinary rules perfectly; in some tasks they no longer hold. 2,027 tasks of each kind, monitor set to 5% false alarms:

| Situation | Error | Noticed after 20 samples | after 40 |
|---|---|---|---|
| assumptions hold | 0.016 | 5% | 5% |
| hidden common cause | **0.137** | 30% | 48% |
| strengths have changed | **0.161** | 65% | 88% |

A textbook method that is told to look for these two breaks does better: in a later local trial its error with a hidden common cause fell from 0.139 to 0.054 with 40 samples. That trial is not public yet.

## Limits
- Small made-up worlds, first looks without a plan fixed beforehand. The tests were chosen one after another while we looked at results.
- Runs in parts 1, 2, 4 and 5 ended at a time limit or a round number, not at a planned size; the results did not decide when to stop.
- Written and checked by one AI model (Claude) for the owner. Not repeated by anyone outside.

RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. Outside scientific replication (Class E): open.

## Check it yourself
`python3 -I check.py` compares the hashes and counts every number again; its output is in [check.txt](check.txt). To produce the data again, compile with `gcc -O3 -march=native -o NAME NAME.c -lm`; other processors may differ in the last digits.

| Data | Command |
|---|---|
| transfer.txt | `./fam R 300` for R = 1 to 8, without the lines starting with W |
| combinations.txt | `./combine R` for R = 1 to 13 |
| same-cause-or-lookalike.txt | `./causal 2000 7` |
| hidden-rules-40.txt, -120.txt | `./hidden 63 40 5`, `./hidden 24 120 6` |
| hidden-rules-fine.txt | `./hidden2 39 40 11` |
| broken-assumptions.txt | `./contract 2027 40 21` |

`check_optima.c` compares 240 best answers with trying everything (240 of 240 equal) and 60,000 random plays with the best answer (none better).
