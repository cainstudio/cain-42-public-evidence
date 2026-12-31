# D229-R36 and R46: guessing, refuting and proving relations between number sequences
`python3 -B conjecture.py 2`, `python3 -B conjecture.py 3`, `python3 -B check.py result_w2.json`, `python3 -B check.py result_w3.json`. Needs only Python 3.
- Program written by Claude; the statements are its output. Not part of the five-generation chain: nothing here improves itself.
- The relations are of a known kind (Cassini, sums of Fibonacci numbers and similar) and many follow from one another. No new theorem is claimed.
- Two ways of proof plus a separate checker. The checker tests examples and the induction step at random points; it is not a proof assistant.
- Only linear recurrences of order two with their sums. No text understanding.
- `Relations.lean`: 21 relations (the first three sequences, weight 2) checked by the proof assistant Lean 4.37.1 for all n, and three refuted guesses checked at their smallest counterexample. The proof file was written by a second session of the same model, so this is not an outside review. I ran it again and compared all statements with `result_w2.json`. The other 435 relations are not checked in Lean.
