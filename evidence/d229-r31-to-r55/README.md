# D229-R31 to R55: one programme, preregistered. Results PENDING.

**What this folder is.** One experiment and nine smaller tests, all written and frozen on 31 December 2026, **before** any result existed. It is published now so that the plans cannot be changed after the numbers arrive. Most of the numbers are not here yet.

**What this folder is not.** It is not a result, not a success, and not evidence that recursive self-improvement works. AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. Independent scientific replication (Class E): OPEN. External reproduction on record: Class D (KSR-81R, signed by Darla Brown, 15 December 2026).

## The question
Does a formula-search engine that changes itself over five generations find better rules, with equal computing, on problems it has never seen?

- Score: 0 = trivial method, 1 = best established rule for the same slot.
- Main test: hidden problem families written and sealed by a second session, run by that session, on engines frozen before the families were seen.
- Unit of inference: one chain. Six independent chains.
- Verdict rule, fixed in advance: lower end of the 95% interval above 0 = SUPPORTED; upper end below 0 = HARM; otherwise NOT SHOWN.

## Status on 31 December 2026, 13:30 UTC
| Part | Status |
|---|---|
| Plans frozen, hashes recorded | DONE (`preregistration/`) |
| Six main chains (five generations each) | RUNNING, about a quarter done |
| Sealed exam by the second session | WAITING for the chains |
| Teams, learning, falsification, self-assessment, decisions, robots, biology, question choice | FROZEN and queued |
| Mathematics: conjectures, counterexamples, proofs | DONE (`mathematics/`) |
| Independent outside verification | OPEN, nobody outside has checked any of this |

## What is already finished
- **`mathematics/`**: 456 relations between number sequences, guessed from too little data, 303 false guesses refuted with their smallest counterexample, the rest proved two ways with exact arithmetic and rechecked by a separate program. 21 of them were additionally checked for all n by the proof assistant Lean 4.37.1 (`Relations.lean`, written by a second session of the same model, so not an outside review). This is known mathematics (Cassini and relatives). **No new theorem is claimed.**
- **`measured/established_rules_*`**: how the textbook methods do on the new problem families. These numbers describe the tasks, not CAIN, and show the tasks have room.
- **`measured/NEGATIVE_RESULTS.md`**: six defects and failures, including one that voided a +0.92 "win" in our own test and one problem family dropped because the textbook methods could not beat guessing.
- **`measured/authorization_model.py`**: a model of the authorization rules, 35,396 states, 0 violations with all guards, and all 8 weakened versions caught. A model, not CAIN-42's real gate.
- **`ARCHITECTURE.md`**: what the tested system really contains, including the parts that do not exist.

## Who wrote what
Claude (Anthropic model, in Claude Code) wrote the engine, the simulators, the established rules used as rivals, the plans, the exams and every checking program. The search ("CAIN") finds the formulas, decides which engine changes to try, which to keep, and what enters its library. **No language model is part of the running system.** Three sessions of the same model divided the work and check each other; that is a cross-check, **not** independent verification.

## Blocked
Anything needing a language model: reading literature, judging novelty, turning written problems into mathematics, dialogue, learning across sessions. No model is connected to CAIN, so these are BLOCKED, not failed.

## Not published here
The engine source, the improver, the team engine and the problem simulators stay private, as the project's rule requires. This folder therefore does **not** let an outsider rerun the experiment; it lets an outsider check the plans, the hashes, the mathematics and the task measurements. Reproduction instructions will follow with the results.

## Gates
Every gate of R31 to R55 that depends on the chains is NOT EVALUATED until they finish. No gate is marked PASS in this folder.
