# Directive 137, answered from the evidence so far: which change really caused an improvement?
Report of 30 December 2026. It adds no new test; it puts finished tests beside the questions of the directive. Written by an AI session of this project and criticised by a second one: an internal check. "First look" means exploratory, without a locked plan.

**Not shown: a system that finds out for itself why it got better, and gets better at finding out.** CAIN-42 has no engine for causes. What exists: comparisons planned by AI coding sessions, in which one thing is changed and the rest stays the same. **Often the control took the gain away, and only because the control was there do we know it.** That is no rate: these tests were not drawn by chance.

## Explanations that did not survive a control
| What seemed to be the reason | What the control showed |
|---|---|
| [Knowledge that grows](compounding-45-worlds-2026-12-29) solves more new problems, +3.2 of 100 (planned) | a rival with 35% more computing did just as well: 0.0 (-2.5 to +2.6) (first look). It still solved more learning problems |
| [Evolved search settings](search-policy-studies-2026-12-29) beat the setting we started from | so did 120 of 120 random settings: the start was poor (first look) |
| [An improver that was improved](archive-study-2026-12-28) made better programs, +0.36 (planned) | random settings did as well |
| [CAIN's rule for choosing parents](parent-rule-recheck-2026-12-28) beat rules from two other systems (planned) | the control that could credit the rule was never run, and the arms differ in more than the choice of parents. Also not shown better than simple greedy search, +0.075 (-0.26 to +0.41, minus is better), nor than fresh random formulas (first look) |
| [A second generation](second-order-audit-2026-12-29) gained more than the first | partly the order of search: its one change, a known method, already helps the very first program by +0.158. But one generation with half the computing was worse in 6 of 6 lines |
| [More frequent use of one program part](offline-experiments-2026-12-27) explains the gain (planned) | we had predicted at least half; it explained a fifth of the gain. The rest is unexplained |
| [A better training score](coordination-and-memory-2026-12-29) means a better program | +0.370 in training, +0.047 on new tasks (first look) |
| [More computing explains](five-generation-trials-2026-12-29) why fixed lines did better | we counted the work: a lack of search does not explain it. The reason is open |

**One test compared a thing with itself.** In [a test of two ways of joining programs](offline-experiments-2026-12-27) both arms turned out to be the same program. It is listed as invalid. So "did the change really happen?" has to be checked too.

## What stood up
- **Planning again after every step** in [a simulated grid world](agent-in-a-grid-world-2026-12-29): parts were added one at a time, +0.482 and +0.204 points per mission (planned).
- **Two parts that need each other:** [+10.8 points of 100 more than the sum](two-abilities-2026-12-29) (planned), for a reason built in. More in [Directive 122](DIRECTIVE_122.md).
- **Evidence, and not only the starting material,** helped a new search: [+0.74 (0.58 to 0.89)](feedback-study-2026-12-28) (planned).
- **Handing solutions on** between [search methods](coordination-and-memory-2026-12-29): -0.208 (-0.344 to -0.073), minus is better, at equal work (planned).

## How good are the methods, where the truth is known?
Both tests are planned and use small made-up worlds and textbook methods.
- [An experiment against watching](causal-methods-known-truth-2026-12-29), 200 worlds: 1.0% of the claims "A causes B" were wrong when a coin set the variable, 62.6% when they came from prediction alone. **So a log of what happened is not enough.**
- [Choosing one's own experiments](finding-causes-exam-2026-12-29), 400 worlds: a textbook rule finds causes sooner than chance. **A learned rule did not beat the textbook** (+0.0048, -0.0012 to +0.0108, minus would be better). With a hidden cause, 0 of 315 directly confirmed claims were false, but the share of true causes found fell from 45% to 16%.
- In the same test, knowing the causes made predictions **worse** than using all correlations in three of five situations.

## Gates
| Gate | State | Why |
|---|---|---|
| G0 scope, permission, repeatable | PARTIAL | plans locked before the run and rows to count again for many tests; the order rests on our own records. Most tests did not run through the permission system |
| G1 complete history | PARTIAL | [3,472 generations](generation-history-2026-12-28) are linked by fingerprint without a gap; 96 have no kept record, the programs themselves are private, and tests outside the engine are not in that chain |
| G2 what each part contributes | PARTIAL | single tests with parts added or taken away; no engine of ours as a whole was taken apart in public data |
| G3 what would have happened otherwise | PARTIAL | controls as in the first table; made by people and AI sessions, on made-up tasks |
| G4 what each contributes in a group | PARTIAL | handing on helps; a coordinator was not shown better than the best single method, -0.039 (-0.131 to +0.052) |
| G5 gets better at finding causes | FAIL (not shown) | one learned rule for choosing experiments, tested once, did not beat the textbook |
| G6 can be refuted | PARTIAL | the first table; explanations were given up in public |
| G7 reliable experiments | PARTIAL | many plans and second counts; also one invalid test, see above |
| G8 finds causes by itself | PARTIAL, small made-up worlds only | a program chose its own experiments there, with a textbook rule, among five variables it was given. It did not find the question. Never about CAIN-42 itself |
| G9 repeated by outsiders | NOT RUN | independent replications: 0 |
| G10 growth over five generations | NOT RUN | nobody ran generations that get better at finding causes. In the same test later generations only had more data |

None of the engines and files of the directive was made: most of them would describe something that does not exist.

## What this suggests
**For us the useful tool is a rule, not an engine:** no sentence "X made it better" without an arm in which only X differs, and without a rival that gets the same computing. Most corrections in the first table came from one of the two.

**Open question:** can a program name the true cause of a gain among several planted ones more often than a fixed plan that takes away one part after the other, at equal computing? Not tested.

**The states:** PARTIAL: something is shown, the rest is missing. FAIL (not shown): tried, and the hoped-for result was not found; that does not prove there is none. NOT RUN: not tested.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
