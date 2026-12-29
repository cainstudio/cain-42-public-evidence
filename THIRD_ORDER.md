# Third-order compounding intelligence: the question, and where we stand
**Third-order improvement: NOT ESTABLISHED. No planned test built for it has been run yet; [small trials](five-generation-trials-2026-12-29/README.md) showed no sign of it.** State: 29 December 2026. This page describes a goal and the little evidence there is.

## Three orders of improvement
| Order | What gets better | Example in our simulated worlds |
|---|---|---|
| O1 | the solutions and what the system knows | stored parts of solved circuits help with new ones |
| O2 | **the way it learns** | which problem comes next, what is stored, how long an attempt lasts |
| O3 | **the way it looks for better ways of learning** | how many changes at once, how many trials, when a change is accepted |

**Third order is not third generation.** A third generation can simply inherit better solutions. Third order needs a changed O3 part that finds better O2 parts than the original O3 part does.

## Status
| Capability | Status | Evidence |
|---|---|---|
| First-order improvement | supported on our own tasks | [generation history](generation-history-2026-12-28/README.md) |
| Second-order improvement | one step in one small test; not established in general | [second-order evidence](SECOND_ORDER.md) |
| Second-order compounding | NOT ESTABLISHED | [second-order evidence](SECOND_ORDER.md) |
| Five governed generations | the loop ran for five generations; see below | [signed audit report](audit-scan-13/ATTESTATION_R1_GOVERNED_LOOP_PR11.txt) |
| Third-order improvement | NOT ESTABLISHED | L3: 2 of 8 runs against 0 of 8, [could be luck](rule-search-2026-12-18/README.md) |
| Third-order gains over three generations | NOT ESTABLISHED, not tested | |
| Independent replication | 0 | |
| AGI | NOT ESTABLISHED | |

The nearest thing we have is **L3**: an improver of the improver chose a better exam by itself in 2 of 8 runs, with 3.9 times the computing. [Twelve lines](improver-lines-2026-12-28/README.md) tried three generations of better improvers; it was not shown that generation 3 is better than generation 1.

## What the five governed generations show
| Five generations of | Shown? |
|---|---|
| running the loop: proposal, approval, exam, decision, record | **yes**, in one recorded run |
| improvement | **three of five**: 0.692, 0.871, 0.890, 0.915; generations 4 and 5 were refused (reported change -0.004 and 0.000; their exam rows were not kept, so these two cannot be recalculated) |
| inheritance | **yes**: the solver in the three adopted generations, search knowledge in all five; whether that knowledge helped was not tested |
| a better way of improving, second or third order | **no** |
| approval by a person | **no**: a program signed every approval |
| signed proof that an approved job ran | **no**: the ledger has no execution records, and the receipts are not signed |
| the full chain CAIN, MCPGate, ClawX | **no**: they were not part of this run |

A second program, written by another AI session of the project, checked the raw records on 29 December: hashes, parents, signatures and the gains of generations 1 to 3 agree. [The full audit](docs/third-order-compounding/FIVE_GENERATION_GOVERNANCE_AUDIT.md). The records themselves are private. The outside AI auditor repeated the run 40 times with new random numbers; all 40 improved. Verdict: QUALIFIED, because approver, witness and engine ran on one machine.

## What comes next
A test is being prepared. Its result will be published, whatever it shows.

## Help us prove it wrong
Is this a fair definition? What would a fair test have to include? [Tell us](https://github.com/cainstudio/cain-42-public-evidence/issues). Changing O2 and O3 settings by search is a known idea (meta-learning, automatic algorithm configuration, meta-evolution); we claim no novelty.
