# Seven advisers of unequal quality: does it pay to see who errs together?
29 December 2026. Internal test; plan and programs were locked before the exam worlds were drawn.

**Known methods in a made-up world. The programs were built by an AI coding agent. This is not self-improvement.**
**The advisers are made up. None is a person and none is a language model, so this says nothing about people working with AI.**

Seven advisers answer 200 questions in four subjects. One is an expert in each subject, two mostly repeat a third, one changes without notice, one is always sure. A right answer brings 1 point, a wrong one -0.5, silence 0, and every adviser asked costs 0.02. 1,000 new worlds of each kind, intervals 99.64%.

| Planned test, points per question | Known kind | Other kind |
|---|---|---|
| Asks for the subject and goes to the proven expert, against the best adviser so far | +0.095 | +0.057 |
| Best few advisers, against the one expert | +0.055 | +0.034 |
| Pays only for useful advice, against the best few | +0.024 | +0.017 |
| **Counts less who usually errs together with one already heard, against the best usual method** | **+0.019 (+0.013 to +0.025)** | **+0.013 (+0.007 to +0.019)** |
| The same, against textbook weighting | +0.127 | +0.159 |
| Settings found by a program, against settings made by hand | +0.019 | +0.023 |
| Stated sureness and common errors, against corrected sureness alone | +0.085 | +0.086 |

All seven are supported in both kinds.

## What goes with these numbers
- **The honest size is the bold row:** about 0.02 points per question. Against a plain vote it is about 0.25, but a vote is a weak rival.
- **More was not better:** also using how sure the advisers say they are was worse than leaving it out (-0.013 and -0.007, not a planned test).
- The method cannot tell copying from the same mistake made twice.
- The world contains exactly the fault the method looks for, and both come from the same AI session. Where advisers share no errors, no lead is to be expected.
- Every method, ours and the usual ones, was tuned with 64 settings on the same development worlds.

## Limits
- One simulation; no people, no language, no real advice.
- An earlier version was dropped before the plan was locked: its advisers were nearly honest about their sureness, and three usual methods were missing.
- A second AI session drew the seed after the files were locked, and counted from the raw rows with its own program before it saw the first count. All verdicts agree. Both sessions run on the same AI model, so this is an internal check.
Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 -I check.py` compares the hashes and counts again from the raw rows (Python 3 only, a few seconds). `second_count.py` needs numpy and scipy.
New rows (needs numpy): `python advisers.py 469504658 500 200 rows1.txt`, the same with seed 264007877, then `python3 count.py rows1.txt rows2.txt`.

[PLAN.md](PLAN.md) and `tuneall.sh` are as locked, with **one change each: the name of a folder on our computer is left out.** So these two do not fit their locked hashes, and outsiders cannot check them against those. Codes such as f6865c name AI sessions; "not public" was true when the plan was locked.
