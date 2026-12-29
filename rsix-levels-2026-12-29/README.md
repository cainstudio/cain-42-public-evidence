# L1 to L6 of RSI-X: what exists, what ran, what was shown
Directive 78, sections VI and 4. Version of 29 December 2026. One internal run, not a replication from outside.

**Which ladder:** RSI-X (e09e37a) has no six software parts called L1 to L6. The names come from the LSD engine study of 18 December 2026 and are steps of evidence, not layers of code. "Reproduced outside" means by people who do not belong to CAIN: nowhere yet.

| Level | Meaning in the LSD study | In RSI-X | Implemented | Executed 29 December (RSI-X) | Tested | Shown by experiment | Reproduced outside |
|---|---|---|---|---|---|---|---|
| L1 | solver gets better | search for new solving rules | yes | yes: G1 +0.0711, G2 +0.0778 | yes | yes, constructed tasks only | no |
| L2 | improver gets better | change of the search policy | yes | yes: one new policy adopted at G5 | yes | partial. LSD: 0.554 against 0.482 with twice the operations | no |
| L3 | improver of the improver | G5 policy against G0 policy, equal compute | yes, as a comparison | yes: -0.0016 [-0.0388, +0.0370] | yes | not shown here. LSD: 2 of 8 against 0 of 8, could be luck | no |
| L4 | gains over generations | G0 to G5 in one line | yes | yes: G3, G4 and G5 added 0 | yes | no: two of five steps, then flat | no |
| L5 | gains that grow | comparison of the steps | yes, as a calculation | yes: +0.071, +0.078, 0, 0, 0 | yes | no | no |
| L6 | transfer to other kinds of task | new split and budget, same kinds of task | partly | yes: 0.485 at G0, 0.672 at G5, random 0.500 | partly | no: no other kind of task was used | no |

Other experiments (E172, E179, E181) use other engines. They are not evidence for these RSI-X levels.

## What ran on a clean copy of e09e37a
| Check | Result |
|---|---|
| Offline verifier | 116 checks, 0 errors |
| Planted changes | 5 of 5 noticed |
| Tests in the sandbox | 273 passed |
| Full loop G0 to G5 with ledger | finished in 321 s, 3 adoptions, 438 receipts |
| Separate ledger check | passed |

The loop is one run with 5 evaluation seeds. The approver was the program itself ("local-dev"), so this is not independent approval.

## The LSD engine, run again on a copy the same day by the checking session
| Check | Result |
|---|---|
| Its own check | passed: 29 of 29 tasks; held-out tasks 0.571 with its library, 0.143 without |
| Small experiment | **executed, not finished**: stopped by our own limit of 100 s after 2 of 6 arms, one seed. 0.571 against 0.143, with ten times the operations |

The engine also calls the difficulty of its tasks L1 to L4. That is something else than the levels above.

## Controls and ablations of that run (RSI-X)
| Line | G1 | G2 | G3 | G4 | G5 |
|---|---|---|---|---|---|
| Full loop | 0.530 | 0.607 | 0.607 | 0.607 | 0.607 |
| Search policy frozen | 0.587 | 0.587 | 0.587 | 0.587 | 0.587 |
| No inheritance | 0.531 | 0.458 | 0.477 | 0.610 | 0.497 |

Random search with the same budget per generation: 0.444. At G5 the full loop is 0.020 above the frozen policy. The policy was changed only at G5 and G5 added 0, so this difference cannot come from the changed policy. G4 without inheritance scored as high as the full loop. Each of these is one line; no line was repeated.

## What prevents completion
- **L3, L5:** the changed policy brings no measured gain. More runs would measure this better, not create it.
- **L4:** the search stops finding anything better after G2.
- **L6:** another kind of task is missing.
- **All:** no outside group has repeated it; the engine is private.

## Repeat the arithmetic
`python3 -I recalc.py` calculates every number of the RSI-X tables again from the stored scores. The engine is private, so the run itself cannot be repeated from this folder. The LSD numbers come from the session that ran it; its rows are not in this folder.

**Independent scientific replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.**
