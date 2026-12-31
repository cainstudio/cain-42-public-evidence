# D229-R45 (and the six capstones of R31): trying to disprove the found rules. Fixed before any chain had finished.
**Hypothesis per family (12):** the one rule CAIN's search is put forward with has a lower loss than the best established rule of the same slot.
1. Candidates: the 25 rules with the lowest recorded loss among all rules found in the gate runs of the six main chains.
2. Selection on 300 new instances: one rule per family, and the established rule with the lowest loss there. After this nothing is chosen any more.
3. **Primary: 2000 further new instances, paired difference (established minus found; above 0 = found rule better), two-sided normal test, Holm correction over the 12 families, 5%.** SUPPORTED, WORSE or NOT SHOWN.
4. Attempts to disprove it: modified, larger and adversarial instances (500 each; a win that turns into a significant loss is reported as "does not hold there"); methods outside the slot, with their computing not matched; shrinkage from the recorded to the confirmed loss (luck of the best of many).
5. Cause: every feature of the rule is replaced by its typical value, one at a time, on the same 500 instances. This intervention shows which features the gain depends on inside the simulator, nothing about the real world.
Rival explanations tested: luck of selection (3), fit to one kind of instance (4), a part without function (5). Not tested: novelty against the literature; a found rule may be known. All worlds are simulated and written by Claude; the formulas come from the search.
