# How much public RSI evidence is on GitHub?

Counted on 28 December 2026: files with results, logs, receipts or ledgers in public repositories. Equal files count once per account.

**Corrected the same day.** The first count compared our whole account with single repositories. The second compares 267 accounts with each other, all by the same rule.

| Second count: only repositories about RSI | Files |
|---|---|
| **1. cainstudio** | **13,307** |
| 2. scaling-group | 5,102 |
| 3. liuchen6667 | 3,656 |

| Second count: everything public in the account | Files |
|---|---|
| 1. SalesforceAIResearch | 15,510 |
| **2. cainstudio** | **15,213** |
| 3. PrimeIntellect-ai | 15,077 |

**So cainstudio has the most files in repositories about RSI among the accounts we counted, but not the most files overall.** Every account: [accounts-2026-12-28.csv](accounts-2026-12-28.csv). Count again: `python3 census.py projects.txt OUT.json cainstudio` (one to two hours, needs the GitHub command line tool).

**What this does not say**
- "About RSI" is decided by words in name, description and tags. We use these words in most of our names; others may not. For example, [PrimeIntellect's autonomous speedrunning experiments](https://github.com/PrimeIntellect-ai/experiments-autonomous-speedrunning) hold 14,336 such files, are close to the subject and are not counted as RSI here. That is more than our largest repository has (9,935).
- 22 very large accounts were not counted completely, six of them only by the projects on our list. Our true place could be lower.
- Files are recognised by name and type. Nobody judged their content.
- The accounts come from 15 GitHub searches and our own reading list. We surely missed some. Data kept outside GitHub is not counted.
- More files is not stronger evidence and not earlier work. Our results are on our own tasks, and nobody outside has repeated one.

**The first count**, kept for the record: 15,175 files in our whole account against 276 single projects, of which the largest had 3,656: [counts-2026-12-28.csv](counts-2026-12-28.csv), `python3 count.py cainstudio`.

Is a project missing? [Tell us](https://github.com/cainstudio/cain-42-public-evidence/issues).
