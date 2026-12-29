# Sound start test 1: does evolution still add anything when it starts from a good policy?
**Frozen before any run.** Chains 501 to 548 are new. Program: sound1.py. Fusion test 1 showed that gains over the old starting policy prove nothing, because nearly any random setting beats it.

**New start for every arm (SOUND1_START.json):** the best of the 120 random settings of meta/blind.py, found on 48 other tasks. Finding it cost 5,760 trials (120 settings, 48 tasks), the same for all arms. Its gain there is flattered by the choice.

| Arm (evolve, blind, random: 5,760 trials each; only the six population settings can change) | |
|---|---|
| stay | the new start, nothing done |
| **evolve** | archive with credit, the best evolving arm of fusion test 1 |
| blind | takes every random change, looks at no score |
| random | the start and 59 random settings on the same 96 tasks, best score wins |

**Outcome:** gain on 192 new tasks of the four known kinds, the same for all arms of a chain; 48 chains, paired, Student t.

- **Main:** evolve - stay and evolve - random, each with a 97.5% interval. **"Evolution adds something" only if both are above 0.**
- **Secondary, no verdict:** evolve - blind, random - stay, blind - stay.
- **Power:** with a spread of 0.15 per chain a true difference of about 0.07 is found in 80%; smaller ones will probably be missed.
- **Prediction, written before the run:** evolve better than stay 0.40; than random 0.20; both 0.12.
- **Rules:** nothing is read before all 192 runs exist; no chains added or removed; then `check` repeats eight. A loss is published like a win.
- **What a win would mean:** the search is worth its compute on these tasks. Not recursive self-improvement, and nothing about other kinds of task. The operator's AI agent chose the start and wrote the test.
