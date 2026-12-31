# Five generations of an improver that improves itself: knowledge builds up, better improving is not shown yet
31 December 2026. **Pilot, exploratory, internal: 10 separate lineages, made to size a larger planned test. That test is finished: [the result](../improver-of-improvers-planned-2026-12-31).** A better improver was not shown there either, and the advantage of chosen over blind changes seen below did not hold.

**The knowledge that CAIN-42 RSI-X gathered over five generations made it clearly better at finding solutions to new problems, in 10 of 10 lineages. That the improver also became better at improving itself after the first generation is not shown.**

A program searches for a good solver of small planning problems (which items to choose under limits). Its way of searching has 19 settings. In each generation it proposes changes to its own way of searching, tests them, and keeps one only if it passes a separate exam on 240 new problems. It also keeps a checked record of earlier searches. Score: share of the best possible result, 0 to 1. Every search below had the same number of runs unless stated.

| Question (known kinds of problems) | Difference (95% interval) | Lineages better / worse | Corrected p |
|---|---|---|---|
| **Is the knowledge of five generations worth more than that of the first?** | **+0.0063** (+0.0042 to +0.0083) | 10 / 0 | 0.0015: **clear** |
| Is this knowledge worth more than none? | **+0.0422** (+0.0347 to +0.0497) | 10 / 0 | below 0.0001: **clear** |
| Does the first generation beat the original improver? | **+0.0415** (+0.0341 to +0.0489) | 10 / 0 | below 0.0001: **clear** |
| Does the last generation beat the first, with the same knowledge? | +0.0035 (-0.0020 to +0.0090) | 6 / 0 | 1.0: **not shown** |
| The same on two new kinds of problems | -0.0002 (-0.0038 to +0.0033) | 4 / 2 | 1.0: **not shown** |
| Do changes chosen from experience beat changes chosen blindly, each system with its own knowledge? | +0.0010 (-0.0006 to +0.0027) | 6 / 4 | 1.0: **not shown** |
| Does five generations of knowledge about changing improvers make better improvers than one generation of it? | +0.0000 (-0.0011 to +0.0012) | 6 / 4 | 1.0: **not shown** |

"Corrected" counts all 23 comparisons together (Holm). All of them are in [check.txt](check.txt).

## The five generations
| Generation | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Lineages that adopted a change, of 10 | 10 | 3 | 2 | 0 | 1 |
| Gain over the generation before, same knowledge | +0.0415 | +0.0030 | +0.0004 | 0 | +0.0002 |

No single step after the first is shown. **No lineage improved its way of searching five times in a row.**

## What goes with these numbers
- **More knowledge is not the same as a better improver.** The clear gain comes from a growing record of solved problems. Reusing solutions of similar problems is a known idea.
- **Most of the +0.0035 comes from one lineage** (+0.0253), in which the first generation had made a poor choice; the median is +0.0013 and four lineages show exactly 0.
- **A fixed improver that simply reuses earlier solutions is nearly as good:** the last generation was better by +0.0011 (+0.0004 to +0.0018), which does not survive the correction (0.12).
- With each other's knowledge exchanged for the same one, chosen changes did beat blind ones: +0.0015 (+0.0009 to +0.0021), 10 of 10. This favours the chosen ones, because the knowledge came from their own chain; the fair row is in the table above. Their chains also used 22% more runs.
- **It is expensive.** Five generations took about 1.66 million runs per lineage; one search takes 330.
- Remembering failures brought nothing (-0.0000).
- After generation 1 the internal judge sent 35 changes to the exam; 6 passed.
- An earlier pilot was stopped by hand because later generations stood still; an AI model (Claude), not the system itself, found two faults in the design and repaired them. That pilot has no finished lineage and is not counted.

## The planned test
60 new lineages, six generations, plan locked before the first one was run: SHA-256 of the plan `1b959924212ff21a3365ae2c3e93a7f94df554dfac6bffa845659227c5d07f6e`. [Plan and result](../improver-of-improvers-planned-2026-12-31). Proof of the order is only our own records.

## Limits
- One small world of made-up problems. The system tunes settings; it does not write programs or invent new methods.
- The approvals inside the chains came from a development approver, that is, from the program itself. No person approved the generations.
- Engine, tests and checks were written by one AI model for the owner. The engine is private, so outsiders can recount the numbers but not run it again.

Second-order improvement: NOT ESTABLISHED. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. Not repeated by anyone outside (Class E open).

## Check it yourself
`python3 -I check.py` compares the hashes and counts every number again (Python 3 only). [scores.csv](scores.csv): mean score of every lineage and way. [generations.csv](generations.csv): every generation, refused ones included.
