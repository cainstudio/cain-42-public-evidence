# When conditions change without notice: does an agent recognise the old, and admit the new?
30 December 2026. Internal test; plan and programs were locked before the seed was drawn, and the run was made once.

**Known methods on real handwritten digits with made-up changes. The programs were built by an AI coding agent. This is not self-improvement.**

An agent names handwritten digits. Without notice the conditions change: pictures are turned, mirrored, inverted or scrambled, or the answers themselves change. Later some old conditions come back. The right answers arrive three batches late. The agent may say "I do not know". Points: right +1, wrong -1, "I do not know" 0.

**Tested agent:** it keeps a model for every condition it has met, trusts the models that foretold the last answers best, and also compares the new pictures with those each model knows. All three ideas are textbook methods.

| Planned claim, 40 new streams, points per answer (99% interval) | Result |
|---|---|
| Old condition returns: looking at the pictures, against remembering without looking | +0.627 (+0.522 to +0.732) SUPPORTED |
| All: against the known rule "nearest known pictures" | +0.165 (+0.099 to +0.230) SUPPORTED |
| Old condition returns: against the known rule | +0.038 (-0.015 to +0.091) **NOT SHOWN** |
| All: against starting again after an alarm | +0.094 (+0.080 to +0.107) SUPPORTED |
| Really new condition: against saying "I do not know" to everything | -0.018 (-0.054 to +0.018) **NOT SHOWN** |

The first and the fourth only repeat what our first looks had shown; they are no discoveries.

| Agent | Wrong among the surest 80% | All | Old goes on | Old returns | Really new | Really new, a wrong answer costs 3 |
|---|---|---|---|---|---|---|
| always learns, forgets slowly | 13.7% | +0.581 | +0.754 | -0.148 | -0.294 | -0.794 |
| starts again after an alarm on errors | 10.7% | +0.636 | +0.827 | -0.245 | -0.231 | -0.849 |
| starts again after an alarm on its own doubt | 14.6% | +0.567 | +0.728 | -0.162 | -0.183 | -0.576 |
| library of older models | 9.9% | +0.653 | +0.827 | +0.008 | -0.284 | -0.946 |
| nearest known pictures | 15.6% | +0.564 | +0.638 | +0.596 | -0.108 | -0.507 |
| **library that also looks** | **5.8%** | **+0.729** | +0.831 | +0.634 | -0.018 | -0.377 |
| is told the condition | 4.3% | +0.741 | +0.836 | +0.896 | +0.172 | +0.099 |

"Old returns" and "really new" count the first five batches after the change. Left out of the table is an old condition with a small change: there the agent (+0.808) only equals the plain library (+0.806) and the alarm on errors (+0.798).

## What goes with these numbers
- **It does not know well enough that it does not know.** In really new conditions it does no better than refusing every question. If a wrong answer costs 3 instead of 1, refusing is clearly better (-0.377, -0.465 to -0.288). The price of 1 was set by hand.
- **At recognising a returning condition the simple known rule was not shown to be worse.** The lead over it comes from the rest: it fails when only the answers change (old goes on: +0.256 against +0.836), which it cannot see by its construction. For visible changes alone the lead is +0.103 (+0.044 to +0.163), looked at beside the plan; in the rehearsal with 12 streams that interval still included 0 (+0.064, -0.013 to +0.140).
- When a change that cannot be seen comes back, our agent also drops, to +0.231.
- The agent that is told the condition starts a new model for a small change (+0.107 there), so it is no upper limit in that case.
- Forecasts of the AI session, fixed before: 98, 97, 8, 97 and 3% for "supported". All five fell on the likelier side.

## Limits
- One set of 3,823 pictures, eight made-up changes, one simple learner. The 40 streams share the same pictures, so the intervals speak about new streams from this set, not about other data.
- Two numbers of the winner were set by hand; the limits of two rivals were tuned on six other streams. Winner and rivals come from the same AI session.
- In our first looks a picture could come twice within a condition, which rewards memory. A second AI session found this; it was corrected before the plan was locked. The first looks are not published here.
- No language model, no permission step, no CAIN-42 engine took part. Nothing here is a generation that improves the next one.
- A second AI session attacked the plan, drew the seed after the files were locked, and counted with its own program, fixed before the seed, before the counts were exchanged. All verdicts agree. Both sessions run on the same computer and on AI models of the same family, so this is an internal check.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 -I check.py` compares the hashes and counts again from the raw rows (Python 3 only, a few seconds). `second_count.py` is the program of the second session; it needs scipy.
New rows need numpy and the file `optdigits.tra` (Optical Recognition of Handwritten Digits, Alpaydin and Kaynak, UCI Machine Learning Repository). It is not included here; its SHA-256 is in `locked_before_the_seed.txt`. Then `python3 exam.py optdigits.tra 1594611701 0 10` gives the first ten streams. Other computers may give slightly different last digits.
`run.sh` is not included because it only names folders on our computer; in the list of locked hashes one folder name is left out. Codes such as f6865c name AI sessions.
