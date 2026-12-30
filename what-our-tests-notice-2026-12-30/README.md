# What do our own tests notice?
30 December 2026. Internal test, exploratory.

**"All tests pass" says less than it sounds. We planted small errors in copies of our own programs, one at a time. The existing tests noticed 581 of 906 (64%).**
**A known method (mutation testing). No AI model takes part in the count; the programs and tests were written by an AI coding agent. This is not self-improvement.**

| Program | Planted | Noticed |
|---|---|---|
| this repository's evidence checker, 35 tests | 172 | 108 (63%) |
| nine other small libraries of ours, together | 734 | 473 (64%); lowest 41%, highest 79% |
| **the evidence checker after repair, 67 tests** | **209** | **208 (99%)** |

Planted errors: a rule switched off, part of a condition dropped, "and" and "or" exchanged, a comparison changed, plus and minus exchanged, true and false exchanged; in the evidence checker also an alarm removed.

## What came of it
The search also led to **real defects in the evidence checker, now repaired.** We put values of a wrong kind (a number where a text belongs, for example) into every field of a good package, one at a time:

| 360 malformed packages | Refused | Accepted | Checker stopped with an error |
|---|---|---|---|
| before | 144 | **157** | **59** |
| after | 355 | 5 | 0 |

- A stop let no package through, but the guilty one was not named and the others got no verdict.
- **An "outside check" without a real name could be entered.** No published package had used this. A name with at least one visible letter or digit is now required.
- **"0 stopped" holds for these 360, not for everything.** A second look at the first repair, with 19 other odd packages, stopped it five more times (null characters, half characters, very deep nesting), and a name made of one invisible character was accepted. A third look then found the gravest one: **a text could forge an extra row in our registry, for example "externally replicated".** No published package had done this. It also found letters that show nothing and passed as a name. All of these are closed, and the tables here were counted again afterwards.
- The 5 still accepted are in [malformed_after.txt](malformed_after.txt): three empty lists, which are allowed, and two odd entries for the source revision, a small gap that remains.

All packages in this repository pass the repaired checker, as they did before.

## Limits
- **The 32 new tests were written after seeing which errors were missed.** So 99% shows that these gaps are closed, not that the tests find unknown errors.
- Not every unnoticed change is a gap: some change nothing that matters. We did not sort them, so the true rates are somewhat higher.
- Passing says nothing about whether a rule is the right one, only whether somebody would notice if it changed.
- The nine libraries are not named and only their counts are given, so that part cannot be repeated from here.
- The checker still cannot recognize results that are invented but consistent.
- A second session of the same project wrote most of the new tests and first counted 108 of 172; the program here, written separately, got the same. Both run on AI models of the same family: an internal check.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
- `python3 -I check.py` counts the tables again from the rows (Python 3 only).
- `python3 -I malformed.py d766149` and `python3 -I malformed.py here` try the malformed packages again (needs git; under a minute).
- `python3 plant.py d766149 0 1` plants the errors in the old checker again, `python3 plant.py here 0 1` in the present one (needs git and bubblewrap; a few minutes). Every changed program runs in a room without network. After a later change of the checker, "here" gives other numbers.
