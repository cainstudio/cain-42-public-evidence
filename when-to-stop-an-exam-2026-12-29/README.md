# When should an exam of a new program stop? (29 December 2026)
Before a program replaces its parent, it takes an exam. Every task costs compute. We compared rules for stopping early, on recorded exam scores of our own search programs. The score of a rule: gain from good changes, minus the price of the tasks.

| Study | Result |
|---|---|
| **1. Stop when more information no longer pays** ([details](RESULT.md)) | **Mixed.** Better than a fixed exam length (+0.0028), but **no better than two simple tuned limits**, and worse than them when the noise doubled |
| **2. The same rule, learning noise and usual gain as it goes** ([details](LEARN_RESULT.md)) | **Better on 24 new runs** than not learning (+0.0034) and than the two limits (+0.0037), averaged over six situations. **In three of the six, never changing anything was still better** |

When 86% of the candidates were good, accepting everything without an exam was better as well. We had left that rival out of the plan and added it afterwards.

## Check it (Python with numpy and scipy, about a minute)
```
python3 voi.py test          # study 1
python3 learn.py test        # study 2
python3 test_voi.py; python3 test_learn.py
python3 second.py            # study 1 again, other code and other random draws
python3 second_learn.py 0 4  # study 2 again, situation 0 of 0 to 5
```

## What differs from the original folder
`records/` and `new/` hold the score differences between each candidate and its parent. The search programs and their full records are private, so **you can check the comparison of the rules, not how the scores were made**. For that reason the loading lines of `voi.py` and `second.py` changed and `learn.py make` was removed. The changed copy gives the same reports and tables as the original. Both plans were fixed in our private version control before the test records were opened; you have only our word for that.

## Limits
- Five of the six situations are artificial changes of the same 24 runs. Sudden changes were not tested.
- The mean of the recorded tasks stands for the truth. The price of a task is our choice.
- The candidates are all proposals of a search, not the winners that CAIN's exam judges. This is no reason to replace that exam.
- Textbook methods (sequential tests, value of information, empirical Bayes), chosen and written by an outside AI agent, not by CAIN. Nothing was adopted.
- The rule adjusts three numbers. **That is not self-improvement.** Independent replications: 0.

**AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL.**
