# One line of advice for packing, found by search (29 December 2026)
Items arrive one by one and must go into bins at once. A program tried 4,026 simple rules on training streams and kept this one:

> **Use "sum of squares" when the commonest size is at most 10% of the last 250 items and at most 625 bins are open. Otherwise use "best fit".**

| Bins above the least possible | Familiar streams (192) | Kinds never seen before (192) |
|---|---|---|
| best fit | 5.86% | 6.39% |
| sum of squares | 7.02% | 6.38% |
| **the rule** | **4.53%** | **5.41%** |

It is as quick as best fit, and the plan was fixed before the exam. **It is not always better:** on 4,851 uniform ranges of sizes it was better in 1,752, equal in 2,197 and worse in 902. [Details and attempts to break it](compact/RESULT.md).

## Four smaller results
| Question | Answer |
|---|---|
| Does a small learner forget earlier tasks, and do ten kept examples per task help? | Yes and yes: [0.585 points forgotten; ten examples save 0.312](lifelong/RESULT.md) |
| Is a brain-inspired memory (hyperdimensional computing) better at the same task? | **No, it lost clearly.** An ordinary regression [did best of the cheap methods, and better than the learner above](paradigm/RESULT.md) |
| Can a mix of simple forecasts beat "same as now" one hour ahead, on **real** server records? | **Not shown.** [None of three planned tests was won](forecasts/RESULT.md) |
| Can a packing rule overfill a bin, or a request run without a permit? | Not in [two small models, proven in Lean](safety/README.md). The real programs are not proven |

## Check it (Python and gcc)
```
python3 -I compact/compact.py check     # 24 streams packed again
python3 -I compact/second.py sum        # recount from other packing code
python3 -I lifelong/second.py           # recount and new packing of a tenth
bash safety/mutate.sh                   # needs Lean 4.37.1
```
The raw server records behind the forecasts are not published, so that part can be read but not repeated here.

## Limits
- Simulated streams of 5,000 whole sizes, bins of 100. No real packing data.
- Both parts of the rule are known methods, and choosing a method by features is an old idea. We make no claim that the rule is new to science.
- The stronger learning rule SS\* was not tested.
- An outside AI agent wrote the plans and programs. Nothing improved itself. Independent replications: 0.

**AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL.**
