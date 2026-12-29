# Exam test 1: is CAIN's own exam too strict, and do generations equal one long run?
**Frozen before any run.** Chains 201 to 296 (96 chains) are new; nothing was run on them before. Program: exam1.py. Own tasks, numeric policies, one search engine.

**Where the questions come from (found on pilot 2, therefore not evidence):** the exam (mean above 2 standard errors) passed 14 of 48 changes, all 14 really better. Of the 34 it refused, 20 were better. An exam at 1 standard error would have passed 28, 26 of them better, none worse by more than 0.05. And raw inheritance ended level with one long run on as many different tasks, but the interval was wide.

| Arm (equal compute, 4 generations of 60 candidates or the same total) | |
|---|---|
| exam 2 | inherits only what beats the policy in use by 2 standard errors; a quarter of the compute pays for the exam |
| exam 1 | the same with 1 standard error |
| raw | inherits every result, no exam |
| flat | one run, as many different tasks as all generations together |

**Outcome:** gain over the original policy at the end, 192 new tasks of the four known kinds, the same tasks for all arms of a chain.

| Main test | Verdict |
|---|---|
| **T1** exam 1 - exam 2 | 97.5% interval above 0: the milder exam is better. Below 0: worse. Otherwise: not shown |
| **T2** raw - flat | 95% interval inside -0.05 to +0.05: equal for practical purposes. Interval wholly above or below 0: different (both can be true). Otherwise: open |

The two tests share an error rate of 0.05, half for each. Intervals: Student t over chains, paired. **Power** from the spread in pilot 2 (0.15 to 0.16 per chain): T1 finds a true difference of about 0.05 in 80%; T2 shows equality in about 85% if there is no difference.

**Secondary, no verdict:** steps that lose more than 0.05 (all arms with generations); slope of the steps per chain; exams passed; packing at the end; exam 1 - raw, exam 1 - flat.

- **What T1 means:** a better rule for accepting improvements is a change to the improvement process. A win would be one hand-made step of that kind, chosen by the operator session. It would not show that CAIN improves its own improver.
- **Rules:** no result is read before all 384 arm runs exist. No stopping early, no added chains. A crash resumes at the missing arm runs with the same programs. Before the report `check` repeats eight arm runs and compares every value.
- **Machine:** other studies run beside it. Compute is counted in evaluation units, not seconds, so this does not favour an arm.
- **Repeated judging removed:** judging a policy twice on the same tasks is skipped; values are identical (test_exam1.py, also against a record of pilot 2). The metered compute is unchanged.
