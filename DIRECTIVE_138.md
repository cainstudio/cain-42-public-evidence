# Directive 138: rearranging and combining its own parts, answered from the evidence so far
Report of 30 December 2026 by an AI session of this project, criticised by a second one: an internal check. No new experiment and no new calculation. Most of this directive was already asked in 118, 122, 123 and 131; this page says what they answer and adds only what is new here. "Planned" means that the plan was locked before the test. "Internal" means that a reader cannot check it.

**A system that maps itself, finds better arrangements of its parts and gets better at finding them is not shown.** Searches made beforehand found something clearly useful three times. Programs that had to work out the right arrangement while running mostly were not shown to beat a good fixed method, and one of them did clear harm when a part was unknown to it.

## Already answered
| Question of the directive | Answer | Page |
|---|---|---|
| can it design a better architecture of its own? | not shown; only settings and switches were ever searched, never new kinds of parts | [118](DIRECTIVE_118.md) |
| do combined parts give a new ability? | not shown; two pairs gave more than their sum, both for a reason known beforehand | [122](DIRECTIVE_122.md) |
| do the parts organise themselves better? | not shown | [123](DIRECTIVE_123.md) |
| does it rearrange itself when things change? | not shown | [131](DIRECTIVE_131.md) |
| is more spending behind a gain? | often not tested | [133](DIRECTIVE_133.md) |

## What is new here: can a program find the right arrangement?
| What was searched or chosen | Against | Result | |
|---|---|---|---|
| CAIN's search for its own settings ([five tests](five-tests-no-compounding-2026-12-29)) | racing; random search | **lost in 47 and 46 of 48 chains** | planned |
| choosing settings by their score ([policy studies](search-policy-studies-2026-12-29)) | accepting every change | -0.078 (-0.115 to -0.041), worse | planned |
| the same studies: 120 settings drawn at random | the settings we start from | **all 120 better:** our start was poor | exploratory |
| a better process found by search, E172 ([audit](second-order-audit-2026-12-29)) | its first version; a random process | **+0.067 (+0.059 to +0.076); +0.055 (+0.044 to +0.066)**, both better, from a weak start; exactly 0 on an unseen wording | planned; the unseen wording exploratory |
| a simulated copy that picks its own structure ([twin](digital-twin-real-job-queues-2026-12-30)), minus is better | the simplest copy | +0.074 (-0.019 to +0.167), not shown; **with an unknown part +0.625 (+0.488 to +0.763), harm** | exploratory |
| the best of nine arrangements for each kind of problem ([look](right-method-per-kind-2026-12-30)), minus is better | one good method for all | -0.106 (-0.226 to +0.044), not shown, although the kind was told for free | exploratory |
| one rule out of 4,026 that switches between two packing methods ([switch](small-switch-and-learning-2026-12-29)), minus is better | best fit, a known rule | **-1.33 points of waste (-1.59 to -1.07); on kinds never seen -0.97 (-1.25 to -0.69)**; worse in 902 of 4,851 other cases | planned |
| settings for combining advisers, found by a program ([advisers](advisers-with-common-errors-2026-12-29)) | settings made by hand | +0.019 and +0.023 points per question, small | tuning, not a new arrangement |
| evolving the improver over ten cycles ([five tests](five-tests-no-compounding-2026-12-29)) | an improver that stays the same | +0.003 (-0.019 to +0.025), not shown | planned |
| schedules designed by evolution before the run ([schedules](designed-schedules-2026-12-29)) | a tuned rule | **cost 0.92 (0.88 to 0.96)** on new kinds | planned |

**Reading, not tested:** what helped was found beforehand. The three clear wins (the switch, the schedules and E172) were searched beforehand, fixed, and then examined on new problems. The switch does choose while running, but by a fixed one-line rule. E172 won from a weak start; from a stronger one [nothing better was found](second-order-audit-2026-12-29). Searching beforehand is no guarantee: CAIN's search for its own settings lost. Working out the arrangement while running was mostly not shown to beat a good fixed rival. One exception, without a planned test: a loop that looks ahead wasted 4.98% against 5.86% for best fit, and 5.75% against 6.39% on unseen kinds; the one-line switch did better than the loop.

**Of the six forms of organisation the directive lists,** only a few were ever compared, and only among search methods: a coordinator, fixed plans, rotation, and single methods. Hierarchies, decentralised groups and mixed forms were not.

## Gates
| Gate | State | Why |
|---|---|---|
| G0 permitted, repeatable setting | PARTIAL | locked plans and public rows for single tests; the permission step was used in none of the tests above |
| G1 maps itself | PARTIAL, by hand | internal: a map of 46 components written by coding sessions; the system made none itself |
| G2 arranges its parts to fit the task | PARTIAL, one field only | the switch between two packing methods, on made-up streams. Against it: the coordinator, the learned chooser and the self-choosing twin were not shown better than a good fixed rival |
| G3 a combination with a proven gain | PARTIAL: a gain, not an emergent ability (that is FAIL in [122](DIRECTIVE_122.md)) | [two abilities](two-abilities-2026-12-29), planned, +10.8 points beyond the sum; explained, not repeated outside, 6% more processor time than one part alone, and a textbook method solves more. No new ability |
| G4 the group beats the best one | PARTIAL, mixed | yes for paid advisers on made-up questions; not shown for search methods |
| G5 better at finding arrangements | NOT RUN as asked | nothing searched for arrangements of parts and then improved that search. Nearest: E172, one step over six settings, no second step |
| G6 scientific quality | PARTIAL | many plans locked beforehand; our own pages still needed corrections |
| G7 repeatable | PARTIAL | many counts can be run again by a reader; most engines are private |
| G8 finds architectures by itself | NOT RUN | |
| G9 checked independently | NOT RUN | |
| G10 five generations | NOT RUN | in the main engine [no counted line improved more than three times](improvements-per-line-2026-12-30) |

**Going back after a bad change:** by our public [status page](SUPERORGANISM_STATUS.md), undoing an adoption is still missing in the published loop. For another program of ours, rollback is listed as tested ([73](DIRECTIVE_73.md)); what is described there is that worse candidates are kept but never built on, which is not undoing. The directive asks for it, rightly, before anything rearranges itself.

## What this suggests
**No "configuration engine" that rearranges parts while running, for now:** that is the side of the table without a planned win. Two small things come first: a step that undoes an adoption, and a fixed list of simple rivals (random arrangement, best single part, textbook method) that every proposed arrangement has to beat. All of them get the same processor time.

**Open question:** is there a kind of task on which the right arrangement matters much, and can it be told beforehand? In our one look, no gain was shown even when the kind was given.

**The states:** PARTIAL: something is shown, the rest is missing. FAIL (not shown): tried, and the hoped-for result was not found. NOT RUN: not tested.

RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED. Independent replications: 0.
