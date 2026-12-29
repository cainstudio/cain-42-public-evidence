# From small failures to large ones (Directive 62)
**Frozen before any exam network was made** (SHA256SUMS). Everything here is simulated.

**Question:** a network of 50 parts has only seen small shocks (1 to 6 failed parts, about a tenth is damaged). Can software foresee what 8 to 22 failed parts do, say how failures spread, and choose four parts to protect?

- **Two worlds.** *Threshold:* a part fails when 30 to 50% of its neighbours have failed; small shocks fade, large ones bring nearly everything down. The effect of the whole is not the sum of the parts. *Contagion:* each failed part passes it on alone with a small chance. Four network shapes each. The software is not told the network, the world or its numbers.
- **What it sees:** 480 recorded cascades, step by step.
- **The software:** learns both explanations from single steps, keeps the one that predicts held-back small cascades better, simulates large shocks and protective choices with it. Known techniques, written by an AI agent.
- **Simple rivals** (only start and end): a curve of damage by shock size; adding up the damage of single parts; a black box per part. "Best simple" may choose among the three on the same held-back small shocks.

| Main test (99%), 160 new networks, the network is the unit | Prediction |
|---|---|
| T1 error of predicted damage for large shocks: learned below best simple | 0.95 |
| T2 error of the tipping size (half the network fails): learned below best simple | 0.90 |
| T3 damage after protecting four parts: learned plan below "worst when hit" (average damage when that part started) | 0.30 |
| T4 names the right world in more than 75% | 0.85 |
| T5 like T1, against the size curve alone, the best single rival in the pilot | 0.85 |

- **Before the freeze:** a counting bug made threshold networks look calm (found because the numbers were impossible; now a test). Pilot of 48 networks: 40 of 48 worlds right; one setting tuned. Rehearsal on 32 others: T1, T2 won, T3 and T4 not shown. In threshold networks the size curve was better than the learner there (0.14 against 0.18); this will be reported again.
- **Not claimed:** real networks, consciousness, collective intelligence, novelty.
