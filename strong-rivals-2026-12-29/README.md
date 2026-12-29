# Our methods against strong rivals: three first looks
29 December 2026. **Exploratory: nothing here was planned beforehand. Made-up problems. Not recursive self-improvement, not second-order improvement, not AGI.** Nobody outside has repeated it.

**In short: a textbook method solves far more of our circuit problems than we do, five generations are not shown to beat one long run, and our planner is not better than textbook ways of dealing with change.**

## 1. A textbook method beats ours in 90 of 90 worlds
Two of our published tests ask for logic circuits: [two abilities](../two-abilities-2026-12-29/README.md) and [45 worlds](../compounding-45-worlds-2026-12-29/README.md). We gave the same new problems to a decision diagram, a known technique, without any learning.

| New problems solved, of 100 | Decision diagram | Our best method | Diagram better in |
|---|---|---|---|
| Two abilities, 45 worlds | **86.4** | 54.2 | 45 of 45 worlds |
| 45 worlds | **87.1** | 53.7 | 45 of 45 worlds |

The comparisons between our own methods stay as they are, but they show nothing about skill at building circuits.
- **Work:** at most about 1 million counted steps per problem for the diagram, and no learning. Its bookkeeping is not counted in the steps; processor time is in the table.
- **Size:** at most 80 gates per circuit.
- **Checked** by a second session of the same project on 14 of the first and all 45 of the second worlds: no difference, no wrong circuit.

## 2. Generations against one long run
A program makes twelve correct circuits smaller. Each generation starts from the circuits of its parent; every parent is checked before use.

| Gates in all twelve circuits, fewer is better | Seed 11 | Seed 12 | Seed 13 | Mean |
|---|---|---|---|---|
| Five generations | 332 | 326 | 328 | 328.7 |
| One run with the same work | 339 | 328 | 324 | 330.3 |

- **No advantage of generations shown:** fewer gates in two of three seeds, by 1.7 on average. Three seeds are too few to tell.
- Nine generations went from 386 to 314 gates, by less each time. Knowledge is handed on, but this is one search in instalments, **not compounding**. The program never changes itself.

## 3. Where better planning could help
Made-up projects: seven jobs that depend on each other, uncertain times, a deadline, a cost per hour, and the right to stop. They are small enough to calculate the best possible result exactly.

| Chances known, 60 projects | Share of the possible money |
|---|---|
| Best fixed list | 90.7% |
| Established rule | 92.7% |
| The rule, learning during the project | 94.0% |
| **One step look-ahead (textbook)** | **99.3%** |

| Chances learned, 70 projects | World as before | World became harder unnoticed |
|---|---|---|
| Planner, 30 past projects | 99.1% | **92.9%** |
| Planner, 5 past projects | 98.1% | **90.3%** |
| Simple rule, 30 past projects | 95.3% | 79.4% |

With known chances there is almost nothing left to win. After an unnoticed change there is, in a single project.

**Over twelve projects in a row the room nearly disappears.** Each method may learn from its own results; every method was tuned on the same 58 development worlds, so this is a first look and not a test.

| Share of the possible money, five kinds of world | |
|---|---|
| Older projects count less (textbook) | 98.0% |
| Published change detection (Adams and MacKay 2007) | 98.0% |
| Learns from everything | 98.0% |
| **Ours: notices when everything gets slower or faster** | **97.8%** |
| Keeps the old knowledge, learns nothing | 97.5% |

**Our planner is not better than textbook methods.** When the world changes twice it is clearly worse (85.1% against 96.5%), because it assumes one change at most.

## Limits
- Part 2: a second session repeated one of three seeds, with the same result. Part 3: it recalculated the best possible values of the first table with its own solver, 60 of 60 equal; the rest is not checked.
- Made-up problems of our own; three seeds in part 2; part 3 is a first look on development worlds.
- The programs are not published. `python3 -I check.py` recalculates every number from the tables; it cannot show how the rows came about.
- Everything was written by an AI agent (Claude). No language model takes part in the tests.
