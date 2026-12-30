# Class E protocol, feedback study
**Ready for an independent replication. Not a Class E designation.**

## 1. Who
- A named person or organisation that CAIN does not control, with a way to reach them.
- Not a member, employee, contractor or relative of the CAIN-42 team or FIRME AI Corporation, and no AI system that we run or commission.
- Payment, shared work, shared code and any help from us are stated. Payment does not rule a replication out; hiding it does.
- Machines and accounts that only the replicator controls.

## 2. Steps
1. **Own program** from [SPEC.md](SPEC.md). Any language. An AI assistant may help if this is stated and it is not given our programs.
2. **Trial runs** are allowed on seeds that are not used later. State them.
3. **Plan first.** Publish the filled-in [plan](PLAN_TEMPLATE.md) and the hash of your program with a time stamp from an outside service (for example OpenTimestamps, Zenodo or OSF) before the first real run.
4. **Run once,** at least 60 lines, four arms. Nothing is dropped. A crash is reported and only the missing lines are run again, with the same seeds.
5. **Analyse** with your own program: F1 to F5 as in SPEC.md, section 5.
6. **Publish** everything in section 4, with your signature, in a place you control. Your public key must reach readers in a way that we do not control.

Questions to us go into public issues. Differences from the specification are allowed if they are in the plan.

## 3. Rule for the result, fixed here
| Result | Condition |
|---|---|
| **REPLICATED** | F1 and F2 both have a mean and a median above 0 and a corrected p below 0.05 |
| **CONTRADICTED** | F1 or F2 has a mean and a median below 0 and a corrected p below 0.05 |
| **NOT REPLICATED** | everything else in a complete run |
| **INCOMPLETE** | fewer than 60 complete lines, or the plan was not published first |

F1 and F2 decide, because only both together say that evidence helps. F3, F4 and F5 are reported whatever they show; they do not change the result. Different sizes of the effects are expected and are reported.

Our values, so that you can compare afterwards: F1 +1.10 [+0.98, +1.22], F2 +0.74 [+0.58, +0.89], F3 +0.31 [+0.10, +0.53], F4 -0.09 [-0.21, +0.03], F5 +0.59 [+0.46, +0.71], in points of waste.

## 4. What to publish
- the plan and its time stamp
- your program and how to start it
- `results.csv`, every row: `line,arm,cycle,world,waste_percent`, with the arms `no_feedback`, `programs`, `results_ignored`, `strategy`; cycles 1 to 8 with the world `home`, cycle 9 `foreign_1`, cycle 10 `foreign_2`
- the seeds, logs with times, and a description of the machine
- your analysis
- `SHA256SUMS` over all files
- the filled-in attestation and a signature over it

## 5. When it counts as Class E
All seven points of our [requirements](https://github.com/cainstudio/cain-42-scan15-public-evidence/blob/main/SCAN15/independence/REQUIREMENTS.md) hold, with a document for each. The replicator's result stands as published; we do not grade it, and we list it whichever way it comes out. If we doubt a point, we say which one in public.
