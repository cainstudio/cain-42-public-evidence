# One published number is changed: do our own checks notice?
30 December 2026. **Exploratory:** the rules were written down before the first run ([PLAN.md](PLAN.md)), but there was no locked exam.

**Before the repair, our own check programs raised an alarm for only 79 of 192 changed numbers (41%). After it, they did for 118 of the same 192 (61%).**

Every package here has a seal, a list of fingerprints of its files. It lies beside the data, so whoever changes a number can renew it. Then only the package's own programs can notice, by counting again.

## What we did
In each package, six times: one number in the raw results, drawn by chance, got another digit. The seal was renewed, and the package's own check commands were run in a closed room without network. 32 of 46 packages could be tested. The others have no Python command, were too slow for 20 seconds, or their programs did not run in the closed room.

| | Before | After, the same changes |
|---|---|---|
| **a check raised an alarm** | **79** (41%) | **118** (61%) |
| only the printed output changed; a person would have to compare | 41 (21%) | 2 (1%) |
| nothing showed it | 72 (38%) | 72 (38%) |

**The repair:** 22 check programs now compare everything they print with the stored output and end with an error if it differs. Two packages got a small check program of their own ([1](../causal-methods-known-truth-2026-12-29/check.py), [2](../repair-questions-and-real-forecasts-2026-12-29/check.py)), because their programs ran the exams and stay as they were. No result and no raw number was changed.

## What goes with these numbers
- **The repair was made after we had seen what was missed.** So the second column shows a closed gap, not how good we are at finding new ones.
- **72 changes still show nothing.** We have not sorted them. Some of these numbers are used by no result: in [the missions](../missions-that-survive-crashes-2026-12-29) all six were running numbers of missions. A change can also be too small to move a rounded figure.
- **No check inside a package can stop somebody who also changes the page, the stored output and the program.** Against that, only an older copy helps, such as the history of this repository.
- **The first version of this measurement had a fault, found by us before publication.** `alter.py` counted a check that ran out of time as an alarm: once before the repair and six times after it. Now such a change is "undecided", and the five packages concerned were measured again in both states with 120 instead of 20 seconds. None stayed undecided. The plan is unchanged and still names 20 seconds.
- The two changes that are still only visible concern a second count that is published in a shortened form, so there is no stored output to compare with.
- One kind of change, made by the project itself. Three packages were tested with a part of their commands only.
- Nobody outside has repeated this. Written by an AI session; a second one read and tested the repaired programs.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
- `python3 -I check.py` counts the tables again from `before.jsonl` and `after.jsonl`.
- `python3 alter.py REPOSITORY 0 1 > rows.jsonl` makes the changes again in a copy (Linux, bubblewrap; about half an hour). It starts the check programs of a repository, so use one you trust. "Before" is the state of commit 2a15657.
