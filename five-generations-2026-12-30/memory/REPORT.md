# Does a memory of our finished tests foresee how another test will turn out?
30 December 2026. An AI session of this project wrote the plan, the program and this page. The plan was fixed before the first forecast was computed (FROZEN.sha256), but the author already knew many of the results, so this is a first look. A second session counted the main result with its own program and agrees that no useful gain is shown: -0.0034 (-0.0086 to +0.0018); 12 usual forms of the method gave -0.0034 to -0.0047.

**No useful gain was shown.** The memory's forecasts were hardly better than the average of the other packages: Brier score -0.0040 (95% interval -0.0100 to +0.0017; minus is better). The plan called -0.02 useful.

## What was done
- 236 finished tests from 59 published packages. 110 were supported, 126 were not shown or contradicted.
- For each test the memory saw only the tests of the other packages. It weighted them by how alike the questions are worded.
- The comparison is the share of supported tests in the other packages, which needs no memory of single tests.
- **Even this small difference means less than it seems.** One fixed number for all tests, their overall share of 47%, scores 0.2489. The memory scores 0.2488. That fixed number is only known afterwards.

| Forecast | Difference in Brier score against the average (minus is better) |
|---|---|
| memory of similar questions (planned main result) | -0.0040 (-0.0100 to +0.0017) |
| the same memory, against a memory with mixed-up outcomes | -0.0053 (-0.0113 to +0.0005); second count -0.0045 |
| short rule: how strong is the opponent in the question? | +0.0054 (-0.0016 to +0.0135) |
| memory of earlier days only (213 of 236 tests; those with fewer than 20 earlier tests left out, a rule in the program and not in the plan) | +0.0003 (-0.0049 to +0.0053) |

**Would it have saved work?** Had we skipped the third of tests that the memory rated lowest, we would have lost 33 of 110 supported results (30%), and 37 (34%) with the form of the second count. By chance it would be about a third, so nothing was saved. With the short rule we would have lost 54 (49%), more than the third expected by chance; this was only described, without an interval.

## What it means
- **Memory, 158.7:** a full record of our tests, used this way, does not say which test is worth running. A short rule made from it (159.7, compressed memory) did not either.
- **It does find repeats.** The most similar pairs were real ones: "Are four generations better than one long run?" was asked in three packages under different names. Before a new test, looking for such a question is worth it.
- **Choosing the next experiment, 158.8:** older planned tests are the evidence. Choosing by expected information found causes sooner than chance (error -0.0133, -0.0193 to -0.0072), and a learned rule was not shown better than the textbook rule (+0.0048, -0.0012 to +0.0108). Choosing by evidence beat a fixed schedule by +0.0061, less than the 0.01 called worthwhile, and plain greedy choice did as well.

## Limits
- The questions were written down after the tests, partly by sessions that knew the outcome. Wording can give an outcome away, so even a gain would have been an upper limit.
- One simple kind of memory (shared words). A language model as reader was not tested.
- The tests are not a random sample, and most are of 29 December, so "earlier days only" says little.

Run it: `python3 run.py` (standard library only, about a minute).
