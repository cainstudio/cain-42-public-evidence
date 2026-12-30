# How the five generations are joined
Covers the technical contracts, the kernel, the feedback loop, the benchmark and the evidence format asked for in Directives 157 to 166. Everything here is code that ran (`kernel/`, about 300 lines), not a plan. It is a research instrument for made-up tasks, not the CAIN-42 product and not connected to MCPGate, ClawX or CAIN Studio.

## Contracts
| | Gets | Gives | May not | Fails when | Counts as success |
|---|---|---|---|---|---|
| **G1 solve** `world.Solver` | input/output examples, library, operations limit | a program, or nothing | see the hidden program | limit reached | program is right on 32 further inputs |
| **G2 improve** `loop.mine` | programs G1 found, settings | a proposed library, each entry with the tasks it came from | bring an entry that is not a piece of those programs | refused by the gate | more validation tasks solved than the parent |
| **G3 improve the improving** `loop.vary` | settings of G2 | a second proposal with changed settings | judge its own proposal | settings out of range | its proposal wins, and lines that keep it end higher |
| **G4 hand on** `gate.Chain` | two proposals | the next generation, or the parent again | believe a score it did not measure | any check below | next generation starts from it |
| **G5 examine** `exam.py` | sealed chains | scores on new tasks | write into a chain or give scores back | chain cut, changed or unfinished | what the plan says |

## One round
practice (G1, run and counted by the gate) -> cut out pieces (G2) -> same with changed settings (G3) -> gate measures parent and both proposals on 50 validation tasks -> adopt only if more are solved -> next round starts from that. After five rounds everything is sealed; only then the exam's random numbers are drawn.

**What is remembered of failures:** every refused proposal stays in the chain with its settings and score. Nothing uses these records later; that is not built.

## What the gate checks
Grant: Ed25519 signature, hash of the code, arm, world, generations, operations limit (whole positive numbers only), one run per line. Library: real programs only, no duplicates, no entry that does nothing. Origin: each new entry must behave like a piece of the solution of every task it names; inherited origins may not change. Settings: finite, in range, first proposal unchanged. File: read again before each step and compared with the head noted elsewhere. No match: refused.

**Limits.** Learner and gate run in one process under one administrator: code that wants to cheat can go around the gate. The key was a throwaway TEST key; no person approved single generations. A valid hash shows that bytes are unchanged, not that the science is right.

## Evidence format
| File | Holds |
|---|---|
| `grant.json`, `.sig`, `test.pub` | what was allowed, signed |
| `chains/<world>-<kind>-<arm>.jsonl` | one row per generation: parent hash, library, origins, settings, scores of parent and proposals, refused proposals, operations so far, code hash, hash of the solutions |
| `solutions/...` | the programs G1 found, so that origins can be checked |
| `SEALED.json` | last hash of every line, then the exam's random salt, hash of the public key |
| `exam.jsonl` | one row per line and generation: solved, per depth, operations, hash of the chain row |
| `times.json` | processor seconds per line |
A second session wrote its own verifier from this format, without our code.

## Why no larger kernel
Directive 157 asks whether a "Compounding Intelligence Kernel" with 14 duties is needed. For this question it was not. Objective setting, hypothesis writing and research planning were done by AI coding sessions and are not in the code. No message bus, shared state file, orchestrator or research council was built either (163, 165): nothing measured here needed one.
