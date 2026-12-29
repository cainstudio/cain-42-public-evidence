# Five governed generations: what the raw records show
29 December 2026, for Directive 76 (gates G76-02 and G76-03). Checked by an AI agent of the same project with new code. **An internal check, not an independent replication.**

**In short: one recorded run took five governed steps. Three improved the solver. It does not show second-order or third-order improvement.**

## Five generations of what?
| Five generations of | Shown? | From the raw records |
|---|---|---|
| execution | **yes, one run** | 5 exams, 53 ledger events, 30 seconds from first to last |
| inheritance | **yes** | every parent hash matches the adopted version before it: 3 solvers, 5 states of search knowledge |
| improvement | **3 of 5** | generations 4 and 5 were refused; the solver stayed that of generation 3 |
| a changing improver | **only its data** | search knowledge changed five times; no test here shows that it helped. The policy stayed at version 0 |
| second-order improvement | **no** | the project's own later repeat did not confirm it |
| third-order improvement | **no** | nothing in the run changes how the improver is improved |

## The governed run, 25 December 2026
Source: commit `e09e37a`, recorded at `018b838`, private repository cain-42-rsi-x.

| Generation | Solver | Gain on 450 new exam tasks, 95% interval | Decision |
|---|---|---|---|
| G1 | `fa68f972` to `7dbeedb4` | +0.195 [+0.177, +0.213] | adopted |
| G2 | `7dbeedb4` to `354a628c` | +0.017 [+0.013, +0.021] | adopted |
| G3 | `354a628c` to `1384b487` | +0.021 [+0.013, +0.030] | adopted |
| G4 | `5ec9d762` proposed | -0.004 (reported) | refused |
| G5 | `9fba9d5c` proposed | +0.000 (reported) | refused |

G1 to G3 are recalculated from the rows. **The exam rows of G4 and G5 are not in the package**, so those two gains cannot be recalculated from it. Intervals are over tasks within one run; they say nothing about other runs.

### Checked and correct
- 31 of 31 file hashes; the chain of 53 events; 16 approval signatures; 22 witness entries; 6 receipt hashes.
- No approval number was used twice. Every adoption has an approval, and every adopted solver has receipts for itself and its parent.
- The three recorded exams share no task.
- My checker found 10 of 10 planted changes, among them a cut ledger, a swapped parent and a changed score.

### Limits of the governance
| Limit | Meaning |
|---|---|
| **A program signed every approval** | the recording program answers "yes" to each request. No person decided anything |
| One computer, one account | approver, witness and engine are not independent of each other |
| 0 execution records | the ledger has no signed proof that an authorised job finished |
| Receipts carry no signature | their status is `NOT_CONFIGURED`; they are protected only through the ledger |
| Isolation level `VALIDATION_ONLY` | no sandbox was used; the candidates were lists of numbers, not programs |
| **No CAIN, MCPGate or ClawX in the loop** | the run's own threat model says so. The chain named in Directive 76 did not run here |

## The other "five generations", 26 December 2026
A pilot with one seed; its numbers are [on the front page](../../README.md#five-generation-pilot-26-december-2026-exploratory-one-seed-mixed). It must not be used as a second proof.
- **Its parents are parents in name only.** The program that made new candidates never received the parent; it was only the champion before. This is a search with a changing champion, not descent.
- Generation 5 was adopted by mistake: on 180 fresh tasks it was worse than generation 4 by 0.063 [0.034, 0.093]. (From the project's stored recheck, not recalculated here.)
- Its files hold no approvals or signatures. 18 of 18 file hashes are correct.

## Wording that the evidence supports
> In one recorded run, CAIN-42 completed five governed steps. Three improved the solver and two were refused. A program, not a person, signed the approvals, all on one computer. It does not show that the improver got better.

Not supported: "five generations of improvement", "fully closed loop", "five generations of second-order or third-order improvement".

## What you can and cannot check
The ledger, the exam rows and the engine are private, so nobody outside can repeat this check from here. An outside AI auditor examined the same run in Scan 13: [its signed report](../../audit-scan-13/ATTESTATION_R1_GOVERNED_LOOP_PR11.txt), verdict QUALIFIED. File counts and fingerprints of the evidence: [inventory](EVIDENCE_INVENTORY.md). Where we stand on second and third order: [third-order page](../../THIRD_ORDER.md).

**Status:** AGI not established. Recursive self-improvement experimental. Independent scientific replications: 0.
