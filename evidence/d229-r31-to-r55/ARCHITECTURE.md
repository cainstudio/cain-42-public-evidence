# What the tested system really contains (D229-R48, gate G1)
Read from the source on 31 December 2026. Covers the system in /root/d229-r31 only, not the protected engines or the rest of CAIN-42. All programs were written by Claude; the search chooses formulas, settings, library entries and what is kept.

| Part asked for | What exists | Where | Tested by |
|---|---|---|---|
| Core engine | evolves formulas of at most 31 nodes for one open slot | src/engine.c | src/validate.c, exams |
| Candidate generation | crossover, mutation, random formulas, library parts | src/engine.c | generation 2 |
| Evaluation and selection | race on examples, fresh examples, acceptance test on 20 repeats | src/engine.c, meta.py | generations 3 and 4, selfcheck |
| Working memory | only the population and the training examples of one search; gone afterwards. No task state, no compression, no recovery inside a search | src/engine.c | not tested as memory |
| Long-term memory | library of rule parts from other families, at most 480, with the family of origin; no contradiction check; oldest entries fall out | meta.py write_library | exam without and with scrambled library; team/learn.py |
| Attention, resources | number of examples, early stopping, team budget by results | src/engine.c, team/team.py | generation 3, team study |
| Planning, subgoals, plan repair | **not in this system.** The order of the five generations is fixed by Claude. The project runner of the R27 session is separate | - | R37, R44 |
| Self-assessment | recorded gains, acceptance interval, model that predicts gains | meta.py Learned | selfcheck |
| Learning from failures | failed trials are kept and used by the generation-5 proposer | meta.py history | old against new proposer |
| Language model, reading, dialogue | **none** | - | BLOCKED |
| Authorization | not part of the engine; it only computes and writes to its own folder. MCPGate is separate; a model of the rules is checked in extra/authorization_model.py | - | R39 |

Information flow: families -> engine -> trial results -> history and library -> proposer -> changed engine -> acceptance test -> next generation.
Whole-system parts missing for R48: working memory across steps, planning and repair, dialogue. "Integrated cognitive architecture" is therefore NOT established by this work.
