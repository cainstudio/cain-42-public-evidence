# Predicting well is not the same as having found the law (30 December 2026)
**A program that finds equations foretold 76 of 80 made-up systems well from usual starting points. In 23 of these 76 its equations were not exactly the true ones; in 11 the error was sizeable** (a true term missing, or a false number above 5% of the largest in its equation). Exploratory; the plan was written before the run.

The 140 systems are those of [a test published on 29 December](../repair-questions-and-real-forecasts-2026-12-29/dynamics/RESULT.md), made again from the same seeds. All 840 errors came out equal. New is only that the equations were kept and compared with the true ones.

| 80 systems whose law the program can write | True law found | Not found |
|---|---|---|
| systems | 53 | 27 |
| mean error, usual starts (1 = usual variation) | 0.010 | 0.041 |
| mean error, unusual starts | 0.026 | 0.282 |
| middle value, unusual starts | 0.009 | 0.038 |
| mean, unusual starts, without the hardest kind (Rössler) | 0.013 | 0.087 |

- "Found" means: exactly the true terms in every equation. The numbers in front of them were then right to about 0.3% (middle value of the worst number in each).
- **25 of the 27 had all true terms and false ones besides;** 2 had lost a true term. In 16 the program had chosen to drop nothing. Only 12 had a false number above 5% of the largest in its equation.
- **The gap at unusual starts is not all due to the law.** One hard kind (Rössler) makes up much of it. Mean gap over the 7 kinds that have both: 0.173, without that kind 0.073. The true law did better in 6 of 7. Systems where the law was missed may simply be harder, so this is no proof that false terms cause the error.
- **60 more systems have a law the program cannot write.** 17 were still foretold well from usual starts, 5 from unusual ones.
- "Well" means an error below 0.1. This limit was ours; it is not critical: at 0.05 it would be 73 of 80, at 0.2 all 80.
- Forecasts of the AI session: about 45% found (it was 66%), about half of the good ones wrong (30%), 25% good out of reach (28%), true law better in most kinds (yes).

## Check it (plain Python 3)
`python3 -I check.py` counts twice, with separate programs, from the stored equations (`laws-*.jsonl`). A second session of the project counted them with its own program and got the same. `python3 -B laws.py run 0 1` in a copy without these files makes the systems again, in some minutes.

## Limits
- Simulation, textbook systems, every variable seen, 1% noise. Ten draws of a kind are alike: 8 and 6 kinds, not 80 and 60 separate cases. So no test of significance.
- One known method ([SINDy with repeated fits](https://arxiv.org/abs/2111.10992)). That a good fit does not prove a law is textbook knowledge.
- The sizes of false terms and the gap by kind were looked at afterwards. An AI coding agent wrote plan, programs and both counts. No CAIN-42 engine took part, and nothing improved itself.

**Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.**
