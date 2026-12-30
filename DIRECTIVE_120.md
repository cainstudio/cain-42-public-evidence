# Directive 120, answered from the evidence so far: what carries over to unfamiliar problems, and what does not
Report of 30 December 2026. It adds no new test; it puts finished tests beside the questions of the directive. Written by an AI session of this project and criticised by a second one: an internal check. "First look" or "exploratory" means without a locked plan. "Internal" means that the data are not public, so a reader cannot check that part.

**Universal transfer intelligence over five generations is NOT demonstrated; the work remains EXPERIMENTAL.** Carrying over sometimes helps and sometimes does clear harm. Nothing of ours decides reliably beforehand which it will be, except a small trial on the new problem itself.

## Transfer tests found
Searched by words in [the registry](REGISTRY.md), [the page on second order](SECOND_ORDER.md) and our notes. A test under another name can be missing.
"Planned" = plan fixed before the run. All on made-up problems unless marked real.

| What was carried over | To | Result | Kind |
|---|---|---|---|
| **Helped** | | | |
| Packing rule found by search [small switch and learning](small-switch-and-learning-2026-12-29) | kinds of streams never seen | 5.41% waste against 6.39% for best fit | planned |
| CAIN's rule for choosing parents, [run 6](https://github.com/cainstudio/cain-42-parent-selection-comparison) | packing kinds never seen | 7 of 7 tests won; but greedy and random search beat the rivals too | planned |
| Schedules designed by evolution [designed schedules](designed-schedules-2026-12-29) | new kinds of problems | cost 0.92 (0.88 to 0.96) of a tuned fixed rule; slightly worse on two of eight kinds | planned |
| Learned way of making programs [offline experiments](offline-experiments-2026-12-27) | new kinds of tasks | +0.0038 (+0.0033 to +0.0043), small | planned |
| Learned knowledge as a head start [five tests no compounding](five-tests-no-compounding-2026-12-29) | covering, a new kind of problem | better in 32 of 40 lines; a plain search with fresh examples did as well | planned study, all four main gates failed |
| Checked findings given to a new search [feedback study](feedback-study-2026-12-28), F5 | foreign packing worlds | +0.59 points (+0.46 to +0.71), nearly all from one of two worlds | planned |
| Seeing common errors of advisers [advisers with common errors](advisers-with-common-errors-2026-12-29) | an unfamiliar kind of made-up advisers | +0.013 (+0.007 to +0.019) over the best usual method, against +0.019 at home | planned |
| **Not shown** | | | |
| CAIN's rule for choosing parents, [runs 4 and 7](https://github.com/cainstudio/cain-42-parent-selection-comparison) | scheduling; knapsack | one of seven tests decided (run 4 has a weakness: its archive sorted by the score); 0 of 7 | planned |
| Memory of which method won before [coordination and memory](coordination-and-memory-2026-12-29) | problems of a kind left out | -0.005 (-0.085 to +0.075) | planned |
| Better improvement process, E172 [second order audit](second-order-audit-2026-12-29) | a wording never seen | gain exactly 0 | exploratory |
| Improved improver [improver lines](improver-lines-2026-12-28), Q4 | a world never seen | +0.111 (-0.018 to +0.241) | planned |
| Archive of programs [archive study](archive-study-2026-12-28), H4 | a world never seen | +0.27 (+0.02 to +0.52), p = 0.063 after correction | planned |
| 16 times the computing [scaling study](scaling-study-2026-12-28), P4 | four foreign packing worlds | 32 to 28 tasks, p = 0.058 after correction | planned |
| More varied experience [designed schedules](designed-schedules-2026-12-29) | new kinds of problems | cost 0.93 (0.82 to 1.05) | planned |
| Improvement process, E203 ([source](SECOND_ORDER.md)) | new families of tasks | one step, then nothing | see source |
| Shares of forecasting methods [forecast mixtures](forecast-mixtures-2026-12-30), **real** | another data set | about 4% against the usual average; nothing against simple mixtures | exploratory |
| **Harmed** | | | |
| Finished packing programs [scaling study](scaling-study-2026-12-28) | four foreign worlds | 11.4 points worse than best fit on average, on all 60 tasks; median loss 3.5 | planned |
| Packing formula used for scheduling, [run 5](https://github.com/cainstudio/cain-42-parent-selection-comparison) | scheduling | 0 wins, 20 losses against the textbook rule (each task averaged over two worlds; in the milder one alone 8 wins of 20) | planned |
| Stored knowledge, first engine ([registry](REGISTRY.md)) | an unseen kind | -0.0141 (-0.0257 to -0.0025) | exploratory |
| Maker of proposals, E163 ([source](SECOND_ORDER.md)) | new kinds of tasks | -0.011 (-0.021 to -0.001), worse than the original | see source |
| Sureness of a learned chooser [designed schedules](designed-schedules-2026-12-29) | new kinds of problems | 15 points too sure (+0.105 to +0.201) | planned |
| Experience from ONE other data set [experience on real series](experience-on-real-series-2026-12-30), **real** | another data set | helped in 26 of 42 pairs, harmed in the other 16, worst +19.2% | exploratory |

**Beside the table: adapting without carrying over.** In the grid world [agent in a grid world](agent-in-a-grid-world-2026-12-29) an agent that learns the ground while acting gains +0.046 in a harder kind of world, against +0.113 at home. Only the method is the same there; nothing learned is taken along.

## What the table suggests (seen afterwards, not tested)
1. **Distance matters, also inside one field.** Packing to scheduling or knapsack brought nothing or did harm. Packing to packing went both ways: a rule and the parent choice helped, programs fitted closely to one home world lost by 11.4 points.
2. **Whether something finished or something that still learns travels better is open.** Most of what helped was finished, and so was what did most harm.
3. **Our own sureness is a poor guide away from home.** The one learned chooser tested was 15 points too sure on new kinds.
4. **Looking alike was no guide, a small trial was** (seven real data sets, 42 pairs that depend on each other, exploratory): similarity hardly foretold the effect (rank agreement +0.03), a trial on the new set's own past did (+0.59). It noticed 15 of 16 harmful pairs, with 11 false alarms among 26 helpful ones.
5. **On those seven sets, learning directly on the new set's own past was better** than each way of using other sets that was tried (-7.4% error against equal shares, better in 7 of 7). Equal shares are a weak rival, because they include poor methods.

The groups overlap, and one project chose all problems. This is a reading, not a law.

## Gates (words of the directive)
| Gate | State | Why |
|---|---|---|
| G0 inventory | PARTIAL | this table; one search by words |
| G1 finds structures that carry over | FAIL (not shown) | no program of ours finds a common structure by itself; people and AI sessions chose what to carry over. The one measure of similarity tried did not work |
| G2 adaptation to new fields | PARTIAL | measured in the tests above, with mixed results |
| G3 held-out generalisation | PARTIAL | shown for new kinds close to home, on made-up problems; nothing useful shown on real data |
| G4 composing abilities from several fields | NOT RUN | two abilities joined inside one field only [two abilities](two-abilities-2026-12-29) |
| G5 collective advantage | FAIL (advantage not shown) | coordinator against the best single method -0.039 (-0.131 to +0.052) |
| G6 negative transfer, attacks | PARTIAL | harm measured, one alarm tried (exploratory). No traps with misleading likeness |
| G7 inheritance of abilities | PARTIAL | arrows of cause handed on helped (-0.0460, -0.0537 to -0.0384) [finding causes exam](finding-causes-exam-2026-12-29); false ones did harm unless doubted. Against it: Stage 13, inherited knowledge gave no more improvement cycles (difference 0.0); in 45 worlds handing on helped (+3.2 points of 100), but a rival with 35% more computing did as well [compounding 45 worlds](compounding-45-worlds-2026-12-29) |
| G8 better at finding transfer methods | NOT RUN | no such test |
| G9 five generations | NOT RUN | no kind of task with room for several generations is known |
| G10 repeated by outsiders | NOT RUN | independent scientific replications: 0 |

**Governance:** no transferred ability received any permission, and none ran inside the governed loop. **Changes to engines:** none.

**Open question:** can harm be told beforehand, from few examples, better than by simply trying it out? Not tested.

**The states:** PARTIAL: something is shown, the rest is missing. FAIL (not shown): tried or looked for, and the hoped-for result was not found; that does not prove there is none. NOT RUN: not tested.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
