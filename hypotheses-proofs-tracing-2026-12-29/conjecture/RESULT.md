# From pattern to proof: result

**The program found 527 patterns by itself, reduced them to 93, and wrote 93 proofs that Lean accepts.** All are old mathematics (relatives of Fermat's little theorem). Example: n^13 + 389 n is divisible by 390 for every whole number n; that is the same as saying 390 divides n^13 - n.

| Step | Count |
|---|---|
| sentences possible | 12.4 million |
| hold for n = 1 to 6 | 527 |
| refuted between 7 and 10,000 | 0 |
| left after dropping what follows from another | 93 |
| accepted by Lean, standard axioms only | 93 of 93 |

**The forecast "most patterns are false" was wrong: none was.** Six values already pin these sentences down, so the hunt for counterexamples had nothing to do. A run added afterwards looks at n = 1 to 3 only: 4 of 531 patterns were false, all caught at n = 5 (example: n^13 + 45 n^2 and 46), and Lean refused all four.

**Limits:** one narrow family of sentences where the remainder of n decides everything, so a proof always exists for a true one. The AI agent chose the family and the proof idea; the program chose the sentences and wrote the proofs; Lean checked them. No new mathematics, no open problem, no literature search. `python3 -I conjecture.py run`, `lean`, `short`; `LEAN=` names the Lean program.
