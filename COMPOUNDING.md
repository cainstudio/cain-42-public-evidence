# CAIN-42 Compounding Intelligence: Evidence Center
What we mean by compounding, what the experiments show, and where to check it. Written 29 December 2026.

**In 45 simulated worlds, knowledge built on earlier knowledge beat knowledge handed over once, with an equal count of computing steps. A rival with 35% more computing did just as well on new problems. Second-order self-improvement: not established.**

**Added on 29 December 2026:** these problems are not hard for an established method. A decision diagram, a textbook technique, solved 87.1 of 100 of the new problems in these 45 worlds without any learning; our growing knowledge solved 53.7. The comparisons between our own methods stay as they are, but they show nothing about skill at building circuits. This comparison was not planned beforehand, the diagram's bookkeeping is not counted in its steps, and it was checked only by a second session of the same project, on 18 of the 45 worlds.

**Added on 30 December 2026:** [five generations joined in one chain](five-generations-2026-12-30/README.md). A library grown over five generations solved 69.2 of 100 new tasks, against 34.1 when it was wiped each time (+35.1, 99% interval 28.6 to 41.7), with gains in every generation on average. The worlds were built with recurring parts; without them the gain was 0. This supports claim D in one more kind of simulated world. It does not support F: changing the improver itself added nothing.

**Added on 31 December 2026:** [a pilot of CAIN-42 RSI-X with 10 lineages](improver-of-improvers-pilot-2026-12-31/README.md). Knowledge gathered over five generations beat that of the first generation by +0.0063 on a scale from 0 to 1 (95% interval 0.0042 to 0.0083), in 10 of 10 lineages. This is exploratory support for D. It does not support F: the improver itself was not shown to get better after its first step.

## Eight different claims
| | Claim | Status | Evidence |
|---|---|---|---|
| A | Capabilities can be combined | shown on synthetic tasks | [five-generation run](https://github.com/cainstudio/cainstudio/blob/main/SCIENTISTS.md#one-closed-loop-step-by-step) |
| B | Single improvements help | **shown**: 477 of 3,024 scored generations improved on tasks kept aside | [generation history](generation-history-2026-12-28/README.md) |
| C | Two abilities together give more than the sum of their gains | **shown in one kind of simulated world**, internal: +10.8 points of 100 more than the sum (7.5 to 14.1). Expected: one ability needs the other | [two abilities](two-abilities-2026-12-29/README.md) |
| D | Knowledge builds on knowledge (**CAIN-74-C001**) | **partly supported** in one kind of simulated world, internal; not separated from processor time on new problems | [45 worlds](compounding-45-worlds-2026-12-29/README.md) |
| E | Ways of improving can be selected or changed | narrow results, good and bad | [B5 to B7](rule-search-2026-12-18/README.md), [five tests](five-tests-no-compounding-2026-12-29/README.md) |
| F | Second-order: a changed improver beats the original on unseen problems at equal computing | **not established in general**; one step supported in one small test (E172), not in others | [second-order evidence](SECOND_ORDER.md) |
| G | Gains compound over generations | **not established, evidence against**: chance of a further improvement falls from 48% to 5% | [generation history](generation-history-2026-12-28/README.md) |
| H | Others have repeated it | **0 independent replications** | open call below |

**D was weakened on 29 December 2026** by its second control: building on knowledge was worth as much as 35% more computing, not more. **D and G do not contradict each other.** D asks whether stored knowledge helps later learning more when it is passed on after every round. G asks whether a system keeps producing new improvements. It has not, so far.

## The 45-world test
| | |
|---|---|
| Question | Is it better to pass knowledge on after every round than only once? |
| Problems | logic circuits; 150 learning and 40 exam problems in each of 45 worlds |
| Plan | [locked before the first world](compounding-45-worlds-2026-12-29/PLAN.md); proof of the order is only our own records |
| Main result | **53.7 against 50.6 of 100 exam problems, +3.2** (99% interval 0.7 to 5.6); 29 worlds better, 5 equal, 11 worse |
| Computing | same counted number of gate evaluations. **Processor time was not equal:** in three measured worlds growing knowledge used 4 to 34% more than its closest rival. **With 35% more computing the rival does just as well on new problems: 0.0 points (-2.5 to +2.6).** Growing knowledge still solves 9.2 points more learning problems |
| Control, added after the result | rivals got the same six rounds: **+3.7** (1.4 to 6.1). The growing knowledge explains the win, not the schedule |
| Limits | small gain; not equally clear in every layout; new solutions per round shrink from the third round on; one kind of problem, built so that problems share parts |
| Data | [all scores, control and check program](compounding-45-worlds-2026-12-29/README.md) |

## Did a changed way of improving beat the original?
| What was changed | Better than the original? | Evidence |
|---|---|---|
| Search strategy | **partly**: G2 beat greedy search but lost to G1, the version before it | [five tests](five-tests-no-compounding-2026-12-29/README.md) |
| Producing candidates | **yes, narrowly**: B6 found a known rule in 8 of 8 seeds; computing was not equal | [B5 to B7](rule-search-2026-12-18/README.md) |
| Examining candidates | **yes** in one test: a milder exam beat the strict one, +0.030 (0.015 to 0.046) | [five tests](five-tests-no-compounding-2026-12-29/README.md) |
| Combining capabilities | **yes, as expected**, in one kind of simulated world: +10.8 points more than the sum (7.5 to 14.1) | [two abilities](two-abilities-2026-12-29/README.md) |
| Dividing resources | **no**: the search for its own settings lost to racing and to random search | [five tests](five-tests-no-compounding-2026-12-29/README.md) |
| The whole improvement process | **yes, one step** (E172): +0.067 (0.059 to 0.076), nothing on an unseen wording | [audit](second-order-audit-2026-12-29/README.md) |
| The improver itself | **not shown**: +0.147 points, p = 0.127 after correction | [twelve lines](improver-lines-2026-12-28/README.md) |

These changes were mostly designed by people and AI assistants. In E172 CAIN's search chose the change from a menu made by people.

## What failed, and what comes next
| Failed | Learned | Next |
|---|---|---|
| All four gates of the first compounding study | learned blocks help at once, then gains level off | the 45-world design, with problems that share parts |
| B7: no better pre-test found | with one useful rule to find, there is nothing to improve | tasks with room above the best design made by people |
| Improver of the improver, twelve lines | effect too small for the test; doubling the computing helped far more | a second-order test on unseen worlds against the frozen original is being prepared |

## What a fair comparison needs here
Equal computing · unseen problems · the original method frozen · the same scoring · many seeds · uncertainty shown · plan fixed first · failures published. **Not every older experiment met all of these;** each page says where.

## Check it, or prove us wrong
```
git clone https://github.com/cainstudio/cain-42-public-evidence && cd cain-42-public-evidence
git rev-parse HEAD                                             # note the version you checked
python3 -I check_evidence.py .                                 # evidence manifests
python3 -I generation-history-2026-12-28/verify_generations.py
(cd compounding-45-worlds-2026-12-29 && python3 -I check.py)
(cd rule-search-2026-12-18 && python3 -I recheck.py)
python3 -I second-order-audit-2026-12-29/recalc_e172.py
(cd five-tests-no-compounding-2026-12-29 && python3 -I recheck.py)
```
**You need** Python 3 only. **You can** recalculate the numbers. **You cannot** repeat the searches of the 45 worlds or of B5 to B7: those engines are private. The [archive study](archive-study-2026-12-28) and the [twelve lines](improver-lines-2026-12-28) contain their full programs.

The strongest test is your own program on your own problems. [Report what you find](https://github.com/cainstudio/cain-42-public-evidence/issues), above all if it contradicts us.
