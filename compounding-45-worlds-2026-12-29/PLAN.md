# Does knowledge compound? Plan of the real test, fixed on 29 December 2026 before any of its worlds was opened

**Question.** At equal computing power: is knowledge that was gained with the help of earlier knowledge worth more than knowledge handed over only once?

**Problems.** Logic circuits (and, or, nand, nor) that must give the right answer for every input. A world has one layout (four 2-bit, three 3-bit or two 4-bit numbers), 150 learning problems and 40 exam problems; each asks one yes/no question about small calculations. No two problems of a world are equal, also not after reordering or negating inputs or negating the answer (a fingerprint that never misses equality; it may drop a few different ones).
**Search.** Cartesian genetic programming, 1 parent and 4 children (Miller). **Knowledge** = all functions inside solved circuits; a new problem gets the ten that say most about it as extra inputs. Choosing them, adding to the memory and shrinking solved circuits are paid from the same pot.

**Arms, each with 1.8 billion gate evaluations for learning and 20 million for each exam problem:**
| Arm | Knowledge is handed over |
|---|---|
| growing | after each of 6 rounds |
| half | once, at half time |
| early | once, after a sixth |
| none | not while learning, only for the exam |
| random | memory of the same size from random circuits, for the exam |
| round 3 | growing arm stopped after three rounds (half the pot) |
| direct | nothing learned, its share of the pot (45 million) added to each exam problem |
Rivals get attempts that become longer and longer within a round, which suits them; at the end all arms may use all their own solutions in the exam.

**Tests** (share of problems solved, growing against the other arm, 45 new worlds, 15 for each layout, 99% intervals by guard.py):
T1 exam against half · T2 exam against early · T3 exam against none · T4 exam against random · T5 learning problems solved against half · T6 exam against round 3 · T7 exam against direct.

**Verdict, fixed now.** "Compounding shown in this kind of world" only if T1 to T5 all hold. T6 and T7 are always reported beside it. The exact sentences are in verdict.py. A world that fails stays in the count as missing; more than 5% missing: no verdict.

**Forecast:** T1 0.85, T2 0.97, T3 0.85, T4 0.97, T5 0.95, T6 0.7, T7 0.75; all of T1 to T5: 0.75.

**What development showed (4 worlds, seeds 320, 321, 322, 324):** the growing arm was better in all four (exam: +5.3 of 40 against half, +10.5 against early, +5.3 against none). Earlier versions did not compound: passing on small building blocks had no room (even ideal blocks reached only 31 to 35%), and a first memory test against weak rivals is not used. Development seeds are below 400, the test uses 10000 to 10044.

**What it cannot show.** The worlds are built so that problems share parts; that is where compounding can happen at all. A win says nothing about other fields, real tasks or language models. It is not an improving improver: the search and the rule for choosing knowledge stay the same. So it is no proof of recursive self-improvement or AGI. Gains per round may still shrink; "compounding" here means only that later knowledge builds usefully on earlier knowledge. Known ideas: Cartesian genetic programming with modules (Walker, Miller), automatically defined functions (Koza), library learning (DreamCoder), feature construction by information gain. The code was written by an outside AI agent (Claude), not by CAIN. Independent external replications: 0.
