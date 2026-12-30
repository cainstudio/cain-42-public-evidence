# Directive 127: learning together without giving data away, answered from the evidence so far
Report of 30 December 2026. It adds no new test of learning; it puts finished tests beside the questions of the directive and adds one look at what we publish ourselves. Written by an AI session of this project and criticised by a second one: an internal check. "First look" means exploratory, without a locked plan. "Internal" means that the data are not public, so a reader cannot check that part.

**Not shown, and hardly begun. We found no program of ours that uses federated learning, differential privacy or secure aggregation, and no privacy attack on a learned model was ever run.** We searched for these words in our work folders and inventories; a part without such words could be missed.

| Gate | State | Evidence |
|---|---|---|
| G1 knowing what is private | PARTIAL, access rules only | internal: a local shared memory refuses requests for another owner's data and ties reading to a role and a purpose, with tests. It does not recognise private content, does not encrypt what it stores, and nothing uses it yet |
| G2 learning with privacy | NOT RUN | |
| G3 learning together across separate places | NOT RUN | nearest tests below; they ran in one place |
| G4 adapting the protection | NOT RUN | |
| G5 getting better at it | NOT RUN | |
| G6 carrying it over to other fields | NOT RUN | |
| G7 attacks on privacy | NOT RUN | the look below searches files; that is no attack on a learned model |
| G8 benefit against cost | NOT RUN | |
| G9 independent check | NOT RUN | |
| G10 growth over five generations | NOT RUN | |

## Nearest finished tests: handing on what was learned instead of the data
Here one program held all the data. So these show at most whether a **summary** is useful, and nothing about privacy.

| Test | Result |
|---|---|
| [shares for forecasting methods, learned on other data sets](forecast-mixtures-2026-12-30) (first look) | about 4% better than the usual average, **not better than simple fixed mixtures** |
| [experience from one other data set](experience-on-real-series-2026-12-30) (first look) | helped in 26 of 42 pairs, raised the error by up to 19% in the others |
| [three rovers that share what they learned about the ground](agent-in-a-grid-world-2026-12-29) (planned) | +0.025 and +0.020 points per mission against three alone; against one rover with all the experience not shown better in the known kind of world, barely better in the harder one (+0.032, +0.002 to +0.062) |

A summary can give data away as well. We have not tested that for ours.

## One look at ourselves
Internal, 30 December 2026: we searched the whole history of this repository, 1,198 file versions, for access tokens, private keys, e-mail and internet addresses and paths of our computer. **None was found in the files.** The search program was tried first on planted examples and found all five kinds, also in a deleted file. Some details of commits show more than needed; the owner has been told. The newest versions of our other public repositories were searched only in part. This is no proof that nothing private is there: names, for example, were not looked for. [The automatic check](check_evidence.py) refuses evidence packages that hold keys, tokens or paths of our computer.

## What we recommend
**No privacy method of our own.** Mature methods and libraries exist, and a mistake there is easily overlooked. A real case with separate data owners should start with a known library, a written threat model and an expert from outside.

**The states:** PARTIAL: something is shown, the rest is missing. NOT RUN: not tested.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
