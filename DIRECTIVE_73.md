# Directive 73: Compounding Intelligence Evolution
**Goal:** improve the machinery that finds, tests, combines and passes on improvements, and measure whether the changed machinery is really better. **Status: in development. No generation has been promoted.**

## Second-order improvement, defined
CAIN-42 investigates whether its improvement machinery can itself be changed to find better ways of improving, and whether those changes give measurable gains against the original machinery.

| | What changes | What is measured |
|---|---|---|
| First order | a solution or a skill | does it solve new tasks better? |
| **Second order** | the method that makes improvements | does it make better improvements than the original method, on unseen problems, with equal computing? |

## What exists
| Part | What it does | Status on 29 December 2026 |
|---|---|---|
| Generation ledger and lineage | parent, change, exam and decision in a chained record | IMPLEMENTED, TESTED |
| Candidate framework | every candidate states change, reason, expected gain and when it counts as failed | IMPLEMENTED, TESTED |
| Evaluation with 12 gates | calculated from raw rows, never typed in | IMPLEMENTED, TESTED |
| Regression control, quarantine, rollback | worse candidates are kept but never become parents | IMPLEMENTED, TESTED |
| Unseen worlds | exam worlds that no trial has used | IMPLEMENTED, TESTED |
| Equal computing | refuses unequal cost; a better cost counter is being built, because counted cost and real time differed up to threefold | PARTIALLY IMPLEMENTED |
| Meta-improver | program that changes the learner, and program that changes the improver | PARTIALLY IMPLEMENTED; pilot not finished |
| Knowledge genome | findings with source, fingerprint, ancestry and state | IMPLEMENTED, TESTED; states of knowledge kept by the AI agent, not versions of a self-improving program |
| Interaction registry | which abilities help or hinder each other | PARTIALLY IMPLEMENTED |
| Second-order experiment | changed improver against the frozen original | PLANNED |
| MCPGate and ClawX in this loop | enforcement and public evidence | PLANNED, not connected |

**Nothing here is EXPERIMENTALLY VALIDATED yet.** "Tested" means that software tests pass, attacks included; a second AI session of the project broke an earlier version in five ways, and those five attacks are refused now. It does not mean that the system improves itself.

## Generations
```mermaid
flowchart LR
  G0[Generation 0<br/>frozen baseline<br/>EXISTS] -.-> G1[Generation 1<br/>first accepted change<br/>NOT YET]
  G1 -.-> G2[Generation 2<br/>improved way of improving<br/>NOT YET]
  G2 -.-> G3[Generation 3<br/>inherits checked gains<br/>NOT YET]
  G3 -.-> GN[Generation N<br/>GOAL]
```
Only Generation 0 exists in this programme. One trial of the machinery in tiny worlds found nothing better, and its candidate was refused. An older system has [five recorded generations](https://github.com/cainstudio/cainstudio/blob/main/SCIENTISTS.md#one-closed-loop-step-by-step); three were adopted, two were not.

**To be promoted, a generation needs:** a known parent, a stated change, a signed permission, a gain over its parent and over Generation 0 on unseen worlds, equal computing, no loss in any kind of problem, and a signed check with a separate key.

## Governance
**The design:** agent proposes → CAIN decides → MCPGate enforces → authorized worker executes → independent verifier checks → ClawX preserves evidence.
**Today:** the improver cannot sign its own permission or its own check, and it stops when its budget is used. The verifier is a separate key, not yet a separate person or computer. Real keys have not been issued.

## Limits
Software of one project, written by an AI agent (Claude) under the owner's direction. Not public, so outsiders cannot check it yet. No claim of second-order improvement, of compounding over generations or of AGI. [All evidence on compounding](COMPOUNDING.md)

**Ready for the next generation when** the pilot has shown how large the second-order test must be, its plan is frozen, and the owner has signed it.
