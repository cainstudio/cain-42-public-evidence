# Directive 149, answered from the evidence so far: building models of the world, and correcting them
Report of 30 December 2026. One new small look at finished tests; nothing else was run. Written by an AI session of this project; criticised by two others: an internal check. "Planned" means that the plan was locked before the test; "first look" means that it was not. I grouped the tests after seeing their results.

**Not shown: a system that builds models of its surroundings by itself and gets better at that over generations.** What was tested are separate small programs with known methods, nearly all in made-up worlds.

**What the tests say together: a model often helped when the true mechanism was among those it could choose from, but not always: knowing causes foretold worse than correlations in three of five situations. When the true mechanism was missing, the model was often no better than a simple rule, and sometimes much worse.** This is a reading made afterwards.

## Already answered
| Question of the directive | Answer | Page |
|---|---|---|
| does it foresee real events? | in planned tests on real records no advantage over simple rules was shown | [141](DIRECTIVE_141.md) |
| does it notice its errors and correct them? | noticing often, in small worlds; correcting helped in some cases and did harm in others | [145](DIRECTIVE_145.md) |
| does it understand large connected systems? | not shown; the largest test had 50 parts, simulated | [146](DIRECTIVE_146.md) |
| does it carry a model over to another field? | not shown | [130](DIRECTIVE_130.md) |

## New look: keep several models, or choose one?
[96 small job systems with real waits](keep-several-models-2026-12-30), finished earlier. A program sees one ordinary run and foretells what three changes do. It can explain the run in three ways; in 24 systems the true reason, a regular pause, was on none of its lists. Questions written down before the only run, **but the main averages of this test were already known. First look.** Error, smaller is better, 95% intervals over systems. The models were simulated again with other random numbers, so the averages differ by up to 0.005 from the older page:

| Way | All 96 | 72, true reason on the list | 24, not on the list |
|---|---|---|---|
| choose the model that fits best | 0.571 | 0.455 | 0.918 |
| always the simplest model | 0.500 | 0.568 | **0.296** |
| average of all, by fit | 0.511 | **0.383** | 0.895 |
| plain average of the three explanations | 0.458 | 0.417 | 0.583 |
| choose, but return to the simplest when an alarm says "I cannot reproduce what I saw" | **0.415** | 0.455 | **0.296** |

- **Averaging beat choosing,** by 0.060 (0.032 to 0.087) weighted by fit and by 0.112 (0.069 to 0.155) as a plain average. That is a textbook result. **Against always the simplest model the plain average was not shown better over all 96,** -0.042 (-0.106 to +0.023): it won where the reason was on the list, -0.151 (-0.215 to -0.087), and lost where it was not. Also in the 24 plain systems, where the simplest model is the true one, the simplest did better on average (0.176 against 0.215).
- **Averaging did not repair a missing reason:** in those 24 systems the plain average was better than choosing, -0.335 (-0.420 to -0.249), but far worse than the simplest model alone, +0.287 (+0.207 to +0.367). Most of its lead of 0.112 over choosing comes from there; among the known systems it is only 0.038 (0.001 to 0.075).
- **Allowing "unknown" repaired the harm of a wrong choice:** error 0.571 to 0.415, all of it in the 24 systems without the true reason (0.918 to 0.296). This comparison was made afterwards. The alarm and its limit were taken from an earlier look at the same systems, where it rang in 24 of 24 and in no other, so the number is flattering and needs new systems. The question written down before, against always the simplest, gave -0.085 (-0.146 to -0.024), but that is the gain of choosing in the known systems, not of the alarm. **Against the plain average it was not shown better over all 96,** -0.043 (-0.087 to +0.001), and in the known systems it was worse, +0.038 (0.001 to 0.075); counted afterwards. So the lowest number in the table is no proven winner.
- **Disagreement was a warning:** where the three explanations differed more, the error was more often large (0.79, chance is 0.50). The alarm did not do that among the known reasons (0.51).
- **But the truth was often outside all three:** only 111 of 288 real values lay between the lowest and the highest forecast. Three single forecasts are no range, and part of every error is chance: even a simulator told the truth had [0.251 on the known systems](digital-twin-real-job-queues-2026-12-30).
- Twelve comparisons, not corrected. A second session counted the look again from the rows with its own program: same numbers.

## Does the right kind of model matter?
| Test | True form within reach | Not within reach | |
|---|---|---|---|
| [Finding equations of simulated systems](repair-questions-and-real-forecasts-2026-12-29), usual start | error 0.020, most similar past 0.333 | 0.344 against 0.399 | planned; the split only described |
| the same, unusual start | 0.113 against 1.289 | **1.515 against 1.522: no better** | the same |
| the same program on real El Nino records, 6 months | | 0.662, "fades away" 0.666: **not shown better** | planned |
| [How failures spread](failure-cascades-2026-12-29), both ways on the list | right in 141 of 160 | not tested | planned |

## "What if?": causes or correlations?
[400 made-up worlds with five variables](finding-causes-exam-2026-12-29). Causes minus correlations, minus means that causes foretell better:

| What changed | Difference | |
|---|---|---|
| all other mechanisms, not the target | **-0.0174** | beside the plan |
| all of them, with the target | **-0.0111** | beside the plan |
| one other mechanism | **+0.0124** (+0.0084 to +0.0164), correlations better | planned |
| nothing | +0.0230, correlations better | beside the plan |
| only the target | +0.0360, correlations better | beside the plan |

Whoever wants to know what *causes* something still needs an experiment: from watching alone, [34 to 63% of the claimed causes were wrong, with a coin 1%](causal-methods-known-truth-2026-12-29).

## A better model is not yet a better decision
In [a rover on a small map](agent-in-a-grid-world-2026-12-29), better forecasts alone brought nothing: -0.001 points per mission, and -0.021 in the harder kind (beside the plan). Planning again after every step brought +0.482 and +0.204 (planned).

## Gates
| Gate | State | Why |
|---|---|---|
| G0 what exists | PARTIAL | [an inventory](DIRECTIVE_117.md) of 46 components, nearly all separate programs; no list of models |
| G1 describes its surroundings | PARTIAL | position and ground on a small map; the variables were given |
| G2 finds the fitting model | PARTIAL, mixed | equations in simulation, if the form is within reach; of three explanations for the job systems the right one in 37 of 72 |
| G3 causes and "what if" | PARTIAL, mixed | the table above; textbook methods |
| G4 several models together | PARTIAL | the new look; [learned mixtures](forecast-mixtures-2026-12-30) on real series no useful gain over simple ones. Several engines together: not tested |
| G5 gets better at building models | NOT RUN as asked | no program tried to. Nearest: [a learned rule for choosing experiments](finding-causes-exam-2026-12-29) did not beat the textbook, +0.0048 (-0.0012 to +0.0108) |
| G6 formal proof | NOT RUN | |
| G7 controlled tests | PARTIAL | several planned tests, mostly made-up |
| G8 a new way of explaining | NOT RUN | all methods used are known |
| G9 across engines and generations | NOT RUN as asked | nearest: inherited arrows of cause helped, -0.0460 (-0.0537 to -0.0384); that is the same as one learner with more data |
| G10 second order, repeated by outsiders | NOT RUN | independent replications: 0 |

None of the engines and lists of the directive was built.

## What this suggests
Keep a simple model beside the clever one, average rather than bet on one explanation as long as the true one is probably on the list, and let "none of these" be an allowed answer. None of this is new.

**Open question:** averaging won where the true reason was on the list, and returning to the simplest where it was not. Does a program that does both win on new real systems, with kinds of faults its author does not know? Not tested.

**The states:** PARTIAL: something is shown, the rest is missing. NOT RUN: not tested; "as asked" means that only something nearby was tested.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
