# Deviation from the locked plan, written before any score existed
30 December 2026, 11:4x UTC. All 864 lines ran and were sealed. The exam then stopped with "no new task left"; no row was written and nobody has seen a score.
**Cause, our mistake:** the check before learning looked only at depth 1. We thought deeper tasks could not run out. Each depth has at most 256 different programs, and fewer if hidden units happen to be equal. In world main157-26 depths 4 and 5, in main157-41 depth 5 had come up completely in training and validation.
**Repair:** same chains, same salt, same tasks. A depth without any new task is dropped in that world, for all arms alike; the score is the share solved of the remaining tasks. No world is left out, as the plan demands.
**Sensitivity, fixed now:** all planned numbers again without these two worlds (46). If a verdict differs, both are reported and the more cautious one counts.
**Also lost:** processor times per line (they are written after the exam). Operations are in the chains; processor times are quoted from the pilot only.
Changed programs: `experiment/exam_repaired.py`; `experiment/count_repaired.py` = count.py, able to read missing depths and to leave out worlds. Kernel, plan and chains unchanged.
A third session's attack had named this kind of crash before the lock; our fix for it was incomplete.
