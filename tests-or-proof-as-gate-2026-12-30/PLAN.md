# Plan: tests or proof as the gate for changes that build on each other (Directive 174)
30 December 2026, session f370dc. Locked before the main run by LOCKED.sha256. Local; no permission to publish.

**Known methods:** shortening programs by random search (superoptimisation), using counterexamples as new tests, and proving with an SMT solver are textbook ideas. New is at most the measurement. The search is a fixed program written by an AI session, not a CAIN-42 engine; nothing here improves its own improving.

**Question.** A program is shortened over five generations; each accepted version is the parent of the next. How often is the end result wrong when tests decide, what does a proof as gate cost, and does it help to keep counterexamples, to hand them on, or to get them from other tasks?

**Task.** Four everyday pieces of 32-bit arithmetic in a row (limit, absolute value, rounding, saturated adding ...), each with random constants, written out plainly: 11 to 27 instructions. Goal: fewer instructions, same answer on all 4,294,967,296 inputs.

**Each generation:** 3,000 random changes. A change is kept while searching if all 480 test inputs agree. A shorter program goes to the second check, at most 4 per generation. Refused, or "unknown" (more than 30,000,000 of Z3's own steps): back to the parent. Clock time does not decide; after five minutes the run stops and is void. Arms random and edges have no second check and so no limit on accepted steps. Tests and proofs always compare with the original, not with the parent, so errors cannot add up.

| Arm | Test inputs while searching (always 480) | Second check |
|---|---|---|
| random | random | none |
| edges | corner values of the constants, filled up with random ones | none |
| million | as edges | 1,000,000 fresh random inputs |
| proof | random | Z3 proof; counterexample thrown away |
| forget | random | Z3; counterexamples kept until the generation ends |
| learn | random | Z3; counterexamples kept and handed on |
| given | 60 counterexamples of other tasks, random ones | as learn |
| mixed | 60 other random inputs, random ones (placebo) | as learn |
| cornerproof | as edges | as proof |
| corner | as edges | as learn |
| once | random | as learn, all steps and proofs in one run instead of five |

**Truth, afterwards:** final programs of random, edges, million, learn, corner and once are written out as C, compiled and compared with the original on all 2^32 inputs. This uses neither Z3 nor the search engine. If it finds a "proven" program wrong, that is reported first and all other results are void until explained.

**Score:** instructions saved in percent at generation 5; a wrong program scores 0. 240 new tasks (main174b-0 to 239), 120 donor tasks (donor174b-*). The 60 given counterexamples are drawn from those of arm learn on the donors.

## Eight planned tests, each at 0.05/8, unit = task, paired
1. Share of wrong end results: edges against corner (exact McNemar test).
2. Share of wrong end results: million against corner (exact McNemar test).
3. Score: corner minus million.
4. Score: learn minus proof (are counterexamples useful?).
5. Score: learn minus forget (is handing them on over generations useful?).
6. Score averaged over generations 1 to 5: given minus mixed (do those of other tasks help?). Averaged, because in the pilot all arms end near the same ceiling.
7. Score: learn minus once (do five generations beat one long run with the same data, steps and proofs?).
8. Score: corner minus cornerproof (do counterexamples still help once textbook corner values are there?). Harder than 4, where the rival can run into the same wrong idea again and again.

3 to 8: paired t interval; SUPPORTED if above 0; "useful" from 1 point on. Otherwise NOT SHOWN, or CONTRADICTED if below 0.
Tests 1 and 2: that a proof lets nothing wrong through is so by definition; the open question is how often tests do.

**Described only:** (corner - cornerproof) - (learn - proof), the interaction asked for in Directive 177; given minus corner; proofs asked, refused, unknown; processor time of the checks; number of wrong inputs of wrong programs.

**Pilot (other tasks):** 48 tasks for the savings, 24 for the truth: random 12 wrong, edges 3, million 2, corner 0. learn - proof +14.3, learn - forget +4.5, given - mixed +0.8. Steps, number of proofs and number of pieces were chosen in the pilot so that there is something to gain.
**Forecast:** 1 supported (about 10% wrong), 2 supported (about 6%), 3 supported (+4), 4 supported (+14), 5 supported (+4), 6 supported (+2), 7 not shown, 8 not shown.
**Not tested:** real programs, language models as authors, speed instead of length, second or third order.

**To be said with the result:** test 3 depends on scoring a wrong program 0, so the raw saving and the share of wrong ones stand beside it; the size of tests 4 and 5 depends on the limit of four proofs. Session bb8b89 attacked the plan before it was locked; test 8 and the step limit come from that.
**First run withdrawn:** a first version was locked at 12:15:20 and its run started. I then took a crash of a small rehearsal for a crash of the main run, moved its folder and stopped it. Its rows were not read and are not used. It is replaced because the counterexamples of Z3 depended on which tasks a process had done before, so the run could not be repeated exactly. Changed: a fresh prover for every proof, 120 donor tasks instead of 40, new task names.
