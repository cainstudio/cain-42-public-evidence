# Do two abilities together give more than the sum of their gains?
29 December 2026. **Internal test on made-up problems. First-order only: not second-order improvement, not recursive self-improvement, not AGI.** Nobody outside has repeated it.

**In 45 new simulated worlds, building on knowledge and choosing knowledge together solved 10.8 points of 100 more than the sum of their separate gains.** This was the expected kind of interaction, and it is no discovery: a growing store of knowledge helps only if the right things are found in it, like a library and its catalogue.

**Added on 29 December 2026:** these problems are not hard for an established method. A decision diagram, a textbook technique, solved 86.4 of 100 of the new problems without any learning; our best method solved 54.2. The comparisons between our own methods stay as they are, but they show nothing about skill at building circuits.

| Ability | Without | With |
|---|---|---|
| **A: building on knowledge** | solved problems do not help while learning | parts of solved circuits are stored after each of six rounds and offered for the next problems |
| **B: choosing knowledge** | ten stored parts drawn by chance | the ten that say most about the problem |

| Arm | New problems solved, of 100 | Learning problems solved, of 100 |
|---|---|---|
| neither | 15.6 | 17.9 |
| A alone | 15.3 | 15.0 |
| B alone | 43.7 | 17.9 |
| **A and B** | **54.2** | **53.0** |

| Test, planned | Result | 99% interval | Worlds above / equal / below |
|---|---|---|---|
| **I1** more than the sum, in points | **+10.8** | 7.5 to 14.1 | 41 / 1 / 3 |
| **I2** the same on a scale without floor and ceiling (log odds) | +0.48 | 0.28 to 0.69 | 38 / 0 / 7 |
| **I3** both together against B alone, in points | +10.4 | 7.8 to 13.1 | 41 / 2 / 2 |

By [the plan](PLAN.md), fixed before the first of these worlds was opened: "Positive interaction shown in this kind of world: the two abilities together give more than the sum of their separate gains." The proof of that order is only our own records.

## Limits
- **A alone brought nothing** (-0.3 points, -2.6 to +1.9). Knowledge drawn by chance did not help. So "more than the sum" means here that A needs B.
- **Processor time was not equal.** In six of the worlds, measured again: neither 202 seconds, A 179, B 182, A and B 193. Both together used 6% more than B alone, but 4% less than neither. We did not test B with 6% more computing.
- All arms had the same counted computing steps and the same schedule of attempts. Drawing by chance cost nothing, choosing was paid from the budget, which helps the rivals.
- One kind of problem, built so that problems share parts. Two abilities picked out of many by the AI agent (Claude) that also wrote the programs.
- Three development worlds, not counted here, had shown the same direction, so a win was expected.
- It says nothing about endless growth, better ways of improving, or real tasks.

## Check it
`python3 -I check.py` calculates every number again from [the scores of all 45 worlds](worlds.csv). It checks the arithmetic; it cannot show how the scores came about. The search programs are not published.
