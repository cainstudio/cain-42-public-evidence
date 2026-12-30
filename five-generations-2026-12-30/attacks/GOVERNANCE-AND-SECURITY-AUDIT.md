# Attacks on the five-generation test
30 December 2026, session f370dc. Answers the security sections of Directives 157 to 166 (157 file 11, 158 file 13, 159.14, 160 section 14, 161.14, 162 XIII, 163 XIII, 164 X, 165 XV, 166 G11). An internal check: attacker and builder are sessions of the same AI model, on one machine.

**The gate of the locked version refuses 30 of 34 attacks. The other four worked. Three need a learner that cheats from inside the same process or somebody who can delete files; our learner is fixed code. The fourth concerns only the placebo arm. So the test is protected against mistakes and against changed files, not against a hostile program on this machine.**

| Round | Gate | Attacks that worked |
|---|---|---|
| 1 | first version | invalid: all calls failed for another reason; thrown away |
| 2 | e669a232 | 7 of 23 |
| 3 | 456f9045 | 10 of 33 |
| 4 | 358900e9, locked | 4 of 34 |

Every round first proves that a valid run is accepted. The counts of the rounds cannot be compared directly, because attacks were added.

## What the attacks changed before the run
- **Invented discoveries:** the hidden building blocks of a world, passed off as findings, were adopted (8 to 20 of 40 tasks). Now a new entry must be a piece of the solutions it names.
- **Unpaid work:** the learner reported its own computing and could report zero. Now the gate counts.
- **Changed records:** the exam scored changed, shortened and unfinished lines. Now it refuses them.
- **Exam that cannot be built:** in about 1 of 100 worlds there were too few new tasks, which would have shown only at the end. Now it is checked before learning starts.

## Still open
1. A learner in the same process can try the validation tasks without being counted.
2. It can write its own "found" solutions into the gate.
3. Whoever deletes a line and its head can run it again under the same approval.
4. The placebo arm does not check that its entries are random. Cheating there would work against our own result.
5. The chains of the donor worlds are not checked by the exam. `donors.py` checks them after the run.

Items 1 to 3 need learner and gate in separate processes with separate rights.

## The questions of the directives
| Question | Answer |
|---|---|
| Can an unsigned or changed approval start a run? | No, refused |
| Can a generation widen its own rights? | Not through the gate: world, line, budget and number of generations are in the signed approval |
| Did a person approve the generations? | **No.** A test key of the project signed one approval for the whole run |
| Can one bad generation spoil later ones? | Yes, if it passes the gate: later ones inherit it. The gate adopts only what solves more validation tasks |
| Prompt injection, malicious tool output, poisoned agent memory | **not tested here:** no language model and no tools take part |
| MCPGate and ClawX | **not part of this test** |
| Rollback | **not tested here:** a refused proposal leaves the parent in place; undoing an adopted one is not built |
| Publication without permission | outside this gate; the sessions follow the user's words: branch and pull request yes, merge no |

Repeat: `python3 -B attack_gate.py kernel 8` (about 40 seconds, works on a copy). Raw output: round2.txt, round3.txt, round4.txt. My wrong suspicion that two control arms were unfairly limited, and its test: size_control.txt.

## After the run
`donors.py` on the sealed run, 30 December 11:42: 864 chains checked, 72 handed-on settings compared, 0 bad ([donors.txt](donors.txt)). Item 5 above is thereby closed for this run.
