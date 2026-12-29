# Can a search turn an expensive loop into one cheap rule? Frozen before the exam (Directives 32 to 34)

**Question:** looking ahead packs better than best fit but costs about eight times the packing work. Can a program search find a tiny switch ("sum of squares if ..., else best fit") that keeps the gain at nearly no extra work, and does it hold on kinds of streams the search never saw?

**What the switch may see before each block:** nine numbers from the last block of 250 items and the open bins (`features` in compact.py). Block 1: best fit.
**Search:** 162 simple conditions, then pairs joined by "and"/"or", scored by whole training streams (3000 to 3095), never by the log of blocks, because we know that such a log misleads. The best ten go to 96 other streams (3200 to 3295); the best there is frozen as `RULE.json`.

| Arm | |
|---|---|
| best fit | the best single rule so far |
| **compact** | the switch that was found |
| random switch | for each stream a random switch from the same space: is the search worth anything? |
| memory | keeps all 96 training streams and does what was better on the five most similar: knowledge without compression |
| look ahead | the expensive loop |

**Exam, all new:** home = 192 streams of the old generator (4000 to 4191); away = 192 streams of four kinds never used here (5000 to 5191, 48 each): triangle, two humps, many tiny items, near a third. Half of all streams change their source.

**Planned tests** (98.75% interval of the mean difference, together about 95%; negative = compact better):
D1 compact - best fit, home · D2 compact - best fit, away · D3 compact - random switch, home · D4 compact - memory, home (compression without loss if the upper end is below +0.10).
"Carries over" only if D2 is below 0 **and** no away kind has a mean above +0.10. Every away kind and the share of away streams made worse are reported.
**Forecast of the AI agent:** D1 0.75, D2 0.45, D3 0.97, D4 0.55.

**Known before:** choosing an algorithm by features is an old idea (algorithm selection, Rice 1976; hyper-heuristics for bin packing). A win is new to this project, not new to science. The AI agent wrote the search; it is not CAIN's engine. One search, once: this says nothing about self-improvement.
