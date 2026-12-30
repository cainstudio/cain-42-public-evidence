# Directive 173: does choosing the way of working per task help?
30 December 2026. Collected from finished public tests of this project. No new planned test; one new measurement of the room, at the end. Written and checked inside the project.

**Changing course during the work helped in several tests. Choosing the method beforehand mostly did not beat one good method for everything. No test shows a system that improves its own way of choosing over generations.**

All tests used classical programs on made-up or old public data. No language model took part, so nothing here says how an AI model should choose its way of thinking.

## What was measured
| Question | Result | Verdict | Folder |
|---|---|---|---|
| **Choosing a method beforehand** | | | |
| Adapting coordinator against the best single method (minus is better) | -0.039 (-0.131 to +0.052) | not shown | [coordination-and-memory](coordination-and-memory-2026-12-29) |
| The same against plain rotation | -0.152 (-0.246 to -0.058) | supported | [coordination-and-memory](coordination-and-memory-2026-12-29) |
| Best arrangement for each kind of problem, kind told for free, against one good method | -0.106 (-0.226 to +0.044) | not shown, looked at afterwards | [right-method-per-kind](right-method-per-kind-2026-12-30) |
| Learned chooser against a simple fixed rule (cost ratio, below 1 is better) | 1.04 (0.94 to 1.16) | not shown | [designed-schedules](designed-schedules-2026-12-29) |
| Is the chooser as sure as it should be on new kinds? | +0.151 (+0.105 to +0.201) too sure | contradicted | [designed-schedules](designed-schedules-2026-12-29) |
| **Sharing out computing over several methods** | | | |
| Evolved time plans against four rivals, on new kinds (cost ratio) | 0.86 to 0.93, all intervals below 1 | supported | [designed-schedules](designed-schedules-2026-12-29) |
| Stopping a late choice makes the learned chooser cheaper | 0.77 (0.66 to 0.88) | supported | [designed-schedules](designed-schedules-2026-12-29) |
| **Changing course on the way** | | | |
| Planning again after every step against one plan | +0.482 and +0.204 points per mission | supported | [agent-in-a-grid-world](agent-in-a-grid-world-2026-12-29) |
| Looking ahead before choosing a packing rule | -0.90 and -0.97 points of bins | supported | [look-ahead-packing](look-ahead-packing-2026-12-29) |
| Choosing again every 250 items against choosing once | -0.60, but -0.27 (-0.76 to +0.23) on the second set | not shown | [look-ahead-packing](look-ahead-packing-2026-12-29) |
| **Knowing when to stop or check** | | | |
| Stopping rule that learns the noise, against two tuned limits | +0.0037 (+0.0027 to +0.0046) | supported on average; in 3 of 6 situations never changing was better | [when-to-stop-an-exam](when-to-stop-an-exam-2026-12-29) |
| Well-chosen checks against random ones | flights +3.66, stocks -0.18 | not shown in both | [which-answers-to-check](which-answers-to-check-2026-12-29) |
| **Combining parts** | | | |
| Methods that hand solutions on, against methods that do not | -0.208 (-0.344 to -0.073) | supported | [coordination-and-memory](coordination-and-memory-2026-12-29) |
| Learning and planning again together, against the sum of both | +0.114 (+0.099 to +0.129) | yes, for a reason built into the world; looked at afterwards | [two-parts-together](two-parts-together-2026-12-30) |
| Letting a model choose a structure when it lacks a part | +0.625 error (+0.488 to +0.763) | harm | [digital-twin-real-job-queues](digital-twin-real-job-queues-2026-12-30) |
| **Improving the way of choosing** | | | |
| A system that changes its own settings | -0.2 of 100 (-1.4 to +1.0) | no useful difference | [five-generations](five-generations-2026-12-30) |
| Four generations that inherit, against one long run | -0.003, 12 chains | not shown | [coordination-and-memory](coordination-and-memory-2026-12-29) |

The scales differ from row to row, so sizes cannot be compared.

## What follows
- **Simple first:** one good method for all is a hard rival. A chooser has to beat it, not only a random or rotating choice.
- **Put adaptation into the run, not before it.** Planning again and stopping a late choice helped; guessing the best method beforehand mostly did not.
- **A chooser can be too sure on new kinds.** It needs a way out, such as a time limit.

## Gates
| Gate | Mark | Why |
|---|---|---|
| G1 reconnaissance | PARTIAL | taken from the architecture page |
| G2 control plane | NOT RUN | not built |
| G3 strategy selection | PARTIAL | tested on classical methods; not better than one good method |
| G4 task decomposition | NOT RUN | |
| G5 sharing out computing | PARTIAL | time plans supported, one kind of problem |
| G6 judging its own way of working | PARTIAL | stopping rules only |
| G7 memory per task | PARTIAL | a memory of earlier problems was not shown to help |
| G8 five generations joined | NOT RUN for choosing methods | |
| G9 several cycles | NOT RUN for choosing methods | |
| G10 switched-off parts, transfer | PARTIAL | from separate tests |
| G11 attacks | NOT RUN here | |
| G12 governance | NOT RUN here | |
| G13 evidence integrity | PARTIAL | the older tests have their own checksums |
| G14 outside repetition | not claimed; count 0 | |
| G15 publication | this page; merged only after a separate yes | |

**Verdict: NOT READY.** Not produced: the 23 demanded files as separate reports. This page and the folders above answer what can be answered.

## How much could choosing per task bring here?
Little. [A measurement with the sealed libraries of the five-generation test](room-for-choosing-per-task-2026-12-30) gives the upper limit (exploratory, not planned; run twice with the same program, not counted by a second one).

| Against always using the newest library | Normal limit | A quarter of it |
|---|---|---|
| A perfect choice per task among eight ways; no real system can know this | +2.4 of 100 (1.4 to 3.3) | +5.4 (3.5 to 7.3) |
| The best of 280 fixed two-step schedules | 0.0 | -0.6 |

So we do not build a chooser for this world. Other kinds of tasks may have more room; that is not measured.

CAIN-42 is an AGI research and development platform by FIRME AI CORPORATION. AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. LEVEL E: NOT ESTABLISHED. Independent external replications: 0. Signed verifications: 3 (Amanda, paid review; Darla Brown, signed engine run; Grokbot, commissioned AI audit).
