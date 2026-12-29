# Can a program find the equations of an unfamiliar system and notice when it is wrong? Result

**Yes in simulation, as long as the right kind of equation is within its reach.** Outside that reach it fails from unusual starting points, but its doubt usually shows it.

| Mean error (1 = as large as the usual variation) | Found equations | Straight line | Most similar past | Stays as it is |
|---|---|---|---|---|
| right form possible, usual start | **0.020** | 0.455 | 0.333 | 1.650 |
| right form possible, unusual start | **0.113** | 1.011 | 1.289 | 2.274 |
| right form **not** possible, usual start | 0.344 | 0.501 | 0.399 | 1.483 |
| right form **not** possible, unusual start | 1.515 | 1.787 | 1.522 | 2.158 |

| Planned test (98.3% interval over 14 kinds) | Value | Result |
|---|---|---|
| Y1 usual start, found - similar past | -0.202 (-0.341 to -0.023) | yes |
| Y2 unusual start, found - similar past | -0.675 (-1.239 to -0.152) | yes |
| Y3 doubt separates bad predictions; chance is 0.5 | 0.926 (0.856 to 0.975) | yes |

140 systems, 840 predictions, 165 of them bad (error above 0.5). Forecasts of the AI agent: Y1 0.6, Y2 0.65, Y3 0.97.

- **It knows when to keep silent:** in the half with less doubt 3 of 420 predictions were bad; in the other half 162.
- **Where it loses:** two kinds with a cube in their equations, van der Pol and the nerve model, are predicted better by similar past states. From unusual starts with the wrong form, all methods are poor.
- **Real data is harder:** on El Nino records the same program won nothing and its doubt was worthless ([result](../elnino/RESULT.md)).

**Checks:** intervals again with other code (`second.txt`), close to the planned ones; the simulation with a step eight times smaller differs by less than 0.000001.

**Limits:** simulation; every variable is seen, noise is 1%; the 14 kinds are textbook systems chosen by the AI agent, and most suit this kind of program. The method is published: [SINDy with repeated fits and windows](https://arxiv.org/abs/2111.10992). No new science, and good prediction does not prove cause. Nothing improved itself.
