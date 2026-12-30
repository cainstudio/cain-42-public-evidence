# Which parts of our research earned their place?
Written 29 December 2026, published 30 December. **No new test:** 90 finished tests from [the registry](../REGISTRY.md), sorted by the part they examine. It is a judgement made afterwards, not an experiment.

**Of 25 parts, 6 earned their place, 9 are mixed and 10 did not.** Simple known methods often did as well as our own: one long search, greedy search, textbook rules.

**The rule, fixed before the table was made:** EARNED = at least one planned test was won and none was not won. Mixed = both. NOT EARNED = no planned test was won. A win without a locked plan never counts as a win.

| Part | Verdict | Planned tests won | Won, not planned | Not won | What did as well, or where it holds |
|---|---|---|---|---|---|
| Methods hand solutions to each other | EARNED | 1 | 0 | 0 | one form of problem (choosing bits) |
| Choosing experiments by expected information | EARNED | 3 | 0 | 0 | a known textbook rule; small made-up worlds |
| One well chosen question to a person | EARNED | 1 | 0 | 0 | simulated answers |
| Going on after a crash (repeat only if safe) | EARNED | 2 | 0 | 0 | simulation; asks a person in 44% of missions |
| Kept examples against forgetting | EARNED | 1 | 0 | 0 | one kind of task |
| Schedules designed by evolution | EARNED | 1 | 0 | 0 | idea known since 1999 |
| Building on solved parts of earlier problems | mixed | 5 | 0 | 3 | a textbook method solves far more of these problems; no lead against 35% more computing; harm on an unseen kind |
| Checked findings handed to later cycles | mixed | 3 | 0 | 1 | strong in a small packing search; nothing in Stage 13 |
| A coordinator that chooses the method | mixed | 2 | 0 | 4 | the best single method and a simple fixed rule |
| An improver that improves itself | mixed | 2 | 0 | 12 | random settings and racing |
| Archive of different programs | mixed | 5 | 0 | 4 | simple greedy search |
| A learned way of making programs | mixed | 1 | 1 | 1 | gain very small (0.004 and 0.019); does not grow |
| Ending an exam by the value of information | mixed | 4 | 0 | 1 | two simple tuned limits, unless it learns the noise |
| Trying to refute on new data | mixed | 1 | 0 | 1 | a strict search from the beginning |
| Looking ahead by trying out | mixed | 2 | 0 | 3 | eight times the work; textbook planners equal ours |
| Several searchers side by side | NOT EARNED | 0 | 0 | 2 | one long search with the same computing |
| Memory of which method won before | NOT EARNED | 0 | 0 | 3 | a memory with mixed-up entries did as well |
| Brain-inspired memory | NOT EARNED | 0 | 0 | 1 | ordinary regression |
| Several generations instead of one long run | NOT EARNED | 0 | 1 | 7 | one long run with the same computing; in one exploratory test a single generation with HALF the computing was worse |
| Learning which kinds of change work | NOT EARNED | 0 | 0 | 4 | not learning it |
| Crossover of programs | NOT EARNED | 0 | 0 | 1 | changes without crossover |
| A learned rule for choosing experiments | NOT EARNED | 0 | 0 | 1 | the textbook rule |
| A vote among answers | NOT EARNED | 0 | 0 | 1 | no vote |
| Choosing which answers to check | NOT EARNED | 0 | 0 | 3 | helped with flights, not with stocks |
| More varied experience | NOT EARNED | 0 | 0 | 1 | less varied experience |

## Limits
- **The outcomes were known when the parts were chosen and the tests assigned.** A second AI session assigned them separately: 21 of 25 verdicts were the same, 4 differed. Verdicts at the border are a judgement.
- "Not earned" means not shown. Several of these rest on one small test.
- "Earned" mostly means "won once", in a made-up world.
- Counting tests ignores how large a gain is.
- It covers the tests known on 29 December. Later tests are not sorted in, and 80 of the 170 tests of that day fitted no part.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`tests.csv` names every test behind a verdict. `python3 -I check.py` compares each outcome with the registry and makes the table again (Python 3 only). Our output: `check.txt`.
