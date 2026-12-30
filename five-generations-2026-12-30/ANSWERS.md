# Directives 157 to 172: one test, one set of answers
30 December 2026. Written by session 253d32, which checked the test and did not build it. An internal check: builder and checker are sessions of the same AI model.

**In a made-up world with recurring parts, each generation that inherited checked parts solved more new tasks: 21% before learning, 69% after five generations. Without inheritance it stayed near 34%. Letting the system change its own settings added nothing. So there is compounding of stored knowledge here, but no better improver.**

The method, collecting reusable parts from solved tasks, is known (library learning). The world was built so that such parts exist. In worlds without them nothing was gained. Nothing here says anything about real tasks.

## The five planned tests
48 made-up worlds, 100 new tasks each, at most 20,000 operations per task. Points = tasks solved out of 100. Intervals at 99%. Counted twice, by two separate programs, with the same result. A third program, which shares no code with the builder's, measured all 4,032 generations and all 3,816 exam results again and found no difference. Refused proposals could not be checked, because their parts are not stored (`verifier/full_check.txt`). Cycles 2 and 3 were measured again in the same way.

| Question | Difference in points | Answer |
|---|---|---|
| 1. Does inheriting help, against starting anew in every generation? | +35.1 (+28.6 to +41.7) | yes |
| 2. More than putting the computing into plain search? | +47.5 (+42.1 to +52.8) | yes |
| 3. More than learning once from all the data? | +28.9 (+23.5 to +34.3) | yes |
| 4. Does it help if the system changes its own settings (generation 3)? | -0.2 (-1.4 to +1.0) | no useful difference |
| 5. Do settings learned in other worlds help? | -2.9 (-7.2 to +1.4) | not shown |

All three controls held: the test can see growth (+48.3); without recurring parts nothing grows (0.0); random parts do harm (-19.2).

**Computing:** the inheriting lines used less for learning (13.0 million operations) than the lines without inheritance (16.4) and than learning once (15.8).

## What limits the result
- **Not every line kept growing.** 16 of 48 gained in all five generations.
- **Steps do not get larger.** The world has five levels of difficulty, so this test cannot show growing steps. That question is NOT RUN.
- **Forgetting was not shown on average, but single worlds lost.** Easiest tasks at the end against no learning: -2.7 of 100 (-5.9 to +0.5, not planned). The worst world solved 45 of 100. Dips between generations also occur without inheritance (27 of 48 worlds, against 15). With a quarter of the computing the loss was clear, see cycle 3.
- **Question 1 mixes two things:** inheriting and having seen five times the data. Question 3 has the same data and still shows a gain.
- **Generation 3 may have had no room.** Settings tuned beforehand were not shown better either (-3.6, -7.4 to +0.2). So this is not proof that generation 3 can never help.
- **The exam crashed once,** before any score existed: in two worlds the hardest levels had no new tasks left. Those levels were dropped for all arms. Without the two worlds all answers are the same.
- **One approval for the whole run,** signed with a test key of the project. No person approved the single generations.

## What each generation contributed
Each part was switched off alone. Points at generation 5, described with 95% intervals unless it is a planned test.

| Part | Without it | Loss |
|---|---|---|
| 2, learning parts | 20.9 instead of 69.2 | 48.3 |
| 3, changing settings | 69.2 instead of 69.0 | none |
| 4, handing on | 34.1 instead of 69.2 | 35.1 |
| The gate's measurement before a part is accepted | 58.7 instead of 69.2 | 10.5 (6.2 to 14.7) |
| Throwing out parts | 63.4 instead of 69.2 | 5.7 (4.1 to 7.4) |

Generation 1 is the solver itself and generation 5 is the exam, so neither can be switched off. Generations 3 and 4 together gave no extra effect (-0.1, -1.4 to +1.2). The word "synergy" does not apply.

After five generations the newest parts stood on 3.9 layers of older ones on average (`lineage_manifest.json.gz`); in worlds without recurring parts, on none.

## Two further cycles
Both were planned after the main results of the first cycle were known, and run on new worlds. Both were counted twice, with the same result.

**Cycle 2, 100 worlds: a repair that failed.** Each task was first tried for a fifth of the time without the stored parts, to protect the easy tasks. Easy tasks: -0.5 (-3.1 to +2.1), no gain shown. All tasks: -3.7 (-6.4 to -1.0), worse. Not adopted. Measuring it again uncovered something the plan does not say: if the first answer of the repaired solver failed the hidden examples, it got a second try with the stored parts. That is a small advantage no other arm had, and the repair still lost. With this rule every number was confirmed; without it 324 checks of this arm differed. The loss it was meant to repair is not shown on average here either.
The first cycle's main finding held on these new worlds: +46.8 (+44.1 to +49.5) against no learning. 46 of 100 worlds gained in all five generations.

**Cycle 3, 40 worlds, a quarter of the operations per task:** the three gains stay, but smaller.

| Inheriting against | Difference (98.3% intervals) |
|---|---|
| starting anew | +14.9 (+10.5 to +19.3) |
| learning once from all data | +7.4 (+2.8 to +11.9) |
| more plain search | +18.5 (+14.5 to +22.5) |

Growth nearly stops after generation 3 (25, 33, 37, 38, 39), and no world gained five times in a row. Here stored parts did cost easy tasks: -7.4 of 100 (-12.5 to -2.2) against no learning. That comparison was not planned.

## The questions all directives share
| Question | Answer | Evidence |
|---|---|---|
| Do five generations work as one chain? | yes, in this test world; not in the CAIN-42 products | the test above; architecture page |
| Does knowledge add up over generations? | SUPPORTED in this world | questions 1 to 3 |
| Second order: does the improver get better? | NO USEFUL DIFFERENCE here | question 4; also not shown in inherited-step-size, -0.25 (-0.51 to +0.01); a further test on another engine was NOT RUN: a scan beforehand showed almost no room for better settings (+2.4 of 100 at most, a perfect library about +30) |
| Third order | NOT RUN | |
| Does it carry over to other kinds of tasks? | NOT SHOWN; question 5 is the only transfer tested | earlier: stored knowledge hurt in worlds of another kind, -0.0141 |
| Does a memory of our own past research help to predict new results? | NOT SHOWN, -0.0040 (-0.0100 to +0.0017); second count -0.0034 | 236 tests, `memory/REPORT.md` |
| Does choosing the next experiment cleverly help? | mostly not better than simple rules | finding-causes-exam, search-policy-studies |
| Does the system find its own gaps and goals? | NOT RUN; AI coding sessions did this, no program does | architecture page |
| Do changing work-sharing or changing the structure help? | NOT RUN here; earlier: a coordinator that adapts was not shown better | coordination-and-memory |
| Is the evidence protected? | partly: 15 of 15 forged records were noticed; the locked gate refused 30 of 34 attacks | attack report |
| Can a hostile learner cheat? | yes: learner and gate share one process | attack report, open items 1 to 3 |
| Has anyone outside repeated it? | no, 0 | |

## Directives 169 to 172: earlier tests that answer parts of them
No new program was built for these. Folder names are those of the public evidence repository.

| Topic | Finding | Folder |
|---|---|---|
| Several agents together (169) | search methods help each other when they hand solutions on; an adapting coordinator was not shown better | coordination-and-memory |
| Agreement and shared errors (169) | tested separately | when-agreement-misleads, advisers-with-common-errors, one-liar-in-a-team |
| Knowing when not to answer (169, 170) | correcting confidence with past results gained nothing | refusing-in-new-conditions |
| Several explanations at once (170) | averaging beat betting on the best one, but was not shown better than the simplest | keep-several-models |
| Causes and what-if (170) | textbook methods worked in small made-up worlds; knowing causes made predictions worse in 3 of 5 situations | finding-causes-exam |
| Model of a real process (170) | the simplest twin did best on average (found afterwards) | digital-twin-real-job-queues |
| Own forecasts (170, 171) | good on made-up problems, far too sure on real records: 0 of 9 won | forecasts-against-outcomes |
| Learning on without forgetting (172) | measured above: scores per level, cycles 2 and 3; keeping every part was worse than throwing some out | this package |
| Other kinds of tasks, order of learning (172) | NOT RUN | |
| Language-model agents, tool use, planning in the real world | NOT RUN | |

## Gates
"This test" means the made-up world above. PARTIAL means: something was measured, but less than the gate asks for.

**162, conditions 1 to 14.** Met: 1, 2, 3, 4, 5, 6, 8, 11, 13. Partly: 7 (operations counted, processor times lost in the crash), 9 (1 and 5 cannot be switched off), 10 (4 attacks worked), 12 (checked inside the project only), 14 (one approval for the whole run, not by a person).

**163, 164, 165**
| | 163 | 164 | 165 |
|---|---|---|---|
| A | PASS | PASS | INCOMPLETE: summaries read, not every old record |
| B | INCOMPLETE: only in this test | PASS | PASS |
| C | PASS in this test | PASS (tested; no gain) | PASS |
| D | NOT ESTABLISHED | PASS | PASS (tested; no gain) |
| E | NOT ESTABLISHED | PASS in this test | PASS |
| F | NOT ESTABLISHED | INCOMPLETE: open attacks | NOT ESTABLISHED |
| G | INCOMPLETE | PASS | PASS (tested; no extra effect) |
| H | INCOMPLETE: repeated inside only | PASS (classified as internal) | PASS in this test |
| I | PASS in this test only | PARTIAL: branch and pull request opened, not merged | INCOMPLETE: open attacks |
| J | | PASS | PASS |
| K | | | PASS (classified as internal) |
| L | | | PARTIAL: branch and pull request opened, not merged |

**166, 167, 168**
| | 166 | 167 | 168 |
|---|---|---|---|
| G1 | PARTIAL | PARTIAL | PARTIAL |
| G2 | PASS | PASS | PARTIAL: the parts of this test only |
| G3 | PASS | NOT RUN | PARTIAL: the parts of this test only |
| G4 | PASS (generations 2 to 4) | PASS (parts switched off) | PARTIAL: joins parts inside the solver |
| G5 | PASS | NOT RUN | PASS in this test |
| G6 | PASS | NOT RUN | PARTIAL: new tasks yes, new kinds no |
| G7 | PARTIAL: new tasks, same kind | PASS (no extra effect) | NOT RUN |
| G8 | PASS (measured: no average loss shown; loss with less computing) | NOT RUN here | NOT RUN |
| G9 | PARTIAL: older tests | PASS (no gain) | PASS (measured: no average loss shown; loss with less computing) |
| G10 | PARTIAL: third order NOT RUN | PARTIAL | PASS (no gain) |
| G11 | PARTIAL | PARTIAL | PASS (origins checked) |
| G12 | PARTIAL: internal | PASS | PARTIAL: cycles of one kind |
| G13 | PARTIAL | PASS | PARTIAL |
| G14 | PARTIAL: processor times missing | PARTIAL | PASS (operations counted) |
| G15 | PARTIAL: branch and pull request opened, not merged | PARTIAL: internal | PARTIAL |
| G16 | | PARTIAL | PARTIAL: internal |
| G17 | | PARTIAL: branch and pull request opened, not merged | PARTIAL |
| G18 | | | PARTIAL: branch and pull request opened, not merged |

**169:** G1, G2 PARTIAL. G5, G6, G8, G9, G10, G11 PARTIAL, from earlier tests. G3, G4, G7, G12, G13, G14, G15 NOT RUN. G16 to G19 PARTIAL. G20 PARTIAL: branch and pull request opened, not merged.
**170:** G1 PARTIAL. G2 to G7 PARTIAL, from earlier separate tests. G8 NOT RUN. G9 and G10 PASS for the test above, NOT RUN for prediction. G11 PASS for stored knowledge, NOT RUN for prediction. G12 PARTIAL. G13 PASS. G14 not claimed. G15 PARTIAL: branch and pull request opened, not merged.
**171:** G1, G3, G4, G5, G6, G8, G10, G11 PARTIAL. G2, G7, G9 NOT RUN. G12 PARTIAL. G13 PASS. G14 not claimed. G15 PARTIAL: branch and pull request opened, not merged.

**172:** G1 PARTIAL. G2, G3, G4 PASS for the test above. G5 PARTIAL: only settings were carried over. G6 PASS (no extra effect). G7 NOT RUN. G8 PARTIAL. G9 PASS for the test above. G10 PASS (tested; no gain). G11, G12 PARTIAL. G13 PASS. G14 not claimed. G15 PARTIAL: branch and pull request opened, not merged.

**Overall:** 162 to 166: INCOMPLETE as whole directives, with one supported result. 167 and 168: EXPERIMENTAL ADVANCEMENT, in a made-up world. 169: INCOMPLETE. 170 and 171: NOT READY. 172: EXPERIMENTAL.

## Demanded files
The directives name about 200 files. We did not write 200 reports about one test. What they ask for stands here:

| Asked for | Where |
|---|---|
| Audit, architecture, dependencies, bottlenecks, baseline, research agent | `ARCHITECTURE.md` |
| Contract, plan, seeds, budgets, deviation | `PLAN.md`, `experiment_contract.json`, `DEVIATION.md` |
| Kernel, interfaces, gate | `kernel/` |
| Results, statistics, switched-off parts, compounding | this page, `README.md`, `second_count/` |
| Lineage, skill graph, origins | `lineage_manifest.json.gz`, `run/chains.jsonl.gz` |
| Security, red team, governance | `attacks/`, `verifier/tamper_result.txt` |
| Research memory | `memory/` |
| Independent check | `verifier/`, `second_count/` (internal) |
| Checksums, repeating it | `SHA256SUMS`, `README.md` |
| Message bus, orchestrator, routing, council, composition engine, consensus engine, planner, discovery engine | NOT BUILT: no measurement shows that they are what is missing |

## Next
1. A kind of task where learned settings demonstrably have room; without it, second order cannot be judged.
2. The same chain on real tasks.
3. Learner and gate in separate processes, with a person's signature for each generation.
4. Somebody outside who repeats it.

CAIN-42 is an AGI research and development platform by FIRME AI CORPORATION. AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. LEVEL E: NOT ESTABLISHED. Independent external replications: 0. Signed verifications: 3 (Amanda, paid review; Darla Brown, signed engine run; Grokbot, commissioned AI audit).
