# Choosing how to compute, and noticing when the choice is wrong (Directives 52, 54, 55, 56)
**Frozen before any exam problem was solved** (hashes: SHA256SUMS). Task: 0/1 knapsack, solved **exactly** by one of five methods (table over weight, table over profit, list of undominated sums, two halves, branch and bound). All five always give the same best value, so only cost counts. A program must choose before solving.

- **Cost:** counted basic steps x a fixed time per step, measured before the plan. A busy computer changes nothing. Limit 50 ms per method; an unsolved problem costs ten limits. The time to look at a problem (a few passes over its items) is not counted, for no arm.
- **The chooser:** nine simple numbers per problem, ten most similar training problems, least expected cost. Its confidence: share of those ten where the choice was within three times the best. It is a known technique (algorithm selection by nearest neighbours), written by an AI agent.
- **Switching:** if the chosen method takes much longer than predicted, stop it and run all five in turn. How much longer is set on training problems by leaving out one kind at a time.
- **Baselines:** best single method, all five in turn, and "branch and bound for a fixed time, then all in turn", its time set on the same training problems.

| Problems | Kinds | Use |
|---|---|---|
| narrow training | 4 classic kinds, 60 groups x 4 | training |
| varied training | 10 kinds, 24 groups x 4 (same number of problems) | training |
| known | the 4 classic kinds, 30 new groups each | exam |
| **fresh** | **8 kinds never solved before, 40 groups each** | exam |

| Main test (98.75% intervals, groups are the unit) | Prediction of the AI agent |
|---|---|
| T1 fresh: switching cheaper than sticking to the choice | 0.85 |
| T2 fresh: learned + switching cheaper than "branch, then all in turn" | 0.35 |
| T3 fresh: varied experience cheaper than narrow, both switching | 0.45 |
| T4 fresh: the chooser is too sure of itself | 0.70 |

**T5 (Directive 55), 0.05:** inputs that look important (correlation with which method is cheaper) are the ones that change the choice when replaced by another problem's value. Prediction 0.50. Sham control: the value of a sister problem of the same group.

- **Pilot (does not count):** six other unseen kinds. A fall-back to the baseline whenever a problem looked unfamiliar did not help (1.06, 0.92 to 1.23), so it was dropped; switching was added after seeing it. Those six kinds are now training kinds. The eight fresh kinds were written afterwards.
- **Rules:** all rows before any report; every verdict is published. Second count by separate code; problems solved again by a second program.
- **What it cannot show:** a chooser that improves its own way of learning (not run), other tasks, real energy use, parallel or graphics hardware (none here).
