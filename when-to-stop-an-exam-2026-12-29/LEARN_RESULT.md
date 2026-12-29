# Learning the noise while running makes the exam rule better, but it still loses where changing nothing is best (29 December 2026)
Plan, settings and forecasts fixed in commit 498bd95 before the 24 new runs existed. One evaluation. 24 seeds, 40 decisions each, 16 repeats, price 0.0003 per task.

| Net value per decision | learning | same rule, not learning | two tuned limits | tuned fixed exam | never change |
|---|---|---|---|---|---|
| as recorded | **+0.0038** | +0.0032 | +0.0027 | -0.0002 | 0 |
| noise x0.4 | **+0.0130** | +0.0126 | +0.0109 | +0.0088 | 0 |
| noise x1.5 | -0.0015 | -0.0029 | -0.0021 | -0.0048 | **0** |
| noise x3 | -0.0015 | -0.0078 | -0.0093 | -0.0109 | **0** |
| gains -0.15 (3% good) | -0.0018 | -0.0029 | -0.0048 | -0.0080 | **0** |
| gains +0.15 (86% good) | +0.0823 | +0.0713 | +0.0742 | +0.0682 | 0 |

| Planned test, mean of the six worlds | Difference (98.3% interval) | Seeds | Verdict | Forecast |
|---|---|---|---|---|
| L1 against not learning | +0.0034 (+0.0030 to +0.0039) | 24 of 24 | better | 0.5 |
| L2 against two tuned limits | +0.0037 (+0.0027 to +0.0046) | 23 of 24 | better | 0.4 |
| L3 against never change | +0.0157 (+0.0112 to +0.0203) | 24 of 24 | better | 0.7 |

**Second program** (plain Python, own order and exams): +0.0031, +0.0032, +0.0154. L1 and L2 also stay positive when any one world is left out.

## What does not hold
- **In three of six worlds never changing anything is better.** Learning cuts the loss, it does not remove it: it pays for looks from which it learns that looking does not pay.
- L3 comes mostly from the world with many good candidates. Without it: +0.0024, better in only 14 of 24 seeds.
- In that world **accepting everything without an exam is better still** (+0.1057 against +0.0823, 24 of 24 seeds). This rival was missing in the plan and was added afterwards. In all other worlds it loses clearly.
- In the unchanged world the gain is small, and the second program does not confirm it against the rule without learning (+0.0034 for both).
- Forecast wrong: the version that learns fast is not worse than the chosen slow one on average (+0.0171 against +0.0157). Tuning on old records picked too slow a speed for these worlds. No planned test, so no claim.

## Limits
Five of the six worlds are artificial changes of the same 24 runs, and each stays the same during a stream; sudden changes were not tested. The mean of 64 recorded tasks stands for the truth. Level 2 candidates only, not the winners that CAIN's exam judges, so this is no reason to replace CAIN's exam. Textbook methods (empirical Bayes, sequential tests), chosen and written by the AI agent, not by CAIN. The rule learns three numbers; it does not improve itself. Nothing was adopted.
AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. Independent external replications: 0.

Repeat: `learn.py test`, `test_learn.py` (numpy, scipy); `second_learn.py 0 4` to `5 4`, then `after.py` (plain Python).
