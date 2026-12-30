# Directive 118, answered from the evidence so far: can the system design a better version of its own architecture?
Report of 30 December 2026. It adds no new test; it puts finished tests beside the questions of the directive. Written by an AI session of this project and criticised by a second one: an internal check. "First look" or "exploratory" means without a locked plan. "Internal" means that the data are not public, so a reader cannot check that part.

**Recursive evolution of the architecture is NOT demonstrated; it remains EXPERIMENTAL. Nothing was built for this report.**

## What "architecture" has meant in our tests so far
Only small things: a formula, the settings of a search, or switches of a small agent. In every case people or an AI coding agent wrote the building blocks, and the search chose among them. **No test has let a system design new kinds of parts for a whole AI system,** and none uses a language model.

## Gates
| Gate | State | Evidence | What is missing |
|---|---|---|---|
| G0 inventory | PARTIAL | internal: of 46 components one imports another; four are joined only in a local loop | other languages, web services (ClawX, Agentic 75) |
| G1 knows its own abilities | Map: PARTIAL. Self-model made by the system: NOT RUN | internal: a description of 23 parts, 35 sentences checked by a program. It was written by AI coding sessions, not by the system | a self-description made by the system and compared with its measured behaviour |
| G2 invents alternatives | PARTIAL, settings only | [second order audit](second-order-audit-2026-12-29), E172: a search over six settings found a better improvement process | new kinds of parts; designs that answer a limitation found independently: no test did that |
| G3 controlled comparison | PARTIAL | [agent in a grid world](agent-in-a-grid-world-2026-12-29): parts added one at a time, 1,000 worlds of each kind. Planning again after every step helped most (+0.482); better forecasts alone brought nothing (-0.001) | the same for a system that does more than one small task |
| G4 better performance | PARTIAL, improvement process only, no carry-over | E172: +0.067 (+0.059 to +0.076), repeat +0.077. Nearly all of it in one of three wordings (+0.218; +0.012 on another; exactly 0 on the unseen one) | a gain from a different design, and one that carries over. Against it: 120 of 120 random settings beat our starting policy ([search policy studies](search-policy-studies-2026-12-29)) |
| G5 several architectures together | FAIL (advantage not shown) | [coordination and memory](coordination-and-memory-2026-12-29): coordinator against the best single method -0.039 (-0.131 to +0.052, minus is better) | |
| G6 attacks | PARTIAL | attacks on the governed loop and MCPGate, all by ourselves | attacks on a designed architecture |
| G7 no step back, formal proof | Guard: PARTIAL. No step back: NOT RUN | bounded check of the guard (internal); it covers permissions, not abilities | tests that a new design keeps every old ability |
| G8 gets better at finding better designs | FAIL (not shown) | one step in E172, from a weak start; E170, from a stronger start, found nothing. [five tests no compounding](five-tests-no-compounding-2026-12-29): the search for its own settings lost to random search in 46 of 48 chains | a test that searches over architectures and asks whether the search itself improves |
| G9 five generations inherit | NOT RUN | [five generation trials](five-generation-trials-2026-12-29): never five steps up in a row, closed without a test | a task with room for five steps |
| G10 repeated by outsiders | NOT RUN | independent scientific replications: 0 | somebody outside the project |

## What this suggests
- **No new "architecture discovery engine" yet.** In packing, random search and racing beat our search for its own settings in 46 and 47 of 48 chains. From a good start evolution did beat random search, but it was not shown better than keeping the start ([both tests](five-tests-no-compounding-2026-12-29)).
- **There may be room for a better design:** in [the grid world](agent-in-a-grid-world-2026-12-29) the finished agent scores 0.456; told the hidden rules and its position it would score 0.712. That upper value uses hidden facts, so not all of it can be reached.

**Two tests touch the question from the side and are not reported yet** (state of 30 December): one lets a program change the switches of an acting agent, one asks whether an improver of improvers does better when it is replaced by its own product. Neither searches over whole architectures. Their results will be published whatever they are.

**Open question:** does a chosen arrangement of our parts beat one long search with a textbook method, all parts together, and random arrangements of the same parts, at equal computing? Not tested.

**The states:** PARTIAL: something is shown, the rest is missing. FAIL (not shown): tried or looked for, and the hoped-for result was not found; that does not prove there is none. NOT RUN: not tested.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
