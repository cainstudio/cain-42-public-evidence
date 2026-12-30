# Class E kit: replicate a CAIN-42 result independently
**Status: open call. Class E has not been reached, and this kit is not a result.** CAIN cannot award it to itself: it needs somebody we do not control, working with their own program.

**The claim to test:** in a small open search for bin-packing rules, findings that were checked and handed on made later search cycles better, and it was the evidence that helped, not only the extra starting material ([feedback study](../feedback-study-2026-12-28/README.md)).

**What a success would mean:** this one result holds in independent hands. It would be Class E **for this study only**. It would not show second-order improvement, RSI or AGI, and it says nothing about the private engines.

## Start here
1. Read [CLASS_E_PROTOCOL.md](CLASS_E_PROTOCOL.md): who can do it, the steps, the rule for the result.
2. Write your own program from [SPEC.md](SPEC.md). Please do not read or copy our programs before your result is published.
3. Fill in [PLAN_TEMPLATE.md](PLAN_TEMPLATE.md) and publish it with an outside time stamp **before** the first real run.
4. Run at least 60 lines with your own seeds. Our program needs about 90 minutes of processor time.
5. Write your results as `results.csv` and analyse them with your own program. [check_submission.py](check_submission.py) can then compare the arithmetic and look for missing rows.
6. Fill in [ATTESTATION_TEMPLATE.json](ATTESTATION_TEMPLATE.json), sign it, and publish everything in your own place.
7. Tell us in an [issue](https://github.com/cainstudio/cain-42-public-evidence/issues). **A result against us is published just like one in our favour.**

## Three things that are not the same
| What | Counts as |
|---|---|
| Your own program, written from the specification, your seeds, your machines | can become **Class E** |
| Our program, run by you with new seeds | **controlled re-run**, listed separately ([how](CONTROLLED_RERUN.md)) |
| An audit that we commissioned, such as Scan 23 | **audit** |

## Does the specification work?
We tested it on 30 December 2026: a second program in C, written to SPEC.md, 60 lines, new seeds, nothing dropped. **This is our own readiness test, not a replication:** the same project wrote it, after reading the first program.

| | Published study | Readiness test |
|---|---|---|
| F1 | +1.10 [+0.98, +1.22] | +1.15 [+1.03, +1.27] |
| F2 | +0.74 [+0.58, +0.89] | +0.81 [+0.65, +0.97] |
| F3 | +0.31 [+0.10, +0.53] | +0.36 [+0.16, +0.56] |
| F4 | -0.09 [-0.21, +0.03] | +0.02 [-0.11, +0.14] |
| F5 | +0.59 [+0.46, +0.71] | +0.58 [+0.45, +0.71] |

All rows are in [readiness_test_results.csv](readiness_test_results.csv). We leave the C program out so that nobody copies it by accident (SHA-256 `94424e67af57f42b2c38786abc4661ec4c0ce550627e2a488ee42827ef88cce4`); we will publish it after the first outside result.

The rules behind this: [when we count an independent replication](https://github.com/cainstudio/cain-42-scan15-public-evidence/blob/main/SCAN15/independence/REQUIREMENTS.md).

**Changed on 30 December 2026, after Scan 23:** the first version of this kit pointed at the [inherited step size](../inherited-step-size-2026-12-30) study, a negative result, and allowed Class E with our own program. That contradicted our requirements. The auditor has not seen this version.
