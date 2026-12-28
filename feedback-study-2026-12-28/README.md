# Does what one cycle learned help the next? Feedback study, 28 December 2026
**Complete: plan, code, every raw result.** A small open search, not the CAIN-42 engine. No language model, no adoption in CAIN-42. The plan was fixed before the first real run (`PLAN.md`, `FROZEN.sha256`).

**Result: yes, checked findings from earlier cycles made later cycles better, and it was the evidence that helped, not only the extra starting material. Learning *how* to search did not help.**

**Task:** small formulas decide where items go into bins. 60 separate lines, each with eight cycles in a row on new tasks, then one cycle in each of two foreign worlds. Every arm measures 1,000 candidates per cycle; checking a finding is paid from that budget.

| Question | Waste saved, points [95% interval] | Lines better : worse | Corrected p | Verdict |
|---|---|---|---|---|
| F1 checked findings against no memory | +1.10 [+0.98, +1.22] | 59 : 1 | < 0.0001 | **helps** |
| F2 checked findings against a memory that ignores results | +0.74 [+0.58, +0.89] | 55 : 5 | < 0.0001 | **the evidence helps** |
| F3 does the advantage grow from cycles 2-4 to 6-8? | +0.31 [+0.10, +0.53] | 36 : 24 | 0.020 | yes, over this span |
| F4 learning which kinds of change work | -0.09 [-0.21, +0.03] | 24 : 36 | 0.16 | not shown |
| F5 checked findings, new search in foreign worlds | +0.59 [+0.46, +0.71] | 53 : 7 | < 0.0001 | helps |

**The growth levels off.** The advantage was largest in cycle 5 (1.39 points) and smaller in cycle 8 (1.06). Waste with checked findings fell from 3.19% to 1.67%, by less and less. This is no proof of compounding.

**It is no free gain, as a comparison looked at afterwards suggests.** In the [scaling study](../scaling-study-2026-12-28), on other tasks of the same kind, one search with 8,000 candidates reached 1.53% waste. Eight cycles use the same number together and reached 1.67% in the last one. The memory keeps the value of earlier work; it did not beat simply searching longer.

**Foreign worlds:** nearly all of F5 comes from one of the two (+1.11 points); in the other the difference was +0.07 [-0.01, +0.15]. The memory gave a new search there a better start. Finished programs used unchanged in foreign worlds did badly in the scaling study.

**It does not show** second-order improvement: knowledge was passed on, the way of learning stayed fixed, and F4, the only arm that changed the search itself, brought nothing. It says nothing about the CAIN-42 engine or other systems. Second-order improvement of CAIN-42: NOT ESTABLISHED. AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. Independent external replications: 0.

## Check it or run it again
Needs Python 3, numpy, scipy and a C compiler. We used Python 3.14.4, numpy 2.3.3, scipy 1.16.2 and gcc 15.2.0.

    python3 analyse.py results           # the numbers above
    python3 recheck.py feedback .        # a second program that shares no code with the analysis
    python3 -m unittest test_cycles      # tests of the programs
    python3 cycles.py NEW_FOLDER         # the whole study again, about 20 minutes on five processors

Our own second check: 5 of 5 planned results the same, 12 scores calculated again, 40 searches run again, 0 different (`results/recheck.txt`). The same project wrote it. **We would welcome a repeat by someone else:** open an issue with your numbers, also if they differ.
