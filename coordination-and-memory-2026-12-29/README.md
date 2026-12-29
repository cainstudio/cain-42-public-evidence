# Coordinating, remembering, inheriting: four tests, mostly without the gain we hoped for
29 December 2026. **First-order results on made-up problems. Not recursive self-improvement, not second-order improvement, not AGI.** Checked only inside the project; nobody outside has repeated it.

**In short: search methods help each other when they hand solutions on. A coordinator that adapts, a memory of earlier problems, and generations are not shown to beat simpler rivals.**

## 1. Coordinating several search methods (planned before the exam)
320 new problems of 8 kinds, five known search methods, equal work. Score: log10(percent below the best known solution + 0.01), **minus = better**. Intervals 99%.

| Comparison | Difference | Result |
|---|---|---|
| T1 coordinator against tabu search alone | -0.039 (-0.131 to +0.052) | not shown |
| T2 coordinator against a learned fixed plan | -0.025 (-0.091 to +0.042) | not shown |
| T3 coordinator against plain rotation | **-0.152** (-0.246 to -0.058) | better |
| T4 rotation with against without handing solutions on | **-0.208** (-0.344 to -0.073) | better |
| T5 learned fixed plan against tabu search alone | -0.015 (-0.098 to +0.068) | not shown |

## 2. Remembering earlier problems (planned before the problems were made)
For each of 450 new problems a memory looks up the five most similar of 450 earlier ones and picks the method that did best there. Same score, intervals 98.75%.

| Comparison | Difference | Result |
|---|---|---|
| M1 memory against always the method that was best on average | +0.013 (-0.072 to +0.097) | not shown |
| M2 memory against the same memory with mixed-up entries | +0.003 (-0.079 to +0.085) | not shown |
| M3 memory without this kind of problem against the best on average | -0.005 (-0.085 to +0.075) | not shown |

A memory with mixed-up entries did as well, so its content was of no use here. There was much to gain: the best choice for every problem would score -1.70, the memory -1.21. A trial run had shown the memory ahead; the planned test did not confirm it.

## 3. Inheriting over four generations (exploratory)
12 chains per arm, equal compute per chain, one new kind of formula task in each generation. Gain on new tasks, **plus = better**:

| Arm | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| every generation starts afresh | +0.104 | +0.075 | +0.078 | +0.119 |
| inherits the last result | +0.104 | +0.169 | +0.205 | **+0.223** |
| inherits only what passed an exam | +0.041 | +0.114 | +0.160 | +0.183 |
| no generations: one run, more candidates | | | | +0.077 |
| **no generations: one run, as many different tasks** | | | | **+0.226** |

- Inheriting beat starting afresh: +0.104, standard error 0.040, 9 of 12 chains.
- **Inheriting did not beat one long run with the same tasks:** -0.003, standard error 0.042. That is a longer search, not compounding.

## 4. Does CAIN judge its own improvements correctly? (exploratory, on finished records)
- **Its training score exaggerates:** +0.370 in training, +0.047 on new tasks (108 runs). 107 runs looked better in training; 41 of them were not.
- **Its exam is reliable but strict:** 14 of 14 accepted changes were really better, but so were 20 of 34 refused ones.

## Limits
- "Not shown" does not mean equal.
- Parts 1 and 2: one form of problem, one amount of work, one simple kind of memory; "best known" may be below the true best.
- Parts 3 and 4: 12 chains, own tasks, no planned verdict. "Really better" is a measurement on 192 other tasks and has noise.
- That parts 1 and 2 were planned beforehand is shown only by our own records.
- `python3 -I check.py` recalculates every number from the tables; it cannot show how the rows came about. The search programs are not published.
- Everything was written by an AI agent (Claude). No language model takes part in the tests.
