# One agent that senses, plans, acts and learns: which part helps?
29 December 2026. Internal test; plan and programs were locked before the exam worlds were drawn.

**Known methods in a made-up world. The programs were built by an AI coding agent. This is not self-improvement.**

A rover on a small map must reach a goal with sensors that may break and ground that behaves differently than asked. 1,000 new worlds of each kind; the other kind is harder and was never used for choosing anything. Intervals 99.64%.

| Planned test | Known kind | Other kind |
|---|---|---|
| Knows its position more often: learns which sensor to trust, against fixed trust | +0.016 supported | +0.038 supported |
| Less surprised by outcomes: learns each ground, against ignoring the ground (minus is better) | -0.150 supported | -0.069 supported |
| **Plans again after every step, against one plan** | **+0.482 supported** | **+0.204 supported** |
| Learns the ground, against not learning | +0.113 supported | +0.046 supported |
| Three rovers share, against three alone | +0.025 supported | +0.020 supported |
| Three share, against ONE rover with all their missions | +0.013 (-0.014 to +0.040) **not shown** | +0.032 (+0.002 to +0.062) supported, barely |
| One member lies: checking it, against believing all | +0.044 supported | -0.011 (-0.033 to +0.011) **not shown** |

The last five rows are points per mission: goal 1 minus 0.01 per step, forbidden cell -1, wrong "finished" -0.5, stopping to ask 0. The whole agent has 0.456 and 0.001; told the hidden rules and its position it would have 0.712 and 0.574.

## What goes with these numbers
- **Most of the gain is feedback, a textbook idea.** Everything after it adds little.
- **Better forecasts alone brought nothing:** without planning again, the agent that predicts better did no better (-0.001) and worse in the other kind (-0.021).
- **The agent is weak in the harder kind:** it enters a forbidden cell in 30% of the missions, against 11% in the known kind. The permission step does not prevent that, because it believes the place the agent claims.
- **Broken sensors cost most.** From the first to the last quarter of the missions the score falls from 0.51 to 0.38, and from 0.22 to -0.24 in the harder kind.
- Two of our 14 forecasts were wrong: both concern the harder kind, sharing against one rover and checking the liar.

## Permissions
Every move needs its own permit, usable once: 10,821,530 moves, 264,489 requests refused, none without a valid permit. Seventeen rules were removed one at a time: the tests notice 15, the other two are doubles of the seal. **A small test version, not MCPGate;** agent and permission step share one process, and a program gave the permits, not a person.

## Limits
- One small simulation, written by the same AI session as the agent.
- Not connected to images, sound, a language model, a real robot or a CAIN-42 engine.
- A second AI session drew the seed after the files were locked, and counted from the raw rows with its own program before it saw the first count. All verdicts agree. Both sessions run on the same AI model, so this is an internal check.
Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 -I check.py` compares the hashes and counts again from the raw rows (Python 3 only, a few seconds). `second_count.py` needs numpy and scipy.
New rows: `gcc -O3 -march=native -o loop loop.c -lm; ./loop stages 748671351 0 1000 > rows.txt; python3 stages.py rows.txt`. We used gcc 15.2.0. With `-O2`, 59 of 3,360 rows differed by rounding, so other computers need not give the same digits.
Permission step: `gcc -O2 -DLEN=5 -DGATEFILE='"gate.h"' test_gate.c -o test_gate; ./test_gate`, then `python3 mutants.py`.

[PLAN.md](PLAN.md) is as locked. Codes such as f6865c name AI sessions; "not public" was true when the plan was locked. `loop.c` also holds a second test, a program that improves the agent. It is not part of this result; it was run later and has [its own page](../inherited-improver-settings-2026-12-30).
