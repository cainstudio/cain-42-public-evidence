# Proven: 50 of 60 earlier CAIN packing formulas waste bins for ever (29 December 2026)
A proof that goes against our own work. CAIN's earlier search found 60 packing formulas that see only the item and the free room. **For 50 of them, and for the known rule best fit, there is an endless stream that could be packed perfectly but on which the formula wastes a fixed share of bins for ever: 2% to 20%.** The proof assistant [Lean](https://lean-lang.org) 4.37.1 accepts all 51 cases and the general theorem behind them.

**The idea:** repeat one block of items. If the useful open bins are the same after two different rounds, everything between them repeats for ever, and so does the loss.

**Small example:** 60, 30, 20, 40, 50 in bins of 100. Every round fits exactly into two bins. Best fit opens 13 bins in every 6 rounds instead of 12.

| | |
|---|---|
| **Proven in Lean** | what follows from each rule's table of answers, for every length of the stream |
| **Measured, not proven** | that each table equals the answers of the formula program (checked in Python) |
| **Unknown** | the other 10 formulas: no such stream found in 250 tries, which proves nothing |

## Check it
Install Lean 4.37.1, then `bash check.sh` (about a minute; `LEAN=` names the program). It checks [Endless.lean](Endless.lean) and the 51 rules, lists the axioms, and offers a false theorem that must be refused. Our output: [check.txt](check.txt).

## Limits
- **Not new mathematics:** it is long known that every online packing rule loses on some streams.
- The streams were built to hurt. They say nothing about average streams.
- The formulas themselves are not in this package, only their tables, so the step from formula to table cannot be checked from here.
- An outside AI agent wrote the proofs. Nobody outside the project has read them. Independent replications: 0.

**AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL.**
