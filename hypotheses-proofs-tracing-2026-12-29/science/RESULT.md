# A program that proposes hypotheses and tries to refute them: result

**Mixed.** Trying to refute its own hypotheses on new data gave the program fewer false findings than reporting everything that looked significant. But one strict search in all the data was better still, with fewer false findings **and** more true ones.

| 300 investigations of 120 streams each | Findings | False | Share false | True per investigation |
|---|---|---|---|---|
| search and report | 2,564 | 459 | 17.9% | 7.02 |
| strict search | 1,540 | 81 | **5.3%** | **4.86** |
| search, then try to refute | 1,300 | 134 | 10.3% | 3.89 |

| Planned test (97.5% interval) | Difference | Result |
|---|---|---|
| S1 share of false findings, refute - report | -7.6 points (-10.7 to -4.3) | better |
| S2 true findings per investigation, refute - strict | -0.98 (-1.17 to -0.79) | **worse** |

Forecasts of the AI agent: S1 0.9 yes; S2 0.5 no.

- **Why (looked at afterwards):** 98 of the 134 false findings of "try to refute" were true under their condition but were no exception: in the large data the "worse" rule was better overall too. The program tested the condition again on new data but **not** the general rule it compared with. That is a flaw of this design. Under the condition itself only 36 of 1,300 (2.8%) were false, against 52 of 1,540 (3.4%).
- **One large investigation:** ten sentences written down by the program, eight confirmed on 3,000 new streams. For example: sum of squares beats best fit when the commonest size is at most 5.6% of the items (-2.09 points). The search in `../compact` came to the same kind of rule by another way. The two that were not confirmed point the right way in the other data; they were too small to show.

**Checks:** truth decided again with other code, 0 of 5,404 differ; 80 of 80 packing results made again (`second.txt`).

**Limits:** simulation; one pool of streams for all investigations. The program chooses among 1,512 sentences whose form the AI agent gave it. It does not think of new kinds of questions, explain anything or read papers. That strict limits or new data are needed is textbook knowledge. Nothing here is a scientific discovery.
