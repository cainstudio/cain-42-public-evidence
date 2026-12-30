# Directive 105, part B: a test of an improver
**FROZEN, 29 December 2026, after the attack by session f6865c. No exam chain run before.** World and agent as in PLAN.md.

Unit = one whole chain of five generations. Same number of world runs (4,800) for each way, tests and failed tries included; processor time is reported, it is not equal. All start from stage 0 except H. A change that is better on 8 worlds must be better again on 24 others, and those alone decide; a try starts only if its confirmation can still be paid. Final agents are examined on the same new worlds, 100 of each kind.

| Way | |
|---|---|
| G | five generations; each is adopted only if better on 40 fresh worlds |
| S | two improvers share each generation, one with changed settings; the better child wins **and its improver's settings are inherited** |
| S0 | the same, with the same changes drawn, but every generation starts from the usual settings again |
| L | one long search in one piece |
| R | random settings with successive halving |
| N | starts anew in each generation |
| H | stage 4, built by hand, tuned with the same budget |

| Test (known kind of world decides, the other kind is shown apart) | Claim | Decided by |
|---|---|---|
| B1 | generations do better than one long search | G - L |
| B2 | inheriting does better than starting anew | G - N |
| B3 | **second order: inheriting the improver's settings helps** | S - S0 |
| B4 | better than usual tuning | G - R |

The curve of L is reported. If it is flat at the end, B1 cannot be decided in this world, and that is said.
**No result here may be called compounding or recursive self-improvement of CAIN-42.**

## Tries so far (`dev/`)
1. R had 1,920 runs instead of 2,400; the search accepted gains after 8 worlds and got worse with time, so the "win" of the generations came only from their adoption test.
2. Confirmation counted the lucky 8 again; part of the budget could never lead to a change, most of all for S; L was cut into five pieces; S had no control for sharing the budget.
3. This version, 4,800 runs.

## Room, first 6 of 12 whole development chains (score of the final agent, known kind)
| Share of the budget used | 0 | 1/5 | 2/5 | 3/5 | 4/5 | all |
|---|---|---|---|---|---|---|
| L one long search | -.117 | .452 | .462 | .467 | .470 | .482 |
| G five generations | -.117 | .339 | .422 | .431 | .471 | .478 |

L gains .03 in the last four fifths, about .01 in the last one: **little room.** Hand-built stage 4 without tuning has .465, told the ground's rules about .59. So nearly everything is won in the first fifth, and B1 is a weak test: a missing advantage would be expected here whatever generations can do elsewhere.
Differences seen: G - L -.004, G - N +.032, S - S0 -.014, G - R +.033, spread between chains .02 to .04.

## Exam
48 chains, `./loop line SEED FROM TO 100`, gcc 15.2.0 `-O3 -march=native`, after plan C has ended. Interval for each of the four tests: 98.75% with the t distribution (47 degrees of freedom: 2.60), so at most 5% chance of one false verdict. With a spread of .03 the half-width is about .011: smaller true effects can stay unseen. Count: `lines_exam.py`; f6865c counts with its own program. If a chain breaks off, it is run again with the same number and seed and this is reported.

## Forecasts of the AI session
B1 .05 SUPPORTED, .15 CONTRADICTED. B2 .85 SUPPORTED. **B3 .03 SUPPORTED.** B4 .75 SUPPORTED.
