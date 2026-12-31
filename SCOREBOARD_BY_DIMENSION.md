# Scoreboard by dimension

Built from the evidence registry; newest package 2026-12-31. Built by [a program](status/scoreboard.py). **There is no total score:** a good row must not hide a bad one.

**AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. OUTSIDE REPRODUCTION: CLASS D ON RECORD (KSR-81R, an older engine; signed by Darla Brown; independence self-declared). CLASS E: OPEN.** All results are our own, mostly on made-up tasks.

| Dimension | State today | Rows below |
|---|---|---|
| Capability | **SUPPORTED against our own start; not against simple or textbook methods** | 4 supported, 1 not shown, 3 contradicted |
| Compounding over generations | **NOT ESTABLISHED; most tests speak against it** | 5 supported, 13 not shown, 4 contradicted, 1 described |
| Second-order improvement | **ONE STEP in a small world, internal; it did not carry over** | 4 supported, 21 not shown, 2 contradicted, 2 described, 1 invalid test |
| Higher-order improvement | **NOT ESTABLISHED** | none |
| Handing knowledge on | **SUPPORTED on related tasks** | 5 supported, 1 not shown |
| Transfer to unseen tasks | **MIXED** | 10 supported, 7 not shown, 5 contradicted, 3 described |
| Several engines together | **NOT MEASURED** | 1 supported, 1 not shown |
| Research efficiency | **SMALL GAINS** | 3 supported, 1 contradicted |
| Finding its own mistakes | **PARTLY** | 1 supported, 2 contradicted |
| Governance | **NOT ESTABLISHED for the whole system** | 3 supported, 1 described |
| Reliability: crashes, and keeping old abilities | **SIMULATED CRASHES ONLY** | 3 supported |
| Independent repetition | **0** | 2 described |

## Capability
**SUPPORTED against our own start; not against simple or textbook methods.** Programs get better than where they started, and one search beats some published rivals. Simple greedy search does as well, random settings beat our evolved search policies, on one kind of packing task a known rule beats our result, and on our circuit problems a textbook method solves far more.

*Rows chosen by hand.*

| Question | Outcome | Result | Size | Package |
|---|---|---|---|---|
| Does our best method solve more circuit problems than a textbook method? | **contradicted**, exploratory | 86.4 against 54.2 and 87.1 against 53.7 of 100, textbook method better in 90 of 90 worlds | 90 worlds | [open](strong-rivals-2026-12-29) |
| Do generations improve the score on held-out tasks? | **supported**, exploratory | 477 of 3,024 did; final score +0.086 [+0.074, +0.099] over the start in Stage 13 | 3,024 scored generations | [open](generation-history-2026-12-28) |
| Learned search better than the original at equal compute? | **supported**, exploratory | +0.0186 [+0.0139, +0.0233] | 5 lineages | [open](data) |
| Better than OpenEvolve's database, default settings? | **supported** | -0.52 points of waste [-0.79, -0.25], 28 of 40 tasks | 40 tasks | [open](parent-rule-recheck-2026-12-28) |
| Better than simple greedy search? | **not shown**, exploratory | +0.07 [-0.26, +0.41], 17 of 40 | 40 tasks | [open](parent-rule-recheck-2026-12-28) |
| Do evolved policies beat random settings? | **contradicted**, exploratory | evolved +0.220 to +0.312, random settings +0.341 | 48 tasks, 120 random settings | [open](search-policy-studies-2026-12-29) |
| Do these formulas still beat the known rules on streams of 5,000 items? | **contradicted** | they lose to sum of squares by 0.34 and 0.56 points, to SS' by 0.33 and 0.75 | 2 formulas | [open](search-policy-studies-2026-12-29) |
| Does growing knowledge beat one hand-over at half time on new problems? | **supported** | +3.2 points [+0.7, +5.6] | 45 worlds | [open](compounding-45-worlds-2026-12-29) |

## Compounding over generations
**NOT ESTABLISHED; most tests speak against it.** In one small study six generations in a row beat their parent, by adding six changes that people had prepared, until they were used up (E181, first row; the programs that made it are private). In the main engine and in most trials gains get rarer instead of building on each other. In a made-up world built with recurring parts, a growing library kept gaining over five generations (see 'Handing knowledge on'); the improver itself did not get better.

*Every registry row of the category `generations`, plus rows chosen by hand where they belong here.*

| Question | Outcome | Result | Size | Package |
|---|---|---|---|---|
| Does each of six generations beat its parent? (E181) | **supported** | 6 of 6 in 3 of 3 chains, together +0.257 to +0.275; about 90% of the gain in generations 1 to 3 | 3 chains | [open](https://github.com/cainstudio/cain-42-study-e181-compounding-chains) |
| Planned: is stored knowledge worth more than none, 60 lineages? | **supported** | +0.0435 (+0.0414 to +0.0457), 60 of 60 lineages | 60 lineages | [open](improver-of-improvers-planned-2026-12-31) |
| Planned: does any single generation after the first beat the one before it? | **not shown** | +0.0018 or less, corrected p 0.28 to 0.56 | 60 lineages | [open](improver-of-improvers-planned-2026-12-31) |
| Is the knowledge of five generations worth more than that of the first? | **supported**, exploratory | +0.0063 (+0.0042 to +0.0083), 10 of 10 lineages | 10 lineages | [open](improver-of-improvers-pilot-2026-12-31) |
| Pilot on practice tasks: does generation 5 of the program writer solve more than its rivals? | **described**, exploratory | start 49.3%, generation 5 61.1%, one long run 63.6%, simple reuse 63.9% (two runs) | 2 runs, 140 practice tasks | [open](five-generation-writer-plan-2026-12-31) |
| Do the second and third generation of its own functions add anything? | **not shown**, exploratory | +0.00 tasks each | 8 repeats, 34 tasks | [open](cain-writes-code-2026-12-31) |
| Do five generations beat one long run with the same search, proofs and learning? | **contradicted** | -1.05 (-1.89 to -0.21) | 240 tasks | [open](tests-or-proof-as-gate-2026-12-30) |
| Is each generation better than the one before? | **not shown** | no line had two accepted steps in three generations | 48 lines, 16 seeds | [open](evolved-search-programs-2026-12-30) |
| Is each of two generations better than its parent? | **supported** | +0.081, then +0.180, 4 of 4 chains | 4 chains | [open](second-order-audit-2026-12-29) |
| Do gains build up over three generations, as the plan required? | **not shown** | every chain stopped after two | 4 chains | [open](second-order-audit-2026-12-29) |
| Does a single generation with half the computing find as much as two? | **contradicted**, exploratory | worse in 6 of 6 lines, -0.06 to -0.10 | 6 lines | [open](second-order-audit-2026-12-29) |
| Are four generations better than one long run? | **not shown**, exploratory | -0.003 [-0.094, +0.089] | 12 chains | [open](search-policy-studies-2026-12-29) |
| Does each of five generations gain in one fresh run? | **not shown**, exploratory | two of five steps gained, then zero | 1 run | [open](rsix-levels-2026-12-29) |
| Does the solver improve five times in a row? | **not shown**, exploratory | one to three steps up in six trial chains | 6 trial chains | [open](five-generation-trials-2026-12-29) |
| Third generation better than the first? | **not shown** | +0.036 points [-0.018, +0.090] | 12 lines | [open](improver-lines-2026-12-28) |
| Do improvements compound over generations? | **contradicted**, exploratory | chance of another improvement 0.054 against 0.476 before the first; plateau | 3,024 scored generations | [open](generation-history-2026-12-28) |
| Do lineages improve again after inheriting an improvement? | **supported**, exploratory | 111 generations did, with gains about a third as large | 111 generations | [open](generation-history-2026-12-28) |
| Does that gain keep growing over generations? | **not shown** | generation 8 minus 4: +0.0004 [-0.0000, +0.0009] | 60 lines | [open](offline-experiments-2026-12-27) |
| Steady improvement over five generations? | **not shown**, exploratory | 0.497, 0.579, 0.660, then 0.616; one seed | 1 seed | [open](data) |
| Do two generations of an evolving search policy compound? | **not shown** | all four planned gates failed | 40 lines | [open](five-tests-no-compounding-2026-12-29) |
| Is G2 better than its predecessor G1? | **contradicted** | +0.095 [+0.016, +0.175] points of waste | 560 tasks | [open](five-tests-no-compounding-2026-12-29) |
| Do five generations beat one plain search? | **not shown**, exploratory | plain search 0.602 after 1,000 scores; chains ended between 0.51 and 0.61 | 18 plain searches, 6 chains | [open](five-generation-trials-2026-12-29) |
| Do five generations make smaller circuits than one run with the same work? | **not shown**, exploratory | mean 328.7 against 330.3 gates, three seeds | 3 seeds | [open](strong-rivals-2026-12-29) |

## Second-order improvement
**ONE STEP in a small world, internal; it did not carry over.** Once, a process that CAIN chose made better improvements than its first one; with a new wording of the tasks the gain was exactly zero. Other gains were matched by random settings or could be chance.

*Every registry row of the category `second_order`, plus rows chosen by hand where they belong here.*

| Question | Outcome | Result | Size | Package |
|---|---|---|---|---|
| Planned: does the improver of generation 6 beat both that of generation 1 and fixed reuse of earlier solutions? | **not shown** | +0.0026 (+0.0004 to +0.0048), median 0; and +0.0002 (-0.0001 to +0.0005) | 60 lineages | [open](improver-of-improvers-planned-2026-12-31) |
| Planned: does knowledge about changing improvers from six generations make better improvers? | **not shown** | +0.0001 (-0.0003 to +0.0004) | 60 lineages | [open](improver-of-improvers-planned-2026-12-31) |
| Planned: do changes chosen from experience beat blind ones, 60 lineages? | **not shown** | -0.0000 (-0.0004 to +0.0003) | 60 lineages | [open](improver-of-improvers-planned-2026-12-31) |
| Does the improver of the last generation beat that of the first, with the same knowledge? | **not shown**, exploratory | +0.0035 (-0.0020 to +0.0090) | 10 lineages | [open](improver-of-improvers-pilot-2026-12-31) |
| Do changes chosen from experience beat blind ones, each system with its own knowledge? | **not shown**, exploratory | +0.0010 (-0.0006 to +0.0027) | 10 lineages | [open](improver-of-improvers-pilot-2026-12-31) |
| Does more knowledge about changing improvers make better improvers? | **not shown**, exploratory | +0.0000 (-0.0011 to +0.0012) | 10 lineages | [open](improver-of-improvers-pilot-2026-12-31) |
| Does inheriting rule and step size beat inheriting nothing, at equal measurements? | **contradicted** | -0.52 (-0.74 to -0.30) percentage points of waste saved | 120 lines | [open](inherited-step-size-2026-12-30) |
| Does inheriting the step size as well beat inheriting only the rule? | **not shown** | -0.25 (-0.51 to +0.01) | 120 lines | [open](inherited-step-size-2026-12-30) |
| Does adjusting the adjustment help? | **not shown** | +0.06 (-0.18 to +0.30) | 120 lines | [open](inherited-step-size-2026-12-30) |
| Does adjusting the step size alone help when each generation starts anew? | **described**, exploratory | -0.52 (-0.73 to -0.31), not planned | 120 lines | [open](inherited-step-size-2026-12-30) |
| Is an improver of improvers better when it is replaced by its own product? | **contradicted** | -0.0098 (-0.0140 to -0.0055) against a fixed one, 60 chains; about as large as the 0.01 called useful | 60 chains | [open](fixed-or-replaced-improver-2026-12-30) |
| Does a fixed improver of improvers beat guessing after five generations? | **supported**, exploratory | +0.0169 (+0.0122 to +0.0215) | 60 chains | [open](fixed-or-replaced-improver-2026-12-30) |
| Does it help when the improver changes and inherits its settings? | **not shown** | -0.2 (-1.4 to +1.0) | 48 worlds | [open](five-generations-2026-12-30) |
| Does the process CAIN chose make better improvements than its first one? | **supported** | +0.067 [+0.059, +0.076], 40 campaigns; repeat +0.077 | 40 campaigns, and a repeat | [open](second-order-audit-2026-12-29) |
| Does that carry over to a wording it never saw? | **not shown**, exploratory | 0.000 in 40 of 40 campaigns | 40 campaigns | [open](second-order-audit-2026-12-29) |
| Is the G5 search policy better than that of G0 at equal compute? | **not shown**, exploratory | -0.0016 [-0.0388, +0.0370], 10 episodes | 10 episodes | [open](rsix-levels-2026-12-29) |
| Does a fixed top level find an improver better than guessing? | **not shown**, exploratory | +0.023 (standard error 0.0099) over six chains; second session +0.013 (0.0095) | 6 chains, and 6 more | [open](five-generation-trials-2026-12-29) |
| Can a learned rule for choosing experiments beat the textbook rule? | **not shown** | error +0.0048 (-0.0012 to +0.0108), 400 worlds | 400 worlds | [open](finding-causes-exam-2026-12-29) |
| Improved improver better than the first one, twelve lines? | **not shown** | +0.147 points [+0.015, +0.280], p = 0.127 after correction | 12 lines | [open](improver-lines-2026-12-28) |
| Better than an improver changed at random? | **not shown** | +0.095 points [+0.001, +0.190], p = 0.146 after correction | 12 lines | [open](improver-lines-2026-12-28) |
| Does inherited knowledge raise the number of improvement cycles? (Stage 13, planned) | **not shown** | difference 0.0, p = 0.54; final score +0.001 [-0.004, +0.005] | size not in the registry | [open](generation-history-2026-12-28) |
| Improved improver better than the first, new tasks? | **supported**; counts as no support: random settings did as well | +0.36 points [+0.12, +0.60]; random settings did as well | 100 tasks, 1 improver line | [open](archive-study-2026-12-28) |
| Improver that improves itself better than a fixed one? | **not shown**, exploratory | +0.0018 [-0.0008, +0.0044], 16 lineages | 16 lineages | [open](data) |
| Does a search that changes its inventing find more? | **invalid test**, exploratory | both kinds of task were unsuitable | none usable | [open](data) |
| Learned search and recursion | **described** | QUALIFIED; one result not confirmed | one audit | [open](audit-scan-13) |
| Does an improver of the improver choose the better exam? | **not shown**, exploratory | 2 of 8 seeds against 0 of 8, p = 0.23, 3.9 times the operations | 8 seeds | [open](rule-search-2026-12-18) |
| Is changing the rules better than tuning settings? | **not shown**, exploratory | 0.446 against 0.482 of held-out tasks | 8 seeds, 7 tasks | [open](rule-search-2026-12-18) |
| Does trying missing rules first find the removed rule? | **supported**, exploratory | 8 of 8 seeds; 0.571 against 0.429 for tuning | 8 seeds, 7 tasks | [open](rule-search-2026-12-18) |
| Is another pre-test better than the default? | **not shown**, exploratory | seven settings, none better, one dearer | 8 seeds, 7 tasks | [open](rule-search-2026-12-18) |
| Does the self-improving version beat the human-designed procedure? | **not shown**, exploratory | -0.0217 (-0.0676 to +0.0242), about twice the operations | 20 runs | [open](human-design-beaten-2026-12-11) |

## Higher-order improvement
**NOT ESTABLISHED.** Third order means that the improver of the improver gets better. No test shows it. The closest results are the rows on an improver of the improver and on a fixed top level, under second-order improvement.

## Handing knowledge on
**SUPPORTED on related tasks.** Checked knowledge helps later work on the same kind of task. A rival with 35% more computing does as well on new problems. The largest gain comes from worlds built with recurring parts; in worlds without them it is zero.

*Rows chosen by hand.*

| Question | Outcome | Result | Size | Package |
|---|---|---|---|---|
| Does handing on the library beat starting empty each generation? | **supported** | +35.1 (+28.6 to +41.7) | 48 worlds | [open](five-generations-2026-12-30) |
| Does it beat one learner with all data at once? | **supported** | +28.9 (+23.5 to +34.3) | 48 worlds | [open](five-generations-2026-12-30) |
| Does inheritance still beat starting empty with a quarter of the operations? | **supported** | +14.9 (+10.5 to +19.3) | 40 worlds | [open](five-generations-2026-12-30) |
| Do checked findings help later cycles? | **supported** | +1.10 points [+0.98, +1.22], 59 of 60 lines | 60 lines | [open](feedback-study-2026-12-28) |
| Is it the evidence and not only starting material? | **supported** | +0.74 points [+0.58, +0.89], 55 of 60 lines | 60 lines | [open](feedback-study-2026-12-28) |
| Control: does it still win on new problems when the rival has 35% more computing? | **not shown**, exploratory | 0.0 points [-2.5, +2.6] | 45 worlds | [open](compounding-45-worlds-2026-12-29) |

## Transfer to unseen tasks
**MIXED.** Some gains carry over to new kinds of task made by us. Others vanish or turn into a loss. A stored library helped much in related made-up worlds and did great harm in unrelated ones.

*Every registry row of the category `transfer`, plus rows chosen by hand where they belong here.*

| Question | Outcome | Result | Size | Package |
|---|---|---|---|---|
| Does a solver tuned on one kind of problem help on an unlike one? | **described**, exploratory | below the start rule in 10 of 12 pairs; best pair +0.269 | 12 pairs, 8 rounds | [open](transfer-and-causes-2026-12-31) |
| Do two foreign solvers combined beat one? | **supported**, exploratory | +0.0365 (+0.0234 to +0.0497), 13 of 13 rounds | 13 rounds | [open](transfer-and-causes-2026-12-31) |
| Does trusting a lookalike cause do harm? | **supported**, exploratory | 42.8 percent right against 61.2 with nothing carried over, 20 samples | 2,000 worlds | [open](transfer-and-causes-2026-12-31) |
| Does the last improver beat the first on two new kinds of problems, with the same knowledge? | **not shown**, exploratory | -0.0002 (-0.0038 to +0.0033) | 10 lineages | [open](improver-of-improvers-pilot-2026-12-31) |
| Do counterexamples of other tasks help more than other random inputs? | **supported** | +2.31 (+1.34 to +3.28); not better than textbook corner values | 240 tasks | [open](tests-or-proof-as-gate-2026-12-30) |
| Does a mixture learned on older data sets beat simple mixtures on new real records? | **described** | +1.1% error (-2.0 to +4.2) against the best simple mixture; -3.7% (-5.0 to -2.3) against learning from one data set | 13 sources, 22 records | [open](new-real-records-2026-12-30) |
| Does starting with inherited rule and step size help in a new world? | **contradicted** | -0.43 (-0.72 to -0.15) | 120 lines | [open](inherited-step-size-2026-12-30) |
| Do improver settings learned elsewhere help? | **not shown** | -2.9 (-7.2 to +1.4) | 48 worlds | [open](five-generations-2026-12-30) |
| Does the most similar other data set make a better start than equal weights? | **not shown**, exploratory | +2.4% error [-5.0, +9.8], worst set +19.2% | 7 data sets | [open](experience-on-real-series-2026-12-30) |
| Does a record from another world help against knowing only the average tool? | **contradicted** | -8.0 (-10.2 to -5.7); planned as average minus foreign, +8.0 | 300 worlds | [open](experience-on-long-missions-2026-12-30) |
| Does a stored library help in a related world? | **supported** | +29.2 of 100 (+24.4 to +34.1), parts partly the same | 48 stored libraries | [open](carried-library-2026-12-30) |
| Does a stored library help in an unrelated world? | **contradicted** | -30.1 of 100 (-33.5 to -26.8) | 48 stored libraries | [open](carried-library-2026-12-30) |
| Does dropping unused parts reduce the harm in an unrelated world? | **supported** | +19.2 (+17.8 to +20.6), still 10.9 worse than learning anew | 48 stored libraries | [open](carried-library-2026-12-30) |
| Does trying both starts avoid the harm? | **supported** | +0.2 (-0.1 to +0.5) against learning anew; learning longer did better there | 48 stored libraries | [open](carried-library-2026-12-30) |
| Does trying both beat learning three times as long in a related world? | **supported** | +16.3 (+11.6 to +21.1) | 48 stored libraries | [open](carried-library-2026-12-30) |
| How does the line score on a new split and budget of the same kinds of task? | **described**, exploratory | 0.485 at G0, 0.672 at G5, random 0.500; no other kind of task | 1 run | [open](rsix-levels-2026-12-29) |
| Is the best result better than best fit in foreign worlds? | **contradicted** | -11.38 points [-15.41, -7.80], worse on 60 of 60 tasks; median -3.5 | 60 tasks | [open](scaling-study-2026-12-28) |
| Does 16 times the compute help in foreign worlds? | **not shown** | +15.99 points [+5.67, +27.50], 32 to 28 tasks, p = 0.058 after correction | 60 tasks | [open](scaling-study-2026-12-28) |
| Improved improver better in a world it never saw? | **not shown** | +0.111 points [-0.018, +0.241] | 12 lines | [open](improver-lines-2026-12-28) |
| Do checked findings help a new search in foreign worlds? | **supported** | +0.59 points [+0.46, +0.71]; nearly all from one of two worlds | 60 lines, 2 worlds | [open](feedback-study-2026-12-28) |
| The same in a world it never saw? | **not shown** | +0.27 points [+0.02, +0.52], p = 0.063 after correction | 100 tasks, 1 improver line | [open](archive-study-2026-12-28) |
| Does the gain survive learning other tasks? | **supported** | kept, +0.0001 [-0.0003, +0.0004]; the second learning added nothing, so no proof against forgetting | size not in the package text | [open](offline-experiments-2026-12-27) |
| Does a mechanism predict part effects on unseen kinds? | **not shown** | p = 0.25; far-reaching moves help on 12 of 12 kinds | 12 kinds of task | [open](offline-experiments-2026-12-27) |
| Does stored knowledge help on an unseen kind? | **contradicted**, exploratory | -0.0141 [-0.0257, -0.0025] | 60 pairs | [open](data) |
| Does it carry over to unseen kinds? | **supported** | -0.97 [-1.25, -0.69] points | 4 unseen kinds of stream | [open](small-switch-and-learning-2026-12-29) |

## Several engines together
**NOT MEASURED.** No experiment has joined two of our engines. LSD, HEARTFORGE and CRYPTON have never been measured together. Two abilities of one engine did more than their sum; teams of searchers did not beat one.

*Rows chosen by hand.*

| Question | Outcome | Result | Size | Package |
|---|---|---|---|---|
| Do two abilities together give more than the sum of their gains, in points? | **supported**; but a textbook method solves 86.4 of 100 of these problems, our best 54.2 | +10.8 points [+7.5, +14.1] | 45 worlds, one engine | [open](two-abilities-2026-12-29) |
| Do teams beat one searcher at equal compute? | **not shown**, exploratory | silent team -0.0126; no honest team won | pilot; size not in the package text | [open](offline-experiments-2026-12-27) |

## Research efficiency
**SMALL GAINS.** Better choice of experiments saves some computing. More computing still helps more than most new ideas.

*Rows chosen by hand.*

| Question | Outcome | Result | Size | Package |
|---|---|---|---|---|
| Does the learning rule beat two tuned limits? | **supported** | +0.0037 [+0.0027, +0.0046] | 24 runs, six situations | [open](when-to-stop-an-exam-2026-12-29) |
| Does choosing experiments by evidence beat a schedule? | **supported** | +0.0061 [+0.0028, +0.0094], below the 0.01 called worthwhile | size not in the package text | [open](offline-experiments-2026-12-27) |
| Are evolved schedules cheaper than four rivals on new kinds? | **supported** | 0.92 [0.88, 0.96], 0.86 [0.83, 0.89], 0.93 [0.90, 0.96], 0.91 [0.87, 0.94] | 310 groups of problems | [open](designed-schedules-2026-12-29) |
| Is CAIN's policy search better than racing? | **contradicted** | -0.254 [-0.293, -0.216] | 48 chains | [open](five-tests-no-compounding-2026-12-29) |

## Finding its own mistakes
**PARTLY.** Testing findings on new data removes false ones, but one strict search does better. A test with planted errors is not done yet.

*Rows chosen by hand.*

| Question | Outcome | Result | Size | Package |
|---|---|---|---|---|
| Does refuting on new data lower the share of false findings? | **supported** | -7.6 [-10.7, -4.3] points | 300 investigations | [open](hypotheses-proofs-tracing-2026-12-29) |
| Does it give more true findings than a strict search? | **contradicted** | -0.98 [-1.17, -0.79] per investigation | 300 investigations | [open](hypotheses-proofs-tracing-2026-12-29) |
| Does the chooser's confidence match the facts on new kinds? | **contradicted** | +0.151 [+0.105, +0.201], too sure | 306 groups of problems | [open](designed-schedules-2026-12-29) |

## Governance
**NOT ESTABLISHED for the whole system.** Past generations match their signed campaign approvals. In a trial, two generations with a real task went through every step from permission to adoption; a program, not a person, gave the permission. Scan 13 found four ways around the approval check; in Scans 16 and 17 the engine and the gate were private and could not be audited.

*Every registry row of the category `governance`, plus rows chosen by hand where they belong here.*

| Question | Outcome | Result | Size | Package |
|---|---|---|---|---|
| Does the governed loop carry a real search through all its steps? | **supported**, exploratory | two trial generations adopted, 386 and 365 gates, no wrong circuit | 2 trial generations | [open](governed-loop-trials-2026-12-29) |
| Is every generation of Stages 12 and 13 in the ledger of its signed campaign approval? | **supported** | 2,704 of 2,704; 96 further entries have no kept record | 2,704 matched, 96 without a record | [open](generation-history-2026-12-28) |
| Does the rule keep the champion when the gain is unclear? | **supported** | its own tests pass | software tests | [open](adoption-rule) |
| Governed loop | **described** | QUALIFIED | one audit | [open](audit-scan-13) |

## Reliability: crashes, and keeping old abilities
**SIMULATED CRASHES ONLY.** In simulated missions one way of going on after a crash never did anything irreversible twice, but often had to ask a person. No public test yet of crashes during a real campaign. Keeping old abilities was only counted afterwards in one made-up world: no loss on the easiest tasks was shown on average, but with a quarter of the operations they were partly forgotten (five-generations-2026-12-30).

*Rows chosen by hand.*

| Question | Outcome | Result | Size | Package |
|---|---|---|---|---|
| Can a mission go on after a crash without doing anything irreversible twice? | **supported** | 0 of 20,000 missions; asks a person in 43.9% | 20,000 simulated missions | [open](missions-that-survive-crashes-2026-12-29) |
| Does it ask less often than always asking? | **supported** | 43.9% against 58.4% of missions | 20,000 simulated missions | [open](missions-that-survive-crashes-2026-12-29) |
| Does a record of five generations of missions beat the record of one? | **supported** | +8.7 (+6.4 to +10.9) points of score | 300 worlds, 12,000 simulated missions | [open](experience-on-long-missions-2026-12-30) |

## Independent repetition
**0.** Nobody outside the project has repeated any result. An external AI auditor, commissioned by us, recalculated published numbers and re-ran four open studies; its latest verdict is PASS, for the public-evidence scope.

*Every registry row of the category `audit`, plus rows chosen by hand where they belong here.*

| Question | Outcome | Result | Size | Package |
|---|---|---|---|---|
| Latest public audit: Scan 23, 30 December 2026 | **described** | PASS, 7 of 7 items, for the public-evidence scope; private engines not tested | one audit, 15 repositories | [open](README.md#external-ai-audit-scan-23-30-december-2026) |
| Public claims | **described** | QUALIFIED | one audit | [open](audit-scan-13) |

## All rows of the registry, by category
So that nobody has to trust our choice of rows. [The registry](REGISTRY.md) lists each of them.

| Category | supported | not shown | contradicted | described | invalid test |
|---|---|---|---|---|---|
| audit | 0 | 0 | 0 | 1 | 0 |
| benchmark | 30 | 13 | 3 | 7 | 0 |
| census | 0 | 0 | 0 | 1 | 0 |
| closed_loop | 14 | 3 | 0 | 2 | 0 |
| evolution | 18 | 15 | 6 | 1 | 0 |
| first_order | 44 | 14 | 3 | 2 | 0 |
| generations | 4 | 10 | 3 | 1 | 0 |
| governance | 3 | 0 | 0 | 0 | 0 |
| negative | 1 | 28 | 13 | 2 | 1 |
| second_order | 4 | 21 | 2 | 2 | 1 |
| transfer | 9 | 7 | 5 | 3 | 0 |
| verification | 13 | 2 | 4 | 9 | 0 |

Numbers in square brackets are intervals from the linked package, where the unit is explained.
