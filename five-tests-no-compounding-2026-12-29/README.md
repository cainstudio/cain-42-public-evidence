# Five planned tests: CAIN's improvements do not compound (29 December 2026)
Does CAIN-42 get better at getting better? Five tests with plans fixed before their runs. **Answer so far: no.** Some single steps help, and learned knowledge carries over to new problems.

| Test | What won | What was lost or not shown |
|---|---|---|
| **1. G2**, 560 new packing tasks | G2 beats greedy search: 0.274 points less waste (0.186 to 0.359) | **G2 loses to G1, the version before it,** by 0.095 (0.016 to 0.175). The known rule "sum of squares" beats G2 in 554 of 560 tasks |
| **2. Compounding study**, 40 lines | New searches that start with learned knowledge do better in other packing worlds (38 of 40 lines) and on covering, a new kind of problem (32 of 40) | **All four planned gates failed:** it levels off, a plain search with fresh examples does as well, evolving the improver does not help, a finished formula does badly in other worlds |
| **3. Exam test 1**, 96 chains | A milder exam for accepting changes beats CAIN's strict one: +0.030 (+0.015 to +0.046) | Four generations equal one long run within 0.05. Accepting everything ended at least as high |
| **4. Outside test 1**, 48 chains | | **CAIN's search for its own settings loses to racing** (47 of 48 chains) **and to random search** (46 of 48) |
| **5. Sound start test 1**, 48 chains | From a good start, evolution beats random search: +0.064 (+0.027 to +0.101) | Not shown better than keeping the start: +0.025 (-0.005 to +0.055) |

## How to read it
- **Test 1:** G2 was the best of 18 rules on 30 development tasks and looked 0.27 better than G1 there. On new tasks it was worse. Mean waste: sum of squares 1.80%, G1 3.07%, G2 3.17%, greedy 3.44%, best fit 4.43%. The comparisons with sum of squares and best fit were not planned. G2 also beat our versions of the parent rules of OpenEvolve, DGM and ShinkaEvolve; these are single rules in our setting, **not those systems.**
- **Test 2:** the rule fixed before the run names this result "B. PARTIAL COMPOUNDING EVIDENCE", because single parts passed. We do not use that name without the four failed gates. Exams of the improver took 35% of the compute; 6 of 40 lines adopted a new one, and random changes did as well. The gain of generation 1 is also there where the improver never changed, so it comes from learned building blocks (looked at afterwards).
- **Test 4:** racing is our own short version of a published idea (iterated racing, as in irace), not the irace program. It was not shown better than random search. Tests 4 and 5 use different settings, so their numbers must not be compared.
- **Tests 3 to 5** measure the gain over CAIN's original search settings on new tasks of four known kinds.

## Check it
```
python3 -I recheck.py        # every number again from the raw rows, plain Python, under a minute
cd g2 && gcc -O2 -shared -fPIC -o own.so own.c && python3 score.py 0 1   # scores all G2 formulas again; needs numpy, about 20 minutes
```
Our output of the first command: [recheck.txt](recheck.txt). Of 5,760 G2 scores, 3 came out different by at most 0.038 points in our run (last digit of `exp`).

- **Frozen plans:** [G2](g2/PLAN.md), [compounding](compounding/PREREGISTRATION.json), [exam](policy-search/EXAM1.md) with [additions](policy-search/EXAM1_READING.md), [outside](policy-search/OUTSIDE1.md), [sound start](policy-search/SOUND1.md). The fingerprint of the compounding plan (107698e6...) was public in pull request 8 before that study ended. For the other plans there is no such public proof of the order.
- **Not here:** the search engines, so the searches cannot be repeated from this folder. The compounding and policy rows are shortened; each carries the fingerprint of its full record.
- **Our own checks:** 22 of 720 policy runs repeated without a difference; 5,132 compounding scores calculated again by the study's second program without a wrong one. For G2, the session that ran it repeated 110 searches from the start without a difference (its own report). The searches of the compounding study were not repeated.

## Limits
- Own tasks, own engines, one project. A program without a language model did the searching; an outside AI agent wrote the plans, chose racing, the milder exam and the good start.
- "Not shown" does not mean "no effect": small gains can be missed.
- **Independent replications: 0.** Not recursive self-improvement; at this level it is evidence against it.

**AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL.**
