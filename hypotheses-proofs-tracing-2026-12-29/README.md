# Can a program check its own ideas? Three small tests (29 December 2026)
| Test | Result |
|---|---|
| A program writes hypotheses about packing and tries to refute them on new data | **Mixed.** 10.3% of its findings were false, against 17.9% when it reports everything that looks significant. One strict search in all the data did better: 5.3% false, and more true findings. [Details](science/RESULT.md) |
| A program finds number patterns and writes proofs | Lean accepted **93 of 93**. All are old mathematics, relatives of Fermat's little theorem. [Details](conjecture/RESULT.md) |
| A program looks for every number of our result pages in the saved reports | It finds **87% of planted one-digit errors**. It also showed that 35 numbers on two of our pages had no saved report in their folder; we made those reports again. [Details](trace/RESULT.md) |

**Why the first program lost:** of its 134 false findings, 98 came from a flaw in our design. It tested the exception on new data, but not the general rule that the exception is compared with.

## Check it (Python and gcc; Lean 4.37.1 for the proofs)
```
python3 -I science/science.py report        # table and planned tests from the raw rows
python3 -I science/second.py                # truth decided again with other code
python3 -I conjecture/conjecture.py run     # writes found.json again
LEAN=/path/to/lean python3 -I conjecture/conjecture.py lean
python3 -I trace/trace.py plant
```
The tracing numbers are for 12 pages of our working copy, not all of them public. Run here, the program sees only the pages of this folder and its counts differ. Our output is in [plant.txt](trace/plant.txt).

## Limits
- Simulated packing streams, one narrow family of number statements; tracing finds copying errors, not wrong ideas.
- The plan for the number patterns was written before the run but not saved in version control before it.
- The programs choose among sentences whose form an outside AI agent gave them. The agent also wrote the plans and the programs. No new kinds of questions, no new mathematics, no scientific discovery.
- That new data or strict limits protect against false findings is textbook knowledge.
- Nothing improved itself. Independent replications: 0.

**AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL.**
