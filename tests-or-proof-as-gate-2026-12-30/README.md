# Tests or proof as the gate: tests let 5% to 54% wrong programs through, proof none
30 December 2026, Directive 174. [Plan](PLAN.md) and programs were locked before the run ([fingerprints](LOCKED.sha256)). **Known methods, made-up tasks, no language model, no CAIN-42 engine. Not self-improvement, not AGI.**

**In short**
- A program was shortened step by step, each version built on the one before. When tests alone decided, 129 of 240 end results were wrong with random tests, 18 with well-chosen tests, and still 12 when a million further random tests were added. With a mathematical proof at each step: 0. In these tasks the proof was cheap, 0.22 seconds of computing per task.
- Inputs on which a refused program failed ("counterexamples") are worth keeping. They helped within a task, over generations and, a little, in other tasks.
- **Five generations were not better than one long run** with the same search, the same number of proofs and the same way of learning. They were slightly worse, by 1.05 points.

## What was done
240 new tasks. Each is a small calculation with 32-bit numbers in 10 to 28 instructions. Goal: fewer instructions and the same answer on all 4,294,967,296 inputs. A fixed search program made 3,000 random changes per generation, for five generations. It always compared with 480 test inputs; a shorter program then went to the second check, at most four per generation.

| Way | Test inputs while searching | Second check | Shorter by | Wrong end results of 240 | Score |
|---|---|---|---|---|---|
| random | random | none | 80.0% | **129** | 38.2 |
| edges | corner values, such as the limits in the task | none | 71.7% | **18** | 67.1 |
| million | corner values | 1,000,000 random inputs | 70.6% | **12** | 67.7 |
| proof | random | proof; counterexample thrown away | 55.7% | 0 | 55.7 |
| forget | random | proof; counterexamples kept within a generation | 66.1% | 0 | 66.1 |
| learn | random | proof; kept and handed on | 69.5% | 0 | 69.5 |
| mixed | 60 other random inputs added | as learn | 69.4% | 0 | 69.4 |
| given | 60 counterexamples of other tasks added | as learn | 70.2% | 0 | 70.2 |
| cornerproof | corner values | as proof | 69.5% | 0 | 69.5 |
| **corner** | corner values | as learn | 70.5% | 0 | **70.5** |
| once | random | as learn, but one long run instead of five generations | 70.5% | 0 | **70.5** |

Score: percent of instructions saved, 0 if the end result is wrong. Random and edges have no second check, so nothing limits how many shorter programs they accept; all other ways had at most four checks per generation.

**How we know what is wrong:** every end result was compared with its task on all 4.3 billion inputs, by programs that use neither the prover nor the search. All 1,920 proven end results were right. Many wrong ones are nearly right: 41 of the 159 fail on a single input.

## The eight planned tests
Intervals are 99.4%, so that all eight count together. Forecasts were written into the plan.

| Test | Result | Verdict | Forecast |
|---|---|---|---|
| 1. wrong end results: corner values alone against proof | 18 against 0, p = 0.000008 | SUPPORTED | right |
| 2. wrong end results: a million inputs against proof | 12 against 0, p = 0.0005 | SUPPORTED | right |
| 3. score: corner - million | +2.88 (+0.68 to +5.07) | SUPPORTED | right |
| 4. learn - proof: are counterexamples useful? | +13.76 (+10.11 to +17.41) | SUPPORTED | right |
| 5. learn - forget: is handing them on useful? | +3.38 (+1.89 to +4.86) | SUPPORTED | right |
| 6. given - mixed: do those of other tasks help? (mean over generations) | +2.31 (+1.34 to +3.28) | SUPPORTED | right |
| 7. **learn - once: do five generations beat one long run?** | **-1.05 (-1.89 to -0.21)** | **CONTRADICTED** | wrong: no difference expected |
| 8. corner - cornerproof: do counterexamples help beside corner values? | +1.01 (+0.03 to +2.00) | SUPPORTED, only just | wrong: not expected |

## Read this with it
- **Tests 1 and 2 show how often tests fail, not that proofs work.** That a proof lets nothing wrong through is so by definition; the check on all inputs confirms that our prover and our translation were right.
- **Test 3 comes only from scoring a wrong program 0.** Without that the savings are the same: 70.5% and 70.6%.
- **Tests 4 and 5 depend on the limit of four proofs per generation.** Without a limit the simple way would lose less.
- **The two aids replace each other** (question of Directive 177): together, corner values and kept counterexamples gave 12.7 points less than the sum of their gains (99.4% interval 9.2 to 16.3). Described, not planned.
- **Counterexamples of other tasks were no better than textbook corner values:** -1.46 as a mean over generations (95% interval -2.04 to -0.88), -0.4 at the end (99.4% interval -1.0 to +0.3). Tasks here share the same ten building blocks; it is no transfer between fields.
- The gain per generation shrinks: 30.5, 53.4, 63.9, 68.4, 69.5% for "learn". No growing gains.

## Limits
- Shortening by random search, using counterexamples as tests, and proving with a solver (Z3) are textbook ideas. The search never changes; nothing here improves its own improving.
- Made-up tasks of four pieces from ten kinds. Real programs, language models as authors, and speed were not tested. Proof was cheap because the programs have no loops and no memory.
- A proof is only as good as its statement: here "same answer as the original". It says nothing about whether the original is what somebody wanted.
- Limits, steps and size of the tasks were chosen after pilots on other tasks, so that there was something to gain. The fingerprint of the plan was not public before the run.
- **A first run was withdrawn.** The author took the crash of a small rehearsal for a crash of the main run, moved its folder and stopped it. Its 105 rows were not used, and the author reports not having read them. The programs were then changed so that a run can be repeated exactly, and 240 new tasks were taken. The plan says so at its end. It also says "no permission to publish"; the owner gave it afterwards.
- **Checked only inside the project.** A second AI session of the same owner wrote its count and its own check on all inputs from the plan, before it saw any number: [all eight tests the same](second_count/count174.txt), and the same number of wrong inputs for all 1,440 end results that both checked. It also ran 55 rows again: [all equal](second_count/again.txt) apart from clock time. That is no independent replication.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it, or repeat it
`python3 -I check.py` runs both counts again from the raw rows and compares both checks on all inputs; its output is in [check.txt](check.txt).
To repeat the run (4 minutes on 6 processors, then about 8 for the check on all inputs): `gcc -O3 -march=native -shared -fPIC -o engine.so engine.c`, `pip install z3-solver==5.5.0`, `python3 run.py lines NEW`, `python3 run.py truth NEW 0 1`, `python3 count.py NEW`. One line of core.py differs from the locked file: a private path was removed.
