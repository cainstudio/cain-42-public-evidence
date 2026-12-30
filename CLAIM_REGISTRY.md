<!-- Written by status/build.py from the data files. Do not edit by hand. -->

# What we claim, and what we do not

Each claim has a level (how far the work got) and an outcome (what came out). The levels are not interchangeable: PROPOSED, IMPLEMENTED, TESTED, EXPERIMENTALLY DEMONSTRATED, INDEPENDENTLY VERIFIED, INDEPENDENTLY REPLICATED.
**No claim is INDEPENDENTLY VERIFIED or INDEPENDENTLY REPLICATED.** State: 2026-12-29.

| No. | Claim | Level | Outcome | Evidence | Check it | Limit |
| --- | --- | --- | --- | --- | --- | --- |
| C01 | CAIN-42 finds better programs than it started with, on its own synthetic tasks | EXPERIMENTALLY DEMONSTRATED | SUPPORTED | [open](generation-history-2026-12-28/README.md) | `python3 -I generation-history-2026-12-28/verify_generations.py` | 477 of 3,024 scored generations; tasks made by us |
| C02 | With equal compute, the learned search beats the original search | EXPERIMENTALLY DEMONSTRATED | SUPPORTED | [open](README.md) | `python3 -I check.py` | +0.0186 [+0.0139, +0.0233]; exploratory; twice the compute does better |
| C03 | Lineages improve again after inheriting an improvement | EXPERIMENTALLY DEMONSTRATED | SUPPORTED | [open](generation-history-2026-12-28/README.md) | `python3 -I generation-history-2026-12-28/verify_generations.py` | 111 generations; later gains are much smaller |
| C04 | Improvement compounds over generations | TESTED | CONTRADICTED | [open](generation-history-2026-12-28/README.md) | `python3 -I generation-history-2026-12-28/verify_generations.py` | chance of a further improvement falls from 48% to 5% |
| C05 | The improver gets better at improving (second order) | TESTED | NOT SHOWN | [open](README.md) | `python3 -I check.py` | engine: +0.0018 [-0.0008, +0.0044], 16 lineages; separate open study: twelve lines, not shown either |
| C06 | Stored knowledge helps on kinds of task it never saw | TESTED | CONTRADICTED | [open](README.md) | `python3 -I check.py` | -0.0141 [-0.0257, -0.0025], first engine, 60 pairs |
| C07 | The learned search also works on new kinds of task | EXPERIMENTALLY DEMONSTRATED | SUPPORTED | [open](README.md) | `python3 -I check.py` | +0.0146 [+0.0104, +0.0187]; the new kinds were made by us |
| C08 | No execution without authorization, everywhere | IMPLEMENTED | NOT SHOWN | [open](audit-scan-13/README.md) | - | the audit found ways around the check; one known way to adopt invented scores is open; the engine is private |
| C09 | Checked by someone outside | TESTED | PARTLY | [open](audit-scan-13/README.md) | - | an external AI auditor, commissioned by us; all published verdicts of that audit: QUALIFIED |
| C10 | Repeated by an independent group | PROPOSED | NOT DONE | [open](REGISTRY.md) | - | Class E open; Class D on record for KSR-81R, an older engine: rerun and signed by Darla Brown, independence self-declared |
| C11 | One working system made of all FIRME AI products | PROPOSED | NOT TRUE TODAY | [open](status/repositories.json) | - | the products run separately; no joint experiment exists |
| C12 | A superorganism of research engines | PROPOSED | RESEARCH GOAL | [open](SUPERORGANISM_STATUS.md) | - | a name for the goal, not a result |
| C13 | AGI | PROPOSED | NOT ESTABLISHED | [open](SUPERORGANISM_STATUS.md) | - | no evidence for it |
| C14 | An improved editor writes better targets than the first editor, at equal compute (open study) | TESTED | NOT SHOWN | [open](improver-lines-2026-12-28/README.md) | `python3 improver-lines-2026-12-28/recheck.py improver-lines-2026-12-28/results` | +0.147 points [+0.015, +0.280], p = 0.127 after correction; double compute +0.657 |
| C15 | More compute finds better programs on the same kind of task (open study) | EXPERIMENTALLY DEMONSTRATED | SUPPORTED | [open](scaling-study-2026-12-28/README.md) | `python3 scaling-study-2026-12-28/recheck.py scaling scaling-study-2026-12-28` | +1.41 points for 16 times the compute, 60 of 60 tasks; each doubling brings less |
| C16 | What this search finds also works in worlds it never saw (open study) | TESTED | CONTRADICTED | [open](scaling-study-2026-12-28/README.md) | `python3 scaling-study-2026-12-28/recheck.py scaling scaling-study-2026-12-28` | -11.38 points [-15.41, -7.80] against best fit, a simple known rule |
| C17 | Checked findings from earlier cycles make later cycles better (open study) | EXPERIMENTALLY DEMONSTRATED | SUPPORTED | [open](feedback-study-2026-12-28/README.md) | `python3 feedback-study-2026-12-28/recheck.py feedback feedback-study-2026-12-28` | +0.74 points against a memory that ignores results; knowledge is passed on, not a better way of learning |
| C18 | Learning which kinds of change work makes the search better (open study) | TESTED | NOT SHOWN | [open](feedback-study-2026-12-28/README.md) | `python3 feedback-study-2026-12-28/recheck.py feedback feedback-study-2026-12-28` | -0.09 points [-0.21, +0.03] |
| C19 | CAIN's own search found a better improvement process than its first one (E172) | EXPERIMENTALLY DEMONSTRATED | SUPPORTED | [open](second-order-audit-2026-12-29/README.md) | `python3 -I second-order-audit-2026-12-29/recalc_e172.py` | +0.067 [+0.059, +0.076], one step, weak start; exactly 0 on a wording it never saw |
| C20 | Two generations in a row beat their parent (E179) | EXPERIMENTALLY DEMONSTRATED | SUPPORTED | [open](second-order-audit-2026-12-29/README.md) | `python3 -I second-order-audit-2026-12-29/recalc_e179.py` | 4 of 4 chains; the plan required three generations, so compounding is not established; same improvement process throughout; run again with identical rows; one generation with half the computing was worse in 6 of 6 new lines, computing not separated |
| C21 | Knowledge built on earlier knowledge beats knowledge handed over once (CAIN-74-C001) | EXPERIMENTALLY DEMONSTRATED | PARTLY | [open](compounding-45-worlds-2026-12-29/README.md) | `python3 -I compounding-45-worlds-2026-12-29/check.py` | +3.2 points of 100 [+0.7, +5.6] at equal counted steps, but 0.0 [-2.5, +2.6] against a rival with 35% more computing: not separated from processor time; one kind of simulated world |
| C22 | Second-order compounding: better improvers make still better improvers | PROPOSED | NOT ESTABLISHED | [open](SECOND_ORDER.md) | `python3 -I second-order-audit-2026-12-29/recalc_e172.py` | no step beyond the first has been shown |
| C23 | Two abilities together give more than the sum of their gains | EXPERIMENTALLY DEMONSTRATED | SUPPORTED | [open](two-abilities-2026-12-29/README.md) | `python3 -I two-abilities-2026-12-29/check.py` | +10.8 points of 100 [+7.5, +14.1] in one kind of simulated world; expected, because building on knowledge alone brought nothing; first order only |

A check program shows that a number follows from the published files. It does not show that the private engine produced them.
Found a mistake? [Open an issue](https://github.com/cainstudio/cain-42-public-evidence/issues).
