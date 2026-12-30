# Handed-on experience made long missions go better, in a simulation
30 December 2026, Directives 178 and 179. [Plan](PLAN.md) and programs were locked before the run ([fingerprints](LOCKED.sha256)); one main run, nothing left out. Before it came tuning and a rehearsal on other worlds. **Faults invented by us, known methods, no language model. Not self-improvement, not AGI.**

**In short:** an agent that kept a record of how each tool behaves finished more missions, asked a person less often and did fewer things twice than the same agent without that record. A record from the wrong world did harm, and more of it did more harm.

**The task.** A mission has 8 to 20 steps that cannot be undone. Sometimes a tool shows no effect: either nothing happened, or the effect comes late. The agent then has to wait, try again (and perhaps do it twice), or ask a person. How often and how late differs from tool to tool and is hidden.

300 new worlds with 24 tools each, 40 exam missions per world and way. Percent of missions:

| What the agent knows about its tools | Finished, nothing twice | Asks a person | Something done twice | Score |
|---|---|---|---|---|
| **record of five generations, per tool** | **73.9** | **25.4** | **1.1** | **68.4** |
| record of its own generation only | 71.7 | 26.7 | 2.4 | 59.8 |
| one fixed waiting time | 65.9 | 33.3 | 1.9 | 56.4 |
| only the average tool | 68.1 | 30.7 | 2.4 | 56.0 |
| five generations, not separated by tool | 66.0 | 32.7 | 2.5 | 53.6 |
| five generations from another world | 63.9 | 34.4 | 3.2 | 48.1 |
| the true habits (upper limit) | 73.6 | 25.8 | 0.8 | 69.4 |
| never repeats | 21.5 | 78.5 | 0.0 | 21.5 |

Score: 1 finished, 0 asked, -5 done twice (our choice), times 100. A mission that did something twice and then asked counts in both columns.

| Planned test (0.05/6 each) | Difference | Verdict |
|---|---|---|
| 1. five generations - own generation only | +8.7 (6.4 to 10.9) | SUPPORTED |
| 2. - average tool | +12.4 (10.0 to 14.8) | SUPPORTED |
| 3. - fixed waiting time | +12.1 (9.9 to 14.2) | SUPPORTED |
| 4. - not separated by tool | +14.8 (12.3 to 17.4) | SUPPORTED |
| 5. average tool - another world's record | +8.0 (5.7 to 10.2) | SUPPORTED |
| 6. error of the foretelling x 100, average tool - five generations | +4.0 (3.8 to 4.2) | SUPPORTED |

- **By generation:** score 60.7, 65.6, 66.7, 67.5, 68.4; error of the foretelling 0.033, 0.021, 0.015, 0.012, 0.010. Most of the gain comes in the second generation; after five only about 1 point is left to the upper limit (+1.0, -0.1 to +2.2).
- **Wrong experience grows worse with time:** with another world's record the score fell from 53.7 to 48.1: -5.6 (95% interval -6.9 to -4.3; described, not a planned test).
- **Fewer questions without more doubled actions** holds against wiped, average, fixed and lump, by the rule in the plan.
- **Too sure of itself with little or foreign experience:** the agent repeated when it believed the danger was at most 2.0%; with its own five-generation record it really was 2.0% (134 of 6,672). With one generation it was 4.5% against a limit of 1%, with another world's record 7.1% against 0.6%.
- With 2 or 20 in place of 5 for a doubled action, tests 1 to 4 point the same way (95% intervals above 0; not tuned again).

## Limits
- **Five generations are here the same as one long record of 200 missions.** This shows that kept experience helps, not that generations do. The rule for learning and deciding never changes: first order only.
- Habits never change here. If they did, an old record could behave like the wrong world's. NOT TESTED, as are tools that lie, damaged records and real software.
- The learned record assumes the right kind of delay, because we built the world that way. That favours it.
- It learns the truth about every unclear action afterwards; in real work somebody has to find that out.
- The development worlds had shown the direction before the lock.
- The first version did not learn when time ran out; another session found that in review, and it was repaired before the lock.
- **Checked only inside the project.** Another AI session of the same owner counted the rows from the plan before it saw these numbers ([all the same](second_count/count178.txt)), played 12 worlds again (288 of 288 rows equal) and wrote [its own simulation from the plan](second_count/own.txt) (200 other worlds, tests 1 to 5 all above 0). That is no independent replication. The fingerprint of the plan was not public before the run.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it, or repeat it
`python3 -I check.py` counts the planned tests again from [the raw rows](main.jsonl) with its own code; its output is in [check.txt](check.txt). `python3 run.py main NEW.jsonl 300 main178` repeats the whole run in about half a minute on 6 processors; our repeat gave the same file, byte for byte. [result.txt](result.txt) is the first count, by count.py, which needs scipy. In the rows the ways are called, in the order of the first table: inherit, wiped, fixed, average, lump, foreign, know, ask.
