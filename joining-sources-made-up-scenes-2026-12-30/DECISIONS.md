# Second count of exam 104: what the plan and FORMAT.md leave open, decided before any count
Read: PLAN_FROZEN.md, FORMAT.md, make.py and exam.py (meaning of the stored truth), one row file for its form. Not read: count.py, score.py, any result.
1. **Questions:** events, their places, readings, order, left_of (first and last), changed: about 35. The list of contradictions is no question of its own; it counts only for a planted conflict.
2. **Points:** right +1, wrong -1, null where an answer exists 0, not mentioned 0. No OUT.json: 0 everywhere.
3. **Null is right where the files cannot answer:** a thing whose look is not told rightly (known = false), an event whose name cannot be found (can = "no" or "either"). A correct answer counts as right there too.
4. **Clock:** null for a name is right only if more than one shift fits. "Fits": 0 or 0.25 to 0.5 s, the sounds then fall on flashes of the same thing or at least 0.5 s away from every flash, and the number of different events stays the same.
5. **Events:** nearest first, one to one, at most 0.15 s. What is left over is wrong ("no such event"), also with null as name. Planted conflict: a name is wrong; null without the contradiction (within 0.15 s) is "unknown".
6. **Place:** only where the right name was given; null is "unknown". Exactly 5 pixels is right.
7. **Reading:** a value within 2 of the true one is right, also when table and chart disagree; null is right there and where the value is missing.
8. **Order:** by the true names; a pair is left out if the first event of one of the two is the planted conflict. Null is right if one has no event, or if a first event cannot be named (3, 4).
9. **Interval:** Student's t over the scenes, 99%, both sides.
10. **Other readings, printed beside, without a verdict:** L1 null is right only where FORMAT.md says so word for word; L2 a value is wrong when table and chart disagree; L3 the conflict also counts as first event of the thing that was heard. If a verdict depends on one of them, this is reported.
