# Did E179 need two generations?
Plan of 29 December 2026, fixed before any of its runs. **Exploratory: written after E179's results and its mechanism study were known.** It uses the frozen E179 programs, unchanged.

**Why.** In E179 generation 2 gained more (+0.18) than generation 1 (+0.08). The original report suspects the order of search: in generation 1 a diagnosis step hides `halving`, the most useful of the eight ready-made changes. If one generation without that filter finds the same program, the second generation built nothing on the first.

**Six lines,** new random masters: SHA-256 of "E179 audit, line N, 2026-12-29" for N = 0 to 5.

| Arm | Search | Test runs allowed per episode |
|---|---|---|
| **two** | E179 as published: generation 1, then generation 2 on top of it; 8 episodes each | 2 x 1,152 |
| **one** | a single generation; same process, but every one of the eight changes may be tried | 1,152, **half of "two"** |

Both choose the most frequent result of 8 episodes, as E179 did. The searches see no sealed task.
**Exam, if the two programs of a line differ:** 16 new sealed campaigns, "one" minus "two", 95% interval over campaigns. Equal programs count as a difference of exactly zero.

**Reading, fixed now**
- "one" ends with the same program as "two", or is not worse (interval not entirely below zero), in at least 5 of 6 lines: **"One generation with half the computing found as much. E179's second generation is explained by the order of search, not by compounding."**
- "one" is worse in at least 5 of 6 lines: "Going through two generations mattered in E179."
- otherwise: "Not settled."

The start (P0) against the final program is not tested again. Whatever comes out is published. Same project, same computer, programs by an AI agent; no independent replication.
