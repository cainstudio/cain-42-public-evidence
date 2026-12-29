# From pattern to proof: a small program that does the whole path (Directive 43), written before the run

**Sentences the program may write:** "for every whole number n, n^a + c n^b is divisible by m", with m from 2 to 400, 1 <= b < a <= 13, 1 <= c < m. That is 12.4 million sentences.
1. **Pattern:** keep a sentence if it holds for n = 1 to 6.
2. **Counterexample:** look for the first n from 7 to 10,000 where it fails; keep it with the sentence.
3. **Leave out what follows:** drop a survivor if the same a, b, c already hold for a multiple of m on the list.
4. **Proof:** write a Lean proof for each survivor. Only what Lean's kernel accepts is called a theorem. Lean must also refuse twenty refuted sentences.

**Measured:** share of patterns that were false; how far one must count before they fail; share of survivors proven.
**Forecast of the AI agent:** most patterns are false (0.5); every survivor is proven (0.95).
**Not new mathematics:** these are consequences of Fermat's little theorem and its relatives, known for centuries. The form of the sentences and the proof idea (only the remainder of n matters) come from the AI agent.
