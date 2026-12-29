# Does knowledge compound? 45 simulated worlds
29 December 2026. **Internal test on made-up problems. Not recursive self-improvement, not second-order improvement, not AGI.** Nobody outside has repeated it.

**In 45 simulated worlds, knowledge built on earlier knowledge beat knowledge handed over once by 3.2 points of 100, with an equal count of computing steps. But a rival with 35% more computing did exactly as well on the new problems, so this win is not separated from processor time. Second-order self-improvement: not established.**

*Changed on 29 December 2026, 17:00 UTC: the result of the second control was added. It weakens the claim. [How to read it](CONTROL_TIME_RULE.md) was fixed before its scores were seen.*

**Added on 29 December 2026:** these problems are not hard for an established method. A decision diagram, a textbook technique, solved 87.1 of 100 of the new problems in these 45 worlds without any learning; our growing knowledge solved 53.7. The comparisons between our own methods stay as they are, but they show nothing about skill at building circuits. This comparison was not planned beforehand, the diagram's bookkeeping is not counted in its steps, and it was checked only by a second session of the same project, on 18 of the 45 worlds.

**What the word means here:** later knowledge builds usefully on earlier knowledge. It does not mean that gains grow, or that parts together give more than their sum; the test has no arms for that. In fact knowledge keeps paying, by less each time: the first hand-over adds 5.8 exam points over none, all further ones together 3.2.

## What was tested
Each world has 150 learning problems and 40 exam problems: find a logic circuit that gives the right answer for every input. Parts of solved circuits are kept as knowledge and offered to later searches. All ways of learning had the same number of counted computing steps (gate evaluations). The question: is it better to pass knowledge on after every round than only once?
[The plan](PLAN.md) with tests, sample size and verdict was locked before the first of the 45 worlds was opened. The proof of that order is only our own git history and sealed record; it was not registered publicly, so nobody outside can check it.

| Growing knowledge against | Solved more, in points of 100 | 99% interval | Worlds better / equal / worse |
|---|---|---|---|
| **T1** handed over once, at half time | **+3.2** (53.7 against 50.6) | 0.7 to 5.6 | 29 / 5 / 11 |
| **T2** handed over once, after a sixth | +4.6 | 2.1 to 7.1 | 28 / 11 / 6 |
| **T3** nothing handed over while learning | +8.9 | 6.4 to 11.5 | 43 / 0 / 2 |
| **T4** a memory of random circuits | +26.3 | 23.4 to 29.3 | 45 / 0 / 0 |
| **T5** half time, on the learning problems | +14.2 | 12.1 to 16.3 | 45 / 0 / 0 |
| T6 the same memory after round 3 | +4.6 | 2.3 to 7.0 | 30 / 6 / 9 |
| T7 no learning, all computing on the exam | +21.0 | 17.8 to 24.2 | 45 / 0 / 0 |

The plan required T1 to T5 to hold together; they do. Its fixed sentence reads: "COMPOUNDING SHOWN IN THIS KIND OF WORLD: knowledge gained with earlier knowledge made later work better than any single hand-over, at equal computing power." "Any" means the two moments that were tested.

## A flaw in our design, and the control
Growing knowledge came with six rounds, and every round starts again with short attempts. The rivals had two rounds or one. So the planned tests mix knowledge with the schedule of attempts. At the end every way of learning may use all its own solved circuits in the exam, so nothing learned late is lost to the rivals. A second session of the same project found this flaw after the result. The control gives the rivals the same six rounds; [how to read it](CONTROL_RULE.md) was fixed before anyone saw its scores. It uses the same worlds, so it is a control and not a repeat.

| Growing knowledge against | Solved more, in points of 100 | 99% interval | Worlds better / equal / worse |
|---|---|---|---|
| **K1** six rounds, handed over once, exam | **+3.7** (53.7 against 50.1) | 1.4 to 6.1 | 28 / 8 / 9 |
| **K2** the same, learning problems | +17.6 | 15.5 to 19.8 | 45 / 0 / 0 |
| **K3** six rounds, nothing handed over, exam | +11.3 | 8.5 to 14.2 | 40 / 3 / 2 |
| **K4** the same, learning problems | +37.1 | 35.0 to 39.3 | 45 / 0 / 0 |

**The control holds:** K1 and K2 are above zero, so the growing knowledge and not the schedule explains the win. With six rounds the rivals did slightly worse on average than with their own schedule (described, not tested). K1's interval also includes gains below the useful 2.5 points.

## Second control: more computing for the rival
Equal steps are not quite equal time: in three worlds growing knowledge used 1.34, 1.11 and 1.04 times the processor time of the half-time hand-over. So the rival got 35% more computing, for learning and for the exam. In the six worlds where both were timed it then used 25% more processor time than growing knowledge.

| Growing knowledge against | Solved more, in points of 100 | 99% interval | Worlds better / equal / worse |
|---|---|---|---|
| **H1** half time, 35% more computing, exam | **0.0** (53.7 against 53.7) | -2.5 to +2.6 | 16 / 12 / 17 |
| **H2** the same, learning problems | +9.2 | 6.9 to 11.5 | 41 / 0 / 4 |

**The exam win is gone.** On new problems, building on knowledge was worth as much as 35% more computing, not more. It still solved more learning problems. By the rule fixed beforehand: the exam win is not separated from processor time.

## Limits
- **The deciding win is small.** T1's interval includes gains below the 2.5 points that the plan called useful.
- **Not in every kind of world:** T1 is +6.2 for three 3-bit numbers, +3.5 for four 2-bit numbers and -0.2 for two 4-bit numbers. In the control K1 is +6.2, +0.7 and +4.2 in the same order, so the win is not equally clear in every kind of world, and which one is weakest is not settled. This split was not a planned test. (In the tables 2x4 means four 2-bit numbers.)
- **Growth does not speed up.** Newly solved learning problems per round: 12.6, 25.4, 18.6, 12.6, 8.3, 5.6 of 150. "Compounding" means here only that later knowledge builds usefully on earlier knowledge.
- **The way of learning never changed.** Search and the rule for choosing knowledge stayed the same, so this says nothing about a system that improves its own way of improving.
- **The worlds were built so that problems share parts.** Earlier versions of this experiment did not compound, and the design was tuned on four development worlds that are not counted.
- **Elsewhere our improvements do not compound:** [five planned tests](../five-tests-no-compounding-2026-12-29) and [the generation history](../generation-history-2026-12-28) stay valid. A study on packing problems from the same day also found shrinking gains; its rows are not published yet.
- **Known ideas:** Cartesian genetic programming with modules (Walker, Miller), automatically defined functions (Koza), library learning (DreamCoder). The code was written by an outside AI agent (Claude), not by CAIN.
- Learning cost exceeded the pot by at most 0.02%, in the last search of a run.

## Check it
`python3 -I check.py` calculates every number again from [the scores of all 45 worlds](worlds.csv) and those of the [first](control.csv) and [second](control_time.csv) control. It checks the arithmetic; it cannot show how the scores came about. The search programs are not published.
Sealed record of the test (SHA-256): 4ac79063e631b8f4e14c17449da208ae6fda4ff16cdfe209561e4199f8e7349f
