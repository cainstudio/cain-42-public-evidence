# Evidence registry

Written by `check_evidence.py` after every package passed. One line per package; the counts are packages, not proofs of RSI.

| Package | Date | Kind | Status | Result |
|---|---|---|---|---|
| [What do our own tests notice?](what-our-tests-notice-2026-12-30) | 2026-12-30 | verification, exploratory | REPRODUCIBLE | In 581 of 906 cases (64%). In the repaired evidence checker 208 of 209, with tests written after seeing what was missed. Real defects of the checker were found and repaired. |
| [Do two parts together give more than the sum of their gains?](two-parts-together-2026-12-30) | 2026-12-30 | benchmark, exploratory | REPRODUCIBLE | Known kind: yes, +0.114 points per mission beyond the sum, for a reason built in. Harder kind: +0.068 in points, not shown for goals reached. Not at equal computing. Exploratory. |
| [Does a rule survive five translations between programs?](rule-through-translations-2026-12-30) | 2026-12-30 | negative, exploratory | REPRODUCIBLE | No: a known fingerprint of the sorted form, made by the sender, noticed all ten kinds of planted mistakes with 1% false alarms. It sees form, not meaning, and says nothing about free text. |
| [How much could the right method for each kind of problem bring?](right-method-per-kind-2026-12-30) | 2026-12-30 | benchmark, exploratory | REPRODUCIBLE | Not shown: -0.106 (-0.226 to +0.044, minus is better), even when told the kind for free. Organising several methods was not shown to beat the right single one. Exploratory. |
| [Is sharing still worth it when one member lies?](one-liar-in-a-team-2026-12-30) | 2026-12-30 | verification, exploratory | REPRODUCIBLE | In the known kind of world one liar turned the gain of sharing into a loss (-0.030) for a team that believes all; a team that checks who said it kept a small gain (+0.015). In the harder kind the harm did not show. Exploratory, one kind of lie. |
| [What happens when a mission gets longer?](longer-missions-2026-12-30) | 2026-12-30 | verification, exploratory | REPRODUCIBLE | From 4 to 8 steps the missions finished without a person fell by 14.5 points (check first, with key) and 12.6 (repeat only if safe). With the same number of faults at every length, the reason was one fixed rule: a step that nobody can check always ends in a question. Exploratory, simulated, faults chosen by us. |
| [Forecasts: passing on which methods work brings no useful gain over a simple mixture](forecast-mixtures-2026-12-30) | 2026-12-30 | negative, exploratory | REPRODUCIBLE | No useful gain: about 4% better than the median of all methods, but -0.8, +0.5 and +0.3% against three simple mixtures (minus is better). Old public data, seven sets, exploratory. |
| [How much of a first look survives the locked exam?](first-looks-against-exams-2026-12-30) | 2026-12-30 | verification, exploratory | REPRODUCIBLE | Eight of nine first looks that were not the best of many kept at least 81% of their size. Both that were picked as the best of 18 vanished. A hand-made count from our own records that flatters us, because dropped looks are missing. |
| [Five small tests of experience and group work on real data: mostly no gain](experience-on-real-series-2026-12-30) | 2026-12-30 | negative, exploratory | REPRODUCIBLE | Mostly not shown: experience from one other set helped in 26 of 42 cases, worst +19.2% error; the group -1.1% [-9.7, +7.4] against one plain method; the warning -1.6% [-7.3, +4.2] against the usual sign; no skill rule beat equal shares beyond doubt. Repair helps with planted faults and does harm on clean data. |
| [Can a digital twin foretell what a change does to a real system?](digital-twin-real-job-queues-2026-12-30) | 2026-12-30 | first order, exploratory | REPRODUCIBLE | The simplest twin, started from the measured time, had the smallest average error (0.501, against 0.751 for "nothing changes"). Letting the twin guess the structure was not shown to help, and did harm when the real system had a part it did not know. Exploratory, small systems. |
| [When conditions change without notice: does an agent recognise the old, and admit the new?](changing-conditions-digits-2026-12-30) | 2026-12-30 | first order | REPRODUCIBLE | Better when old conditions return (+0.63 points per answer against remembering without looking) and over all (+0.17 against a known rule). In really new conditions it was not shown to beat refusing every question. Known methods, one set of handwritten digits. |
| [Which few answers are worth checking? Three claims, none supported in both worlds](which-answers-to-check-2026-12-29) | 2026-12-29 | negative | REPRODUCIBLE | Choosing the checks helped for flights (+3.66 points against random checks) and not for stocks (-0.18). The plan asked for both, so none of three claims is supported. |
| [When to stop an exam: a rule that learns the noise beats tuned rules, but not everywhere](when-to-stop-an-exam-2026-12-29) | 2026-12-29 | benchmark | REPRODUCIBLE | Mixed. Learning the noise beat two tuned limits by +0.0037 on 24 new runs over six situations; in three of the six, never changing anything was better. Without learning, the same idea was no better than two limits. |
| [Building on knowledge and choosing knowledge give more together than the sum of their gains, in 45 simulated worlds](two-abilities-2026-12-29) | 2026-12-29 | first order | REPRODUCIBLE | Yes in these simulated worlds: +10.8 points of 100 more than the sum [+7.5, +14.1], also on a scale without floor and ceiling. An expected interaction: building on knowledge alone brought nothing. First order only. |
| [Whom to believe when sources copy each other: the usual methods are enough](textbook-is-enough-2026-12-29) | 2026-12-29 | negative, exploratory | REPRODUCIBLE | Hardly: a strong usual method comes within 0.019 and 0.015 points per fact of the limit, below our own threshold of 0.05. Our earlier method was worse by 0.05. Made-up facts that fit the strong method; nothing is said about real sources. |
| [Our methods against strong rivals: three first looks](strong-rivals-2026-12-29) | 2026-12-29 | negative, exploratory | REPRODUCIBLE | A textbook method solves 86.4 and 87.1 of 100 of our circuit problems, our best 54.2 and 53.7. Five generations are not shown to beat one run with the same work. Our planner is not better than textbook ways of dealing with change. |
| [A one-line packing rule found by search beats best fit, also on unseen kinds of streams](small-switch-and-learning-2026-12-29) | 2026-12-29 | closed loop | REPRODUCIBLE | Yes on simulated streams: -1.33 points against best fit on familiar kinds and -0.97 on four unseen kinds, at the cost of best fit. Worse on 902 of 4,851 uniform ranges. Known methods combined. |
| [Does our AI critic find planted errors, and does it leave good work alone?](self-critic-test-2026-12-29) | 2026-12-29 | verification | REPRODUCIBLE | No advantage shown: two AI critics and a fixed program each found all 24 planted errors in 80 made-up studies and rejected none of 56 good ones. Too easy to tell them apart; free text was not tested. |
| [An improvement process that improved itself once (E172), and two generations in four chains (E179), checked again](second-order-audit-2026-12-29) | 2026-12-29 | second order, exploratory | REPRODUCIBLE | One step, yes: the process CAIN chose beat its first process by +0.067 [+0.059, +0.076] and again in a repeat, but gained nothing on a wording it had never seen. Two generations in a row were better in 4 of 4 chains; by the rule fixed beforehand compounding is not established. |
| [Our evolved search policies lose to random settings](search-policy-studies-2026-12-29) | 2026-12-29 | negative | REPRODUCIBLE | No. Choosing did worse than accepting every change (-0.078, -0.115 to -0.041), and 120 of 120 random settings beat the starting policy. |
| [L1 to L6 of RSI-X: what exists, what ran, what was shown](rsix-levels-2026-12-29) | 2026-12-29 | generations, exploratory | LOCALLY TESTED | Two of five steps gained (+0.0711, +0.0778), then zero. The changed policy was not better than the first at equal compute: -0.0016 [-0.0388, +0.0370]. |
| [One good question repairs more code; equations found in simulation do not win on real El Nino records](repair-questions-and-real-forecasts-2026-12-29) | 2026-12-29 | negative | REPRODUCIBLE | Mixed. One chosen question raises correct repairs from 80% to 95.5%; a vote does not help. Found equations beat similar past states on simulated systems, but win nothing at 6 months on real El Nino records. |
| [Proven: 50 of 60 earlier CAIN packing formulas waste bins for ever](packing-proofs-lean-2026-12-29) | 2026-12-29 | negative, exploratory | REPRODUCIBLE | Yes. For 50 of 60 earlier formulas and best fit, Lean accepts a proof of endless waste of 2% to 20% on built streams. Not new mathematics. |
| [Missions that survive crashes: nothing irreversible twice, at the price of asking a person](missions-that-survive-crashes-2026-12-29) | 2026-12-29 | verification | REPRODUCIBLE | Yes in simulation: 0 of 20,000 missions with planned faults, and no false finish. It asked a person in 43.9% of them. The usual way, saving progress, repeated something irreversible in 36.8%. |
| [Does it help to remember how good each source is?](memory-of-sources-2026-12-29) | 2026-12-29 | first order, exploratory | REPRODUCIBLE | A little: +0.054 points per fact against a new start, with few facts per round. Looking at all old statements again is better than the record, and growth over the rounds was not shown. Made-up facts, known methods; not compounding. |
| [A packing loop that looks ahead beats best fit; a cheap version is not shown to](look-ahead-packing-2026-12-29) | 2026-12-29 | closed loop | REPRODUCIBLE | It beat best fit on two sets of 96 streams (-0.90 and -0.97 points) with about eight times the packing work. True information matters; the cheap version is not shown better. |
| [A queue of jobs with unknown running times: our elaborate rule lost to a simple one](job-queue-unknown-times-2026-12-29) | 2026-12-29 | negative | REPRODUCIBLE | No. The textbook rule that may swap running jobs did slightly better (0.827 against 0.823 of the value in time) with about a fifth of the processor time. Swapping itself helped (+0.046 and +0.041) but wastes more machine time. Simulation only. |
| [A program that tests its own hypotheses: better than plain reporting, worse than one strict search](hypotheses-proofs-tracing-2026-12-29) | 2026-12-29 | negative | REPRODUCIBLE | Mixed. Refuting on new data: 10.3% false findings against 17.9% for plain reporting, but a strict search had 5.3% and more true ones. 93 of 93 generated proofs accepted by Lean, all old mathematics. |
| [The governed loop runs with a real task: two trial generations](governed-loop-trials-2026-12-29) | 2026-12-29 | governance, exploratory | REPRODUCIBLE | Yes, for two trial generations on one computer: 386, then 365 gates, no wrong circuit. This is no self-improvement: the search method stays the same. |
| [What stands behind our five-generation claims: an internal audit](foundation-audit-2026-12-29) | 2026-12-29 | verification, exploratory | PARTIAL | RSI-X never improved five times in a row (at most 3 of 5). One small separate study, E181, did so six times by choosing from ready-made changes. Second-order improvement and compounding are not established. |
| [Does the AI agent know how sure it can be of its own hypotheses?](forecasts-against-outcomes-2026-12-29) | 2026-12-29 | negative, exploratory | REPRODUCIBLE | 54 forecasts: 70% on average, 70% came true. Made-up problems: 73% against 84%. Real records: 51% against 0 of 9, far too sure of winning. |
| [Five planned tests: CAIN's improvements do not compound](five-tests-no-compounding-2026-12-29) | 2026-12-29 | negative | REPRODUCIBLE | No. All four gates of the compounding study failed, G2 lost to its predecessor G1, and CAIN's policy search lost to racing and random search. Single steps helped, and learned knowledge carried over to new problems. |
| [Five generations in a row (Directive 78): closed without a test, verdict E](five-generation-trials-2026-12-29) | 2026-12-29 | negative, exploratory | REPRODUCIBLE | No. The five-generation test was not run; six trial chains had one to three steps up, never five, and on average one plain search with far less computing did better. Verdict E: not enough evidence. |
| [Can a program find causes by choosing its own experiments?](finding-causes-exam-2026-12-29) | 2026-12-29 | first order | REPRODUCIBLE | Textbook choice of experiments beats chance and a fixed order. A learned choice is not shown to beat the textbook. When one other mechanism changes, plain correlations predict better than causes. Generational compounding is not established. |
| [Foreseeing collapses from small failures, in simulated networks](failure-cascades-2026-12-29) | 2026-12-29 | first order | REPRODUCIBLE | Better than simple rules in 160 new simulated networks, but not precisely: four of five planned tests won. A plan for protecting parts was not shown to be better than a simple one, and in each kind of network one simple rule beats the software. |
| [Designed schedules beat simple rules; a learned chooser does not](designed-schedules-2026-12-29) | 2026-12-29 | evolution | REPRODUCIBLE | Partly. A learned chooser only equalled a simple fixed rule and was much too sure of itself on new kinds of problems. Schedules designed by evolution were 7 to 14% cheaper than four rivals on eight other new kinds of knapsack problems. |
| [Coordinating, remembering, inheriting: four tests, mostly without the gain we hoped for](coordination-and-memory-2026-12-29) | 2026-12-29 | negative, exploratory | REPRODUCIBLE | Methods help each other when they hand solutions on. An adapting coordinator, a memory of earlier problems and four generations are not shown to beat a good single method, a mixed-up memory and one long run. |
| [Knowledge built on earlier knowledge beats knowledge handed over once, in 45 simulated worlds](compounding-45-worlds-2026-12-29) | 2026-12-29 | first order | REPRODUCIBLE | With an equal count of steps all five planned tests won, the deciding one by a small +3.2 points [+0.7, +5.6]. Against a rival with 35% more computing the exam win is gone: 0.0 points [-2.5, +2.6]; more learning problems were still solved. The exam win is not separated from processor time. Not second-order improvement. |
| [Watching is not enough: causal methods against known answers](causal-methods-known-truth-2026-12-29) | 2026-12-29 | benchmark | REPRODUCIBLE | Setting a variable by coin gave 1.0% false causal claims; watching alone gave 33.7% (PC), 60.6% (correlation) and 62.6% (prediction). |
| [One agent that senses, plans, acts and learns: which part helps?](agent-in-a-grid-world-2026-12-29) | 2026-12-29 | closed loop | REPRODUCIBLE | Planning again after every step helped most (+0.48 and +0.20 points per mission), learning the ground less (+0.11 and +0.05). Three rovers that share were not shown to beat one rover with the same experience in the known kind of world. Textbook methods, simulation only. |
| [Seven advisers of unequal quality: does it pay to see who errs together?](advisers-with-common-errors-2026-12-29) | 2026-12-29 | first order | REPRODUCIBLE | Yes, by a small margin: +0.019 and +0.013 points per question over the best usual method, in made-up worlds that contain such common errors. Also using stated sureness made it worse. No people and no language model took part. |
| [What does more compute buy?](scaling-study-2026-12-28) | 2026-12-28 | evolution | REPRODUCIBLE | More compute helped on all 60 tasks at home, by less each time. The results did not carry over: worse than a simple rule in foreign worlds. |
| [Whose rule for choosing parents finds better formulas?](parent-rule-recheck-2026-12-28) | 2026-12-28 | evolution | REPRODUCIBLE | QUALIFIED: better than four such rules on one packing task chosen by CAIN; simple greedy search did as well. Rules only, not the whole systems, no language model. |
| [Does the improver itself get better? Twelve lines](improver-lines-2026-12-28) | 2026-12-28 | second order | REPRODUCIBLE | Not shown: small gains that could be chance after correction; doubling the compute helped more than four times as much. |
| [3,584 generations, counted and checked](generation-history-2026-12-28) | 2026-12-28 | generations, exploratory | REPRODUCIBLE | 3,584 different generations; 477 of 3,024 scored ones improved; the improvements do not compound. |
| [Does what one cycle learned help the next?](feedback-study-2026-12-28) | 2026-12-28 | evolution | REPRODUCIBLE | Checked findings from earlier cycles helped on 59 of 60 lines against no memory, and on 55 of 60 against a memory that ignores results. Learning how to search did not help. |
| [Can a search improve the way it searches?](archive-study-2026-12-28) | 2026-12-28 | second order | REPRODUCIBLE | Better than the first settings on new tasks, but random settings did as well. |
| [Finished offline experiments](offline-experiments-2026-12-27) | 2026-12-27 | first order | PARTIAL | A learned way of making programs helps a little and does not keep growing; most other ideas did not help. |
| [Learned search, recursion, five generations](data) | 2026-12-26 | second order, exploratory | PARTIAL | The learned search does at equal compute; for the improver it is not shown. |
| [The stricter adoption rule](adoption-rule) | 2026-12-26 | governance | LOCALLY TESTED | Worse champions fell from 54.3% to 3.0% in simulation; that number cannot be checked here. |
| [External AI audit, Scan 13](audit-scan-13) | 2026-12-25 | audit | PARTIAL | QUALIFIED on every certificate; one recursion result was not confirmed. |
| [Can the improver find a better way of producing candidates?](rule-search-2026-12-18) | 2026-12-18 | second order, exploratory | LOCALLY TESTED | Narrow gains: the removed rule was found again in 8 of 8 seeds; no better pre-test was found; the improver of the improver chose the better exam in 2 of 8 seeds. |

## Experiments and checks

| Question | Kind | Outcome | Result | Raw data |
|---|---|---|---|---|
| Do our existing tests notice small planted errors? | verification, exploratory | **CONTRADICTED** | 581 of 906 noticed (64%) | [planted_before.csv](what-our-tests-notice-2026-12-30/planted_before.csv) |
| Does the repaired checker name malformed packages instead of stopping or accepting them? | verification, exploratory | **SUPPORTED** | refused 355 of 360, before 144; stopped 0, before 59 | [malformed_after.txt](what-our-tests-notice-2026-12-30/malformed_after.txt) |
| Do both parts together give more than the sum, known kind? | benchmark, exploratory | **SUPPORTED** | +0.114 points per mission (+0.099 to +0.129), for a reason built in | [worlds.csv](two-parts-together-2026-12-30/worlds.csv) |
| Do both parts together give more than the sum in goals reached, harder kind? | benchmark, exploratory | **NOT SHOWN** | +0.029 log odds (-0.050 to +0.103); in points +0.068 (+0.053 to +0.082) | [worlds.csv](two-parts-together-2026-12-30/worlds.csv) |
| Is there room above known protections for a method of our own? | negative, exploratory | **CONTRADICTED** | a known 16-character fingerprint: 100% of ten kinds noticed, 1% false alarms | [run1.txt](rule-through-translations-2026-12-30/run1.txt) |
| Does the fingerprint recognize the same rule in other words? | negative, exploratory | **CONTRADICTED** | false alarm in 300 of 300 | [extra.txt](rule-through-translations-2026-12-30/extra.txt) |
| Does the best arrangement per kind beat one good method for all? | benchmark, exploratory | **NOT SHOWN** | -0.106 (-0.226 to +0.044), minus is better | [arrangements.csv](right-method-per-kind-2026-12-30/arrangements.csv) |
| Do organisations of several methods beat the right single method per kind? | benchmark, exploratory | **NOT SHOWN** | +0.059 (-0.089 to +0.212), minus is better | [arrangements.csv](right-method-per-kind-2026-12-30/arrangements.csv) |
| Does sharing still pay with one liar when all is believed, known kind? | verification, exploratory | **CONTRADICTED** | -0.030 points per mission (-0.046 to -0.014) against three alone | [worlds.csv](one-liar-in-a-team-2026-12-30/worlds.csv) |
| Does sharing still pay with one liar when members check who said it, known kind? | verification, exploratory | **SUPPORTED** | +0.015 points per mission (+0.002 to +0.027) against three alone, small | [worlds.csv](one-liar-in-a-team-2026-12-30/worlds.csv) |
| Does sharing still pay with one liar when all is believed, harder kind? | verification, exploratory | **SUPPORTED** | +0.029 points per mission (+0.009 to +0.050) against three alone | [worlds.csv](one-liar-in-a-team-2026-12-30/worlds.csv) |
| Do longer missions need a person more often? | verification, exploratory | **SUPPORTED** | -14.5 points finished alone (-17.1 to -11.9) from 4 to 8 steps | [missions-by-length.csv](longer-missions-2026-12-30/missions-by-length.csv) |
| Does length cost anything where every step can be checked? | verification, exploratory | **NOT SHOWN** | +0.5 points (-0.9 to +2.0), same number of faults at every length | [missions-by-length.csv](longer-missions-2026-12-30/missions-by-length.csv) |
| How many questions would believing an ok spare? | verification, exploratory | **DESCRIPTIVE** | up to 4,239 of 5,220, wrong in 194 | [missions-by-length.csv](longer-missions-2026-12-30/missions-by-length.csv) |
| Do learned shares beat simple fixed mixtures of forecasting methods on a further data set? | negative, exploratory | **NOT SHOWN** | -0.8, +0.5 and +0.3% error against three simple mixtures, better in 5, 4 and 4 of 7 sets | [rows.csv.gz](forecast-mixtures-2026-12-30/rows.csv.gz) |
| Does learning from six other data sets beat learning from three? | negative, exploratory | **NOT SHOWN** | better in 4 of 7 sets; six against one: 7 of 7 | [shares.csv](forecast-mixtures-2026-12-30/shares.csv) |
| Do first looks that were not the best of many hold in the exam? | verification, exploratory | **DESCRIPTIVE** | 8 of 9 kept at least 81% of their size | [pairs.csv](first-looks-against-exams-2026-12-30/pairs.csv) |
| Do first looks picked as the best of many hold in the exam? | verification, exploratory | **DESCRIPTIVE** | 0 of 2 | [pairs.csv](first-looks-against-exams-2026-12-30/pairs.csv) |
| Does the most similar other data set make a better start than equal weights? | transfer, exploratory | **NOT SHOWN** | +2.4% error [-5.0, +9.8], worst set +19.2% | [rows_teachers.csv](experience-on-real-series-2026-12-30/rows_teachers.csv) |
| Does learning weights on the own past beat equal weights? | first order, exploratory | **DESCRIPTIVE** | -7.4% error [-12.7, -2.1], better in 7 of 7 sets; equal weights are a weak rival, so no gain is claimed | [rows_teachers.csv](experience-on-real-series-2026-12-30/rows_teachers.csv) |
| Does a group of seven methods beat one plain method? | negative, exploratory | **NOT SHOWN** | -1.1% error [-9.7, +7.4], better in 5 of 7 sets | [rows_group.csv](experience-on-real-series-2026-12-30/rows_group.csv) |
| Do copies among the voters make a range look safer than it is? | verification, exploratory | **DESCRIPTIVE** | with 20 copies an 80% range held 66%; with one vote per source 81% | [rows_copies.csv](experience-on-real-series-2026-12-30/rows_copies.csv) |
| Do five signs warn better of a poor forecast than the mean past error? | negative, exploratory | **NOT SHOWN** | -1.6% [-7.3, +4.2] | [rows_warning.csv](experience-on-real-series-2026-12-30/rows_warning.csv) |
| Does automatic repair of bad last values help on clean data? | negative, exploratory | **DESCRIPTIVE** | no: error 1.196 against 1.144; it helps with large planted faults | [rows_bad_values.csv](experience-on-real-series-2026-12-30/rows_bad_values.csv) |
| Does any rule for the next skill beat equal shares? | negative, exploratory | **NOT SHOWN** | none beyond doubt; weakest first -2.0 to -5.6 points | [rows_skills.csv](experience-on-real-series-2026-12-30/rows_skills.csv) |
| Does the simplest twin, started from the measured time, forecast better than "nothing changes"? | first order, exploratory | **SUPPORTED** | -0.250 in error (-0.307 to -0.193), found afterwards | [forecasts.csv](digital-twin-real-job-queues-2026-12-30/forecasts.csv) |
| Does it help when the twin chooses a structure? | first order, exploratory | **NOT SHOWN** | +0.074 in error (-0.019 to +0.167), minus would help | [forecasts.csv](digital-twin-real-job-queues-2026-12-30/forecasts.csv) |
| Does choosing a structure help when the real system has a part the twin does not know? | first order, exploratory | **CONTRADICTED** | +0.625 in error (+0.488 to +0.763) | [forecasts.csv](digital-twin-real-job-queues-2026-12-30/forecasts.csv) |
| Does the twin notice a part it does not know? | first order, exploratory | **DESCRIPTIVE** | alarm in 24 of 24 such systems and in 0 of 72 others; one size of pause | [forecasts.csv](digital-twin-real-job-queues-2026-12-30/forecasts.csv) |
| When an old condition returns, does comparing the pictures help a library of older models? | first order | **SUPPORTED** | +0.627 points per answer (+0.522 to +0.732) | [rows-0.txt.gz](changing-conditions-digits-2026-12-30/rows-0.txt.gz) |
| Over all conditions, is it better than the known rule of nearest known pictures? | first order | **SUPPORTED** | +0.165 (+0.099 to +0.230) | [rows-0.txt.gz](changing-conditions-digits-2026-12-30/rows-0.txt.gz) |
| When an old condition returns, is it better than the known rule? | first order | **NOT SHOWN** | +0.038 (-0.015 to +0.091) | [rows-0.txt.gz](changing-conditions-digits-2026-12-30/rows-0.txt.gz) |
| Over all conditions, is it better than starting again after an alarm? | first order | **SUPPORTED** | +0.094 (+0.080 to +0.107) | [rows-0.txt.gz](changing-conditions-digits-2026-12-30/rows-0.txt.gz) |
| In really new conditions, is it better than refusing every question? | first order | **NOT SHOWN** | -0.018 (-0.054 to +0.018); clearly worse if a wrong answer costs 3 | [rows-0.txt.gz](changing-conditions-digits-2026-12-30/rows-0.txt.gz) |
| Do 10 well chosen checks beat 10 random ones, in both worlds? | negative | **NOT SHOWN** | flights +3.66 (+2.35 to +4.97), stocks -0.18 (-0.49 to +0.14) | [days.csv](which-answers-to-check-2026-12-29/days.csv) |
| Do 20 well chosen checks beat a plain vote, in both worlds? | negative | **NOT SHOWN** | flights +12.85 (+12.21 to +13.49), stocks -0.07 (-0.63 to +0.48) | [days.csv](which-answers-to-check-2026-12-29/days.csv) |
| Does counting copies only once help, in both worlds? | negative | **NOT SHOWN** | flights +0.70 (+0.39 to +1.01), stocks -0.03 (-0.65 to +0.60) | [days.csv](which-answers-to-check-2026-12-29/days.csv) |
| Does stopping by the value of information beat a fixed exam? | benchmark | **SUPPORTED** | +0.0028 [+0.0023, +0.0032] | [cells.json](when-to-stop-an-exam-2026-12-29/cells.json) |
| Does it beat two simple tuned limits? | negative | **NOT SHOWN** | -0.0002 [-0.0007, +0.0002] | [cells.json](when-to-stop-an-exam-2026-12-29/cells.json) |
| Does learning the noise help the rule? | benchmark | **SUPPORTED** | +0.0034 [+0.0030, +0.0039] | [learn_cells.json](when-to-stop-an-exam-2026-12-29/learn_cells.json) |
| Does the learning rule beat two tuned limits? | benchmark | **SUPPORTED** | +0.0037 [+0.0027, +0.0046] | [learn_cells.json](when-to-stop-an-exam-2026-12-29/learn_cells.json) |
| Does it beat never changing anything, on average? | benchmark | **SUPPORTED** | +0.0157 [+0.0112, +0.0203]; worse in three of six situations | [learn_cells.json](when-to-stop-an-exam-2026-12-29/learn_cells.json) |
| Do two abilities together give more than the sum of their gains, in points? | first order | **SUPPORTED** | +10.8 points [+7.5, +14.1] | [worlds.csv](two-abilities-2026-12-29/worlds.csv) |
| Also on a scale without floor and ceiling? | first order | **SUPPORTED** | +0.48 log odds [+0.28, +0.69] | [worlds.csv](two-abilities-2026-12-29/worlds.csv) |
| Are both together better than the better single ability? | first order | **SUPPORTED** | +10.4 points [+7.8, +13.1] | [worlds.csv](two-abilities-2026-12-29/worlds.csv) |
| Is there at least 0.05 points of room above a strong usual method? | negative, exploratory | **CONTRADICTED** | +0.019 (+0.009 to +0.030) and +0.015 (+0.007 to +0.023) points per fact | [rows_strong_test12.csv.gz](textbook-is-enough-2026-12-29/rows_strong_test12.csv.gz) |
| Does our earlier method beat a strong usual one? | negative, exploratory | **CONTRADICTED** | -0.050 (-0.066 to -0.033) and -0.051 (-0.067 to -0.036) points per fact | [rows_strong_test12.csv.gz](textbook-is-enough-2026-12-29/rows_strong_test12.csv.gz) |
| Does our best method solve more circuit problems than a textbook method? | negative, exploratory | **CONTRADICTED** | 86.4 against 54.2 and 87.1 against 53.7 of 100, textbook method better in 90 of 90 worlds | [textbook.csv](strong-rivals-2026-12-29/textbook.csv) |
| Do five generations make smaller circuits than one run with the same work? | negative, exploratory | **NOT SHOWN** | mean 328.7 against 330.3 gates, three seeds | [generations.csv](strong-rivals-2026-12-29/generations.csv) |
| Is there room for better planning when the chances are known? | first order, exploratory | **NOT SHOWN** | textbook look-ahead reaches 99.3% of the possible money | [planning_known.csv](strong-rivals-2026-12-29/planning_known.csv) |
| Is our planner that notices change better than textbook methods over twelve projects? | negative, exploratory | **NOT SHOWN** | 97.8% against 98.0% of the possible money, 58 development worlds | [planning_series.csv](strong-rivals-2026-12-29/planning_series.csv) |
| Does the found rule beat best fit on familiar kinds? | closed loop | **SUPPORTED** | -1.33 [-1.59, -1.07] points | [exam-0.jsonl](small-switch-and-learning-2026-12-29/compact/exam-0.jsonl) |
| Does it carry over to unseen kinds? | closed loop | **SUPPORTED** | -0.97 [-1.25, -0.69] points | [exam-0.jsonl](small-switch-and-learning-2026-12-29/compact/exam-0.jsonl) |
| No loss against the full memory? | negative | **NOT SHOWN** | -0.08 [-0.28, +0.13] | [exam-0.jsonl](small-switch-and-learning-2026-12-29/compact/exam-0.jsonl) |
| Do ten kept examples per world prevent forgetting? | closed loop | **SUPPORTED** | -0.312 [-0.384, -0.243] points | [exam-rows-0.jsonl](small-switch-and-learning-2026-12-29/lifelong/exam-rows-0.jsonl) |
| Is a brain-inspired memory better than an ordinary regression on this task? | negative | **CONTRADICTED** | +0.909 [+0.760, +1.065] points of loss | [rows.json](small-switch-and-learning-2026-12-29/paradigm/rows.json) |
| Does an AI critic find more planted errors than a fixed program? | verification | **NOT SHOWN** | 22 of 22 each, no study on which they differed | [key.jsonl](self-critic-test-2026-12-29/key.jsonl) |
| Does the AI critic leave good work alone? | verification | **SUPPORTED** | 0 of 56 good studies rejected, one-sided 95% limit 5.2%, allowed 20% | [answers_c1.jsonl](self-critic-test-2026-12-29/answers_c1.jsonl) |
| Does the process CAIN chose make better improvements than its first one? | second order | **SUPPORTED** | +0.067 [+0.059, +0.076], 40 campaigns; repeat +0.077 | [campaigns.csv](second-order-audit-2026-12-29/e172/campaigns.csv) |
| Does that carry over to a wording it never saw? | second order, exploratory | **NOT SHOWN** | 0.000 in 40 of 40 campaigns | [campaigns.csv](second-order-audit-2026-12-29/e172/campaigns.csv) |
| Is each of two generations better than its parent? | generations | **SUPPORTED** | +0.081, then +0.180, 4 of 4 chains | [sealed_rows.jsonl](second-order-audit-2026-12-29/e179/sealed_rows.jsonl) |
| Do gains build up over three generations, as the plan required? | generations | **NOT SHOWN** | every chain stopped after two | [sealed_rows.jsonl](second-order-audit-2026-12-29/e179/sealed_rows.jsonl) |
| Does a single generation with half the computing find as much as two? | generations, exploratory | **CONTRADICTED** | worse in 6 of 6 lines, -0.06 to -0.10 | [campaigns.csv](second-order-audit-2026-12-29/one_generation/campaigns.csv) |
| Is it better to change only the population settings? | evolution | **SUPPORTED** | +0.064 [+0.039, +0.090] | [rows.jsonl](search-policy-studies-2026-12-29/results/rows.jsonl) |
| Does an archive with credit help? | evolution | **NOT SHOWN** | +0.021 [-0.003, +0.044] | [rows.jsonl](search-policy-studies-2026-12-29/results/rows.jsonl) |
| Are both ideas together more than their sum? | evolution | **NOT SHOWN** | +0.051 [-0.004, +0.106] | [rows.jsonl](search-policy-studies-2026-12-29/results/rows.jsonl) |
| Does choosing by score beat accepting every change? | negative | **CONTRADICTED** | -0.078 [-0.115, -0.041] | [rows.jsonl](search-policy-studies-2026-12-29/results/rows.jsonl) |
| Does the credit rule itself help? | evolution | **NOT SHOWN** | +0.005 [-0.015, +0.025] | [rows.jsonl](search-policy-studies-2026-12-29/results/rows.jsonl) |
| Do evolved policies beat random settings? | negative, exploratory | **CONTRADICTED** | evolved +0.220 to +0.312, random settings +0.341 | [rows.jsonl](search-policy-studies-2026-12-29/results/rows.jsonl) |
| Are four generations better than one long run? | generations, exploratory | **NOT SHOWN** | -0.003 [-0.094, +0.089] | [rows.jsonl](search-policy-studies-2026-12-29/results/rows.jsonl) |
| Do formulas that see the bins beat sum of squares on streams of 2,000 items? | first order | **SUPPORTED** | +0.20 [+0.07, +0.33] points of waste, second program | [rows.jsonl](search-policy-studies-2026-12-29/results/rows.jsonl) |
| Do these formulas still beat the known rules on streams of 5,000 items? | negative | **CONTRADICTED** | they lose to sum of squares by 0.34 and 0.56 points, to SS' by 0.33 and 0.75 | [rows.jsonl](search-policy-studies-2026-12-29/results/rows.jsonl) |
| Does each of five generations gain in one fresh run? | generations, exploratory | **NOT SHOWN** | two of five steps gained, then zero | [generational_comparison.json](rsix-levels-2026-12-29/generational_comparison.json) |
| Is the G5 search policy better than that of G0 at equal compute? | second order, exploratory | **NOT SHOWN** | -0.0016 [-0.0388, +0.0370], 10 episodes | [second_order.json](rsix-levels-2026-12-29/second_order.json) |
| How does the line score on a new split and budget of the same kinds of task? | transfer, exploratory | **DESCRIPTIVE** | 0.485 at G0, 0.672 at G5, random 0.500; no other kind of task | [transfer_results.json](rsix-levels-2026-12-29/transfer_results.json) |
| Does a chosen question give more correct repairs than a random one? | closed loop | **SUPPORTED** | +10.6 [+4.2, +17.6] points | [rows-0.jsonl](repair-questions-and-real-forecasts-2026-12-29/repair/rows-0.jsonl) |
| Does a vote among passing edits help? | negative | **NOT SHOWN** | +2.2 [-1.0, +6.1] points | [rows-1.jsonl](repair-questions-and-real-forecasts-2026-12-29/repair/rows-1.jsonl) |
| Do found equations beat similar past states from unusual starts? | closed loop | **SUPPORTED** | -0.675 [-1.239, -0.152]; simulation | [rows-0.jsonl](repair-questions-and-real-forecasts-2026-12-29/dynamics/rows-0.jsonl) |
| Do they beat a simple rule on real El Nino records? | negative | **NOT SHOWN** | -0.003 [-0.161, +0.144] degrees | [rows.jsonl](repair-questions-and-real-forecasts-2026-12-29/elnino/rows.jsonl) |
| Do earlier formulas waste bins for ever on some stream? | negative, exploratory | **SUPPORTED** | 51 cases accepted by Lean: 50 of 60 formulas and best fit | [index.json](packing-proofs-lean-2026-12-29/index.json) |
| Can a mission go on after a crash without doing anything irreversible twice? | verification | **SUPPORTED** | 0 of 20,000 missions; asks a person in 43.9% | [missions.csv](missions-that-survive-crashes-2026-12-29/missions.csv) |
| Does it ask less often than always asking? | verification | **SUPPORTED** | 43.9% against 58.4% of missions | [missions.csv](missions-that-survive-crashes-2026-12-29/missions.csv) |
| Does a record of the sources beat a new start in every round? | first order, exploratory | **SUPPORTED** | +0.062 (+0.035 to +0.090), again +0.054 (+0.032 to +0.075) points per fact | [rows_controls.csv](memory-of-sources-2026-12-29/rows_controls.csv) |
| Does the right record beat a record with mixed-up names? | first order, exploratory | **SUPPORTED** | +0.056 (+0.032 to +0.080) points per fact | [rows_controls.csv](memory-of-sources-2026-12-29/rows_controls.csv) |
| Does the record do better than all raw statements at once? | first order, exploratory | **CONTRADICTED** | -0.033 (-0.050 to -0.017) points per fact | [rows_controls.csv](memory-of-sources-2026-12-29/rows_controls.csv) |
| Does the advantage of the record grow over the rounds? | first order, exploratory | **NOT SHOWN** | +0.039 (-0.041 to +0.120) from round 2 to round 5 | [rows_first.csv](memory-of-sources-2026-12-29/rows_first.csv) |
| Does looking ahead pack better than best fit? | closed loop | **SUPPORTED** | -0.90 [-1.21, -0.59] points, second set -0.97 [-1.32, -0.61] | [rows.jsonl](look-ahead-packing-2026-12-29/original/rows.jsonl) |
| Does choosing again beat choosing once? | closed loop | **NOT SHOWN** | -0.60 [-1.11, -0.09], but second set -0.27 [-0.76, +0.23] | [rows.jsonl](look-ahead-packing-2026-12-29/original/rows.jsonl) |
| Does it need true information about its stream? | closed loop | **SUPPORTED** | -0.54 [-0.94, -0.15], second set -0.49 [-0.83, -0.15] | [rows.jsonl](look-ahead-packing-2026-12-29/original/rows.jsonl) |
| Is random mixing of two rules better than best fit? | negative | **NOT SHOWN** | +0.31 [-0.38, +1.00] | [rows.jsonl](look-ahead-packing-2026-12-29/original/rows.jsonl) |
| Does a cheap version beat best fit? | negative | **NOT SHOWN** | -0.15 [-0.31, +0.01] | [rows.jsonl](look-ahead-packing-2026-12-29/original/rows.jsonl) |
| Do learned running times beat the times senders state? | first order | **NOT SHOWN** | +0.000 in the known kind; -0.005 in the other kind, contradicted there | [rows-0.txt.gz](job-queue-unknown-times-2026-12-29/rows-0.txt.gz) |
| Does learning the speed of each machine help? | first order | **NOT SHOWN** | -0.000 and +0.001 of the value in time | [rows-0.txt.gz](job-queue-unknown-times-2026-12-29/rows-0.txt.gz) |
| Does weighing the chance to be in time beat the textbook rule? | first order | **SUPPORTED** | +0.006 and +0.010 of the value in time, too small to matter by the plan | [rows-0.txt.gz](job-queue-unknown-times-2026-12-29/rows-0.txt.gz) |
| Does keeping the big machine free help? | first order | **NOT SHOWN** | +0.002 in the known kind; +0.003 in the other kind, supported there but too small to matter | [rows-0.txt.gz](job-queue-unknown-times-2026-12-29/rows-0.txt.gz) |
| Does swapping a running job for a better one help? | first order | **SUPPORTED** | +0.046 and +0.041 of the value in time, with more machine time wasted | [rows-0.txt.gz](job-queue-unknown-times-2026-12-29/rows-0.txt.gz) |
| Does our elaborate rule beat the textbook rule with swaps? | first order | **CONTRADICTED** | -0.004 (-0.006 to -0.002) in the known kind; -0.003 (-0.005 to 0.000) in the other, not shown | [rows-0.txt.gz](job-queue-unknown-times-2026-12-29/rows-0.txt.gz) |
| Does refuting on new data lower the share of false findings? | closed loop | **SUPPORTED** | -7.6 [-10.7, -4.3] points | [rows.jsonl](hypotheses-proofs-tracing-2026-12-29/science/rows.jsonl) |
| Does it give more true findings than a strict search? | negative | **CONTRADICTED** | -0.98 [-1.17, -0.79] per investigation | [rows.jsonl](hypotheses-proofs-tracing-2026-12-29/science/rows.jsonl) |
| Does Lean accept the generated proofs? | closed loop, exploratory | **SUPPORTED** | 93 of 93; old mathematics | [found.json](hypotheses-proofs-tracing-2026-12-29/conjecture/found.json) |
| Does tracing find planted errors on result pages? | closed loop, exploratory | **DESCRIPTIVE** | 1,731 of 2,000 found | [plant.txt](hypotheses-proofs-tracing-2026-12-29/trace/plant.txt) |
| Does the governed loop carry a real search through all its steps? | governance, exploratory | **SUPPORTED** | two trial generations adopted, 386 and 365 gates, no wrong circuit | [record.json](governed-loop-trials-2026-12-29/record.json) |
| Do the 18 published steps of E181 follow from its rows? | verification, exploratory | **DESCRIPTIVE** | all 18 recalculated, no difference; six ready-made changes, 91% of the gain in the first three generations | [e181_steps.csv](foundation-audit-2026-12-29/e181_steps.csv) |
| Has the main system improved five times in a row? | verification, exploratory | **DESCRIPTIVE** | no: 3 of 5, 2 of 5 and 2 of 5 in three lines | [lines.csv](foundation-audit-2026-12-29/lines.csv) |
| Do the agent's forecasts agree with the outcomes of 54 planned tests? | negative, exploratory | **DESCRIPTIVE** | made-up problems 73% against 84% come true; real records 51% against 0 of 9 | [forecasts.csv](forecasts-against-outcomes-2026-12-29/forecasts.csv) |
| Is G2 better than greedy? | evolution | **SUPPORTED** | -0.274 [-0.359, -0.186] points of waste | [rows.jsonl](five-tests-no-compounding-2026-12-29/g2/rows.jsonl) |
| Is G2 better than its predecessor G1? | evolution | **CONTRADICTED** | +0.095 [+0.016, +0.175] points of waste | [rows.jsonl](five-tests-no-compounding-2026-12-29/g2/rows.jsonl) |
| Do two generations of an evolving search policy compound? | evolution | **NOT SHOWN** | all four planned gates failed | [rows.jsonl](five-tests-no-compounding-2026-12-29/compounding/rows.jsonl) |
| Is a milder exam for accepting changes better? | evolution | **SUPPORTED** | +0.030 [+0.015, +0.046] | [rows.jsonl](five-tests-no-compounding-2026-12-29/policy-search/rows.jsonl) |
| Are four generations equal to one long run within 0.05? | evolution | **SUPPORTED** | +0.020 [-0.006, +0.046] | [rows.jsonl](five-tests-no-compounding-2026-12-29/policy-search/rows.jsonl) |
| Is CAIN's policy search better than racing? | evolution | **CONTRADICTED** | -0.254 [-0.293, -0.216] | [rows.jsonl](five-tests-no-compounding-2026-12-29/policy-search/rows.jsonl) |
| Does evolution beat both its start and random search? | evolution | **NOT SHOWN** | against the start +0.025 [-0.005, +0.055], against random +0.064 [+0.027, +0.101] | [rows.jsonl](five-tests-no-compounding-2026-12-29/policy-search/rows.jsonl) |
| Does the solver improve five times in a row? | generations, exploratory | **NOT SHOWN** | one to three steps up in six trial chains | [chains.csv](five-generation-trials-2026-12-29/chains.csv) |
| Do five generations beat one plain search? | negative, exploratory | **NOT SHOWN** | plain search 0.602 after 1,000 scores; chains ended between 0.51 and 0.61 | [plain_search.csv](five-generation-trials-2026-12-29/plain_search.csv) |
| Does a fixed top level find an improver better than guessing? | second order, exploratory | **NOT SHOWN** | +0.023 (standard error 0.0099) over six chains; second session +0.013 (0.0095) | [improver_retest.csv](five-generation-trials-2026-12-29/improver_retest.csv) |
| Does the improver change at all in the first setting? | negative, exploratory | **NOT SHOWN** | replaced in 0 of 10 generations, two chains | [first_setting.csv](five-generation-trials-2026-12-29/first_setting.csv) |
| Does choosing experiments by expected information find causes sooner than chance? | first order | **SUPPORTED** | error -0.0133 (-0.0193 to -0.0072), 400 worlds | [rows.tar.xz](finding-causes-exam-2026-12-29/rows.tar.xz) |
| Does it find causes sooner than a fixed order? | first order | **SUPPORTED** | error -0.0115 (-0.0172 to -0.0058), 400 worlds | [rows.tar.xz](finding-causes-exam-2026-12-29/rows.tar.xz) |
| Can a learned rule for choosing experiments beat the textbook rule? | second order | **NOT SHOWN** | error +0.0048 (-0.0012 to +0.0108), 400 worlds | [rows.tar.xz](finding-causes-exam-2026-12-29/rows.tar.xz) |
| Are causal claims reliable when a cause is hidden, if a direct experiment confirms them? | verification | **SUPPORTED** | 0 false of 315 claims, at most 1.7% | [rows.tar.xz](finding-causes-exam-2026-12-29/rows.tar.xz) |
| What-if questions: does the right assumption about noise beat the wrong one? | first order | **SUPPORTED** | error -0.0132 (-0.0141 to -0.0124), 400 worlds; nearly a check | [rows.tar.xz](finding-causes-exam-2026-12-29/rows.tar.xz) |
| When one other mechanism changes, do causes predict better than all correlations? | negative | **CONTRADICTED** | error +0.0124 (+0.0084 to +0.0164), 423 worlds | [rows.tar.xz](finding-causes-exam-2026-12-29/rows.tar.xz) |
| Eight steps ahead with one variable held: does a step model beat a fair average? | first order | **SUPPORTED** | error -0.0128 (-0.0148 to -0.0109), 600 worlds; nearly a check | [rows.tar.xz](finding-causes-exam-2026-12-29/rows.tar.xz) |
| Do inherited arrows help more than inheriting only how common arrows are? | first order | **SUPPORTED** | error -0.0460 (-0.0537 to -0.0384), 60 lines | [rows.tar.xz](finding-causes-exam-2026-12-29/rows.tar.xz) |
| Does doubt keep the cost of false inheritance under 0.02? | first order | **SUPPORTED** | error +0.0050 (-0.0018 to +0.0118), 60 lines | [rows.tar.xz](finding-causes-exam-2026-12-29/rows.tar.xz) |
| Does more data still help from generation 2 to 5? (Not better learning) | first order | **SUPPORTED** | error -0.0132 (-0.0206 to -0.0058), 60 lines | [rows.tar.xz](finding-causes-exam-2026-12-29/rows.tar.xz) |
| Does the software foresee damage better than the best simple rule? | first order | **SUPPORTED** | -0.126 [-0.156, -0.096] | [exam-rows-0.jsonl](failure-cascades-2026-12-29/exam-rows-0.jsonl) |
| Does it foresee the point of collapse better? | first order | **SUPPORTED** | -2.5 parts [-3.6, -1.4] | [exam-rows-0.jsonl](failure-cascades-2026-12-29/exam-rows-0.jsonl) |
| Is its protection plan better than a simple plan? | first order | **NOT SHOWN** | -0.006 [-0.014, +0.001] | [exam-rows-0.jsonl](failure-cascades-2026-12-29/exam-rows-0.jsonl) |
| Does it name how failures spread in more than 75%? | first order | **SUPPORTED** | 0.88 [0.81, 0.94] | [exam-rows-0.jsonl](failure-cascades-2026-12-29/exam-rows-0.jsonl) |
| Is it better than a curve of damage by size? | first order | **SUPPORTED** | -0.096 [-0.128, -0.066] | [exam-rows-0.jsonl](failure-cascades-2026-12-29/exam-rows-0.jsonl) |
| Does stopping a late choice make a learned chooser cheaper on new kinds? | evolution | **SUPPORTED** | 0.77 [0.66, 0.88] | [exam-rows-0.jsonl](designed-schedules-2026-12-29/choose/exam-rows-0.jsonl) |
| Is the learned chooser cheaper than a simple fixed rule? | evolution | **NOT SHOWN** | 1.04 [0.94, 1.16] | [exam-rows-0.jsonl](designed-schedules-2026-12-29/choose/exam-rows-0.jsonl) |
| Does more varied experience help on new kinds? | evolution | **NOT SHOWN** | 0.93 [0.82, 1.05] | [exam-rows-0.jsonl](designed-schedules-2026-12-29/choose/exam-rows-0.jsonl) |
| Does the chooser's confidence match the facts on new kinds? | evolution | **CONTRADICTED** | +0.151 [+0.105, +0.201], too sure | [exam-rows-0.jsonl](designed-schedules-2026-12-29/choose/exam-rows-0.jsonl) |
| Do inputs that look important drive the choice? | evolution | **NOT SHOWN** | rank agreement +0.45, p 0.11 | [exam-rows-0.jsonl](designed-schedules-2026-12-29/choose/exam-rows-0.jsonl) |
| Are evolved schedules cheaper than four rivals on new kinds? | evolution | **SUPPORTED** | 0.92 [0.88, 0.96], 0.86 [0.83, 0.89], 0.93 [0.90, 0.96], 0.91 [0.87, 0.94] | [exam-rows-0.jsonl](designed-schedules-2026-12-29/invent/exam-rows-0.jsonl) |
| Does an adapting coordinator beat the best single search method? | negative | **NOT SHOWN** | -0.039 (-0.131 to +0.052), minus = better | [coordination.csv](coordination-and-memory-2026-12-29/coordination.csv) |
| Does an adapting coordinator beat a learned fixed plan? | negative | **NOT SHOWN** | -0.025 (-0.091 to +0.042) | [coordination.csv](coordination-and-memory-2026-12-29/coordination.csv) |
| Does the coordinator beat plain rotation? | first order | **SUPPORTED** | -0.152 (-0.246 to -0.058) | [coordination.csv](coordination-and-memory-2026-12-29/coordination.csv) |
| Do search methods help each other by handing solutions on? | first order | **SUPPORTED** | -0.208 (-0.344 to -0.073) | [coordination.csv](coordination-and-memory-2026-12-29/coordination.csv) |
| Does a learned fixed plan beat the best single search method? | negative | **NOT SHOWN** | -0.015 (-0.098 to +0.068) | [coordination.csv](coordination-and-memory-2026-12-29/coordination.csv) |
| Does a memory of earlier problems beat the method that was best on average? | negative | **NOT SHOWN** | +0.013 (-0.072 to +0.097) | [memory.csv](coordination-and-memory-2026-12-29/memory.csv) |
| Does the content of the memory matter? | negative | **NOT SHOWN** | +0.003 (-0.079 to +0.085) | [memory.csv](coordination-and-memory-2026-12-29/memory.csv) |
| Do lessons from other kinds of problems help? | negative | **NOT SHOWN** | -0.005 (-0.085 to +0.075) | [memory.csv](coordination-and-memory-2026-12-29/memory.csv) |
| Do four generations that inherit beat one long run with the same tasks? | negative, exploratory | **NOT SHOWN** | -0.003, standard error 0.042, 12 chains | [inheriting.csv](coordination-and-memory-2026-12-29/inheriting.csv) |
| Does the training score predict the gain on new tasks? | verification, exploratory | **DESCRIPTIVE** | +0.370 in training, +0.047 on new tasks; exam 14 of 14 accepted changes really better, 20 of 34 refused ones too | [exams.csv](coordination-and-memory-2026-12-29/exams.csv) |
| Does growing knowledge beat one hand-over at half time on new problems? | first order | **SUPPORTED** | +3.2 points [+0.7, +5.6] | [worlds.csv](compounding-45-worlds-2026-12-29/worlds.csv) |
| Does it beat one early hand-over? | first order | **SUPPORTED** | +4.6 points [+2.1, +7.1] | [worlds.csv](compounding-45-worlds-2026-12-29/worlds.csv) |
| Does it beat no hand-over while learning? | first order | **SUPPORTED** | +8.9 points [+6.4, +11.5] | [worlds.csv](compounding-45-worlds-2026-12-29/worlds.csv) |
| Does it beat a memory of random circuits? | first order | **SUPPORTED** | +26.3 points [+23.4, +29.3] | [worlds.csv](compounding-45-worlds-2026-12-29/worlds.csv) |
| Does it solve more learning problems than one hand-over at half time? | first order | **SUPPORTED** | +14.2 points [+12.1, +16.3] | [worlds.csv](compounding-45-worlds-2026-12-29/worlds.csv) |
| Control: does it still win on new problems when the rival has the same six rounds? | first order, exploratory | **SUPPORTED** | +3.7 points [+1.4, +6.1] | [control.csv](compounding-45-worlds-2026-12-29/control.csv) |
| Control: does it still solve more learning problems? | first order, exploratory | **SUPPORTED** | +17.6 points [+15.5, +19.8] | [control.csv](compounding-45-worlds-2026-12-29/control.csv) |
| Control: does it still win on new problems when the rival has 35% more computing? | first order, exploratory | **NOT SHOWN** | 0.0 points [-2.5, +2.6] | [control_time.csv](compounding-45-worlds-2026-12-29/control_time.csv) |
| Control: does it still solve more learning problems than that rival? | first order, exploratory | **SUPPORTED** | +9.2 points [+6.9, +11.5] | [control_time.csv](compounding-45-worlds-2026-12-29/control_time.csv) |
| Does an experiment make fewer false causal claims than prediction? | benchmark | **SUPPORTED** | -61.5 points [-63.4, -59.6] | [rows.jsonl](causal-methods-known-truth-2026-12-29/rows.jsonl) |
| Does an experiment find more true causes than PC? | benchmark | **SUPPORTED** | +48.3 points [+41.6, +55.1] | [rows.jsonl](causal-methods-known-truth-2026-12-29/rows.jsonl) |
| Do hidden causes make PC worse? | benchmark | **SUPPORTED** | +19.2 points [+3.7, +35.6] false claims | [rows.jsonl](causal-methods-known-truth-2026-12-29/rows.jsonl) |
| Does learning which sensor to trust find the position more often? | closed loop | **SUPPORTED** | +0.016 and +0.038 of the readings | [rows-0.txt.gz](agent-in-a-grid-world-2026-12-29/rows-0.txt.gz) |
| Does learning each kind of ground make outcomes less surprising? | closed loop | **SUPPORTED** | surprise -0.150 and -0.069, less is better | [rows-0.txt.gz](agent-in-a-grid-world-2026-12-29/rows-0.txt.gz) |
| Does planning again after every step beat one plan? | closed loop | **SUPPORTED** | +0.482 and +0.204 points per mission | [rows-0.txt.gz](agent-in-a-grid-world-2026-12-29/rows-0.txt.gz) |
| Does learning the ground raise the score? | closed loop | **SUPPORTED** | +0.113 and +0.046 points per mission | [rows-0.txt.gz](agent-in-a-grid-world-2026-12-29/rows-0.txt.gz) |
| Do three rovers that share beat three alone? | closed loop | **SUPPORTED** | +0.025 and +0.020 points per mission | [rows-0.txt.gz](agent-in-a-grid-world-2026-12-29/rows-0.txt.gz) |
| Do three rovers that share beat one rover with all their missions? | closed loop | **NOT SHOWN** | +0.013 (-0.014 to +0.040) in the known kind; +0.032 (+0.002 to +0.062) in the harder kind, supported there, barely | [rows-0.txt.gz](agent-in-a-grid-world-2026-12-29/rows-0.txt.gz) |
| Does checking who said it help when one member lies? | closed loop | **NOT SHOWN** | supported in the known kind, +0.044; not shown in the harder kind, -0.011 (-0.033 to +0.011) | [rows-0.txt.gz](agent-in-a-grid-world-2026-12-29/rows-0.txt.gz) |
| Does going to the proven expert beat the best adviser so far? | first order | **SUPPORTED** | +0.095 and +0.057 points per question | [rows-264007877.txt.gz](advisers-with-common-errors-2026-12-29/rows-264007877.txt.gz) |
| Do the best few advisers beat the one expert? | first order | **SUPPORTED** | +0.055 and +0.034 points per question | [rows-264007877.txt.gz](advisers-with-common-errors-2026-12-29/rows-264007877.txt.gz) |
| Does paying only for useful advice beat the best few? | first order | **SUPPORTED** | +0.024 and +0.017 points per question | [rows-264007877.txt.gz](advisers-with-common-errors-2026-12-29/rows-264007877.txt.gz) |
| Does seeing common errors beat the best usual method? | first order | **SUPPORTED** | +0.019 and +0.013 points per question | [rows-264007877.txt.gz](advisers-with-common-errors-2026-12-29/rows-264007877.txt.gz) |
| Does seeing common errors beat textbook weighting? | first order | **SUPPORTED** | +0.127 and +0.159 points per question, a weaker rival | [rows-264007877.txt.gz](advisers-with-common-errors-2026-12-29/rows-264007877.txt.gz) |
| Do settings found by a program beat settings made by hand? | first order | **SUPPORTED** | +0.019 and +0.023 points per question | [rows-264007877.txt.gz](advisers-with-common-errors-2026-12-29/rows-264007877.txt.gz) |
| Do sureness and common errors together beat corrected sureness alone? | first order | **SUPPORTED** | +0.085 and +0.086 points per question; still worse than common errors alone | [rows-264007877.txt.gz](advisers-with-common-errors-2026-12-29/rows-264007877.txt.gz) |
| Does 16 times the compute help at home? | evolution | **SUPPORTED** | +1.41 points [+1.26, +1.56], 60 of 60 tasks | [rows.jsonl](scaling-study-2026-12-28/results/rows.jsonl) |
| Does a doubling bring less later? | evolution | **SUPPORTED** | +0.33 points [+0.25, +0.41] | [rows.jsonl](scaling-study-2026-12-28/results/rows.jsonl) |
| Is the best result better than best fit in foreign worlds? | transfer | **CONTRADICTED** | -11.38 points [-15.41, -7.80], worse on 60 of 60 tasks; median -3.5 | [rows.jsonl](scaling-study-2026-12-28/results/rows.jsonl) |
| Does 16 times the compute help in foreign worlds? | transfer | **NOT SHOWN** | +15.99 points [+5.67, +27.50], 32 to 28 tasks, p = 0.058 after correction | [rows.jsonl](scaling-study-2026-12-28/results/rows.jsonl) |
| Eight separate searches better than one, equal compute? | evolution | **CONTRADICTED** | -0.32 points [-0.40, -0.24] | [rows.jsonl](scaling-study-2026-12-28/results/rows.jsonl) |
| Fewer candidates with a longer exam better, equal compute? | evolution | **CONTRADICTED** | -0.89 points [-1.07, -0.72] | [rows.jsonl](scaling-study-2026-12-28/results/rows.jsonl) |
| Better than OpenEvolve's database, default settings? | evolution | **SUPPORTED** | -0.52 points of waste [-0.79, -0.25], 28 of 40 tasks | [rows.jsonl](parent-rule-recheck-2026-12-28/results/rows.jsonl) |
| Better than the same database with CAIN's cells? | evolution | **SUPPORTED** | -0.61 [-0.90, -0.33], 30 of 40 | [rows.jsonl](parent-rule-recheck-2026-12-28/results/rows.jsonl) |
| Better than the DGM rule? | evolution | **SUPPORTED** | -0.67 [-0.90, -0.45], 32 of 40 | [rows.jsonl](parent-rule-recheck-2026-12-28/results/rows.jsonl) |
| Better than the DGM rule with rescaled scores? | evolution | **SUPPORTED** | -0.58 [-0.82, -0.34], 31 of 40 | [rows.jsonl](parent-rule-recheck-2026-12-28/results/rows.jsonl) |
| Better than simple greedy search? | evolution, exploratory | **NOT SHOWN** | +0.07 [-0.26, +0.41], 17 of 40 | [rows.jsonl](parent-rule-recheck-2026-12-28/results/rows.jsonl) |
| Better than fresh random formulas? | evolution, exploratory | **NOT SHOWN** | -0.22 [-0.51, +0.08], 28 of 40 | [rows.jsonl](parent-rule-recheck-2026-12-28/results/rows.jsonl) |
| Improved improver better than the first one, twelve lines? | second order | **NOT SHOWN** | +0.147 points [+0.015, +0.280], p = 0.127 after correction | [rows.jsonl](improver-lines-2026-12-28/results/rows.jsonl) |
| Better than an improver changed at random? | second order | **NOT SHOWN** | +0.095 points [+0.001, +0.190], p = 0.146 after correction | [rows.jsonl](improver-lines-2026-12-28/results/rows.jsonl) |
| Third generation better than the first? | generations | **NOT SHOWN** | +0.036 points [-0.018, +0.090] | [rows.jsonl](improver-lines-2026-12-28/results/rows.jsonl) |
| Improved improver better in a world it never saw? | transfer | **NOT SHOWN** | +0.111 points [-0.018, +0.241] | [rows.jsonl](improver-lines-2026-12-28/results/rows.jsonl) |
| Do generations improve the score on held-out tasks? | first order, exploratory | **SUPPORTED** | 477 of 3,024 did; final score +0.086 [+0.074, +0.099] over the start in Stage 13 | [held_out_scores.csv](generation-history-2026-12-28/data/held_out_scores.csv) |
| Do improvements compound over generations? | generations, exploratory | **CONTRADICTED** | chance of another improvement 0.054 against 0.476 before the first; plateau | [held_out_scores.csv](generation-history-2026-12-28/data/held_out_scores.csv) |
| Do lineages improve again after inheriting an improvement? | generations, exploratory | **SUPPORTED** | 111 generations did, with gains about a third as large | [held_out_scores.csv](generation-history-2026-12-28/data/held_out_scores.csv) |
| Does inherited knowledge raise the number of improvement cycles? (Stage 13, planned) | second order | **NOT SHOWN** | difference 0.0, p = 0.54; final score +0.001 [-0.004, +0.005] | [generations.csv](generation-history-2026-12-28/data/generations.csv) |
| Is every generation of Stages 12 and 13 in the ledger of its signed campaign approval? | governance | **SUPPORTED** | 2,704 of 2,704; 96 further entries have no kept record | [stage13_ledger.jsonl](generation-history-2026-12-28/data/stage13_ledger.jsonl) |
| Do checked findings help later cycles? | evolution | **SUPPORTED** | +1.10 points [+0.98, +1.22], 59 of 60 lines | [rows.jsonl](feedback-study-2026-12-28/results/rows.jsonl) |
| Is it the evidence and not only starting material? | evolution | **SUPPORTED** | +0.74 points [+0.58, +0.89], 55 of 60 lines | [rows.jsonl](feedback-study-2026-12-28/results/rows.jsonl) |
| Does the advantage grow from cycles 2-4 to 6-8? | evolution | **SUPPORTED** | +0.31 points [+0.10, +0.53]; largest in cycle 5 | [rows.jsonl](feedback-study-2026-12-28/results/rows.jsonl) |
| Does learning which kinds of change work help? | evolution | **NOT SHOWN** | -0.09 points [-0.21, +0.03] | [rows.jsonl](feedback-study-2026-12-28/results/rows.jsonl) |
| Do checked findings help a new search in foreign worlds? | transfer | **SUPPORTED** | +0.59 points [+0.46, +0.71]; nearly all from one of two worlds | [rows.jsonl](feedback-study-2026-12-28/results/rows.jsonl) |
| Archive better than greedy search? | evolution | **NOT SHOWN** | -0.15 points [-0.46, +0.16] | [rows.jsonl](archive-study-2026-12-28/results/rows.jsonl) |
| Archive better than random search? | evolution | **SUPPORTED** | +0.28 points [+0.06, +0.51] | [rows.jsonl](archive-study-2026-12-28/results/rows.jsonl) |
| Improved improver better than the first, new tasks? | second order | **SUPPORTED** | +0.36 points [+0.12, +0.60]; random settings did as well | [rows.jsonl](archive-study-2026-12-28/results/rows.jsonl) |
| The same in a world it never saw? | transfer | **NOT SHOWN** | +0.27 points [+0.02, +0.52], p = 0.063 after correction | [rows.jsonl](archive-study-2026-12-28/results/rows.jsonl) |
| Does a learned way of making programs help on new kinds of tasks? | first order | **SUPPORTED** | +0.0038 [+0.0033, +0.0043], 60 lines | [learned_way_8_generations.csv](offline-experiments-2026-12-27/data/learned_way_8_generations.csv) |
| Does that gain keep growing over generations? | generations | **NOT SHOWN** | generation 8 minus 4: +0.0004 [-0.0000, +0.0009] | [learned_way_8_generations.csv](offline-experiments-2026-12-27/data/learned_way_8_generations.csv) |
| Does the gain survive learning other tasks? | transfer | **SUPPORTED** | kept, +0.0001 [-0.0003, +0.0004]; the second learning added nothing, so no proof against forgetting | [retention.csv](offline-experiments-2026-12-27/data/retention.csv) |
| Is the more frequent use of one part the main cause? | evolution | **CONTRADICTED** | at least half of the gain was predicted, a fifth was found | [causes_of_the_gain.csv](offline-experiments-2026-12-27/data/causes_of_the_gain.csv) |
| Is a crossover with only legal programs better? | negative | **CONTRADICTED** | -0.0084 [-0.0155, -0.0013] | [crossover_legal_children.csv](offline-experiments-2026-12-27/data/crossover_legal_children.csv) |
| Does keeping the structure help a crossover? | negative | **INVALID** | both arms were the same operator | [crossover_same_operator.csv](offline-experiments-2026-12-27/data/crossover_same_operator.csv) |
| Does choosing experiments by evidence beat a schedule? | evolution | **SUPPORTED** | +0.0061 [+0.0028, +0.0094], below the 0.01 called worthwhile | [research_strategy.csv](offline-experiments-2026-12-27/data/research_strategy.csv) |
| Does a mechanism predict part effects on unseen kinds? | transfer | **NOT SHOWN** | p = 0.25; far-reaching moves help on 12 of 12 kinds | [part_effects_unseen_kinds.csv](offline-experiments-2026-12-27/data/part_effects_unseen_kinds.csv) |
| Does the repaired reuse of parts improve the whole engine? | evolution, exploratory | **NOT SHOWN** | +0.0007 [-0.0032, +0.0045] | [reused_parts_whole_engine.csv](offline-experiments-2026-12-27/data/reused_parts_whole_engine.csv) |
| Does judging parts by context help? | evolution, exploratory | **NOT SHOWN** | no gain shown | [context_of_parts.csv](offline-experiments-2026-12-27/data/context_of_parts.csv) |
| Do teams beat one searcher at equal compute? | evolution, exploratory | **NOT SHOWN** | silent team -0.0126; no honest team won | [teams_pilot.csv](offline-experiments-2026-12-27/data/teams_pilot.csv) |
| Does testing champions again help? | evolution, exploratory | **DESCRIPTIVE** | +0.0291 [+0.0032, +0.0549], six lines, no plan | [champion_memory_6_lines.csv](offline-experiments-2026-12-27/data/champion_memory_6_lines.csv) |
| Does the first lead of the new credit repeat? | negative, exploratory | **NOT SHOWN** | all differences within the noise | [champion_memory_9_lines.csv](offline-experiments-2026-12-27/data/champion_memory_9_lines.csv) |
| Do 80 kinds of choice tasks leave room to improve? | benchmark | **CONTRADICTED** | 0 of 80 | [room_choice_80_kinds.csv](offline-experiments-2026-12-27/data/room_choice_80_kinds.csv) |
| Do ordering tasks leave room? First scan | benchmark | **CONTRADICTED** | 3 of 18, 9 needed | [room_ordering_first_scan.csv](offline-experiments-2026-12-27/data/room_ordering_first_scan.csv) |
| Do ordering tasks leave room? Second scan, new problems | benchmark | **SUPPORTED** | 13 of 18; a second chance after a failure | [room_ordering_second_scan.csv](offline-experiments-2026-12-27/data/room_ordering_second_scan.csv) |
| Learned search better than the original at equal compute? | first order, exploratory | **SUPPORTED** | +0.0186 [+0.0139, +0.0233] | [learned_search.csv](data/learned_search.csv) |
| Improver that improves itself better than a fixed one? | second order, exploratory | **NOT SHOWN** | +0.0018 [-0.0008, +0.0044], 16 lineages | [recursion.csv](data/recursion.csv) |
| Does stored knowledge help on an unseen kind? | transfer, exploratory | **CONTRADICTED** | -0.0141 [-0.0257, -0.0025] | [first_engine.csv](data/first_engine.csv) |
| Steady improvement over five generations? | generations, exploratory | **NOT SHOWN** | 0.497, 0.579, 0.660, then 0.616; one seed | [five_generation_pilot.csv](data/five_generation_pilot.csv) |
| Does a search that changes its inventing find more? | second order, exploratory | **INVALID** | both kinds of task were unsuitable | [five_seed_comparison.csv](data/five_seed_comparison.csv) |
| Does the rule keep the champion when the gain is unclear? | governance | **SUPPORTED** | its own tests pass | [test_champion_policy.py](adoption-rule/test_champion_policy.py) |
| Governed loop | closed loop | **DESCRIPTIVE** | QUALIFIED | [ATTESTATION_R1_GOVERNED_LOOP_PR11.txt](audit-scan-13/ATTESTATION_R1_GOVERNED_LOOP_PR11.txt) |
| Learned search and recursion | second order | **DESCRIPTIVE** | QUALIFIED; one result not confirmed | [ATTESTATION_R2_META_LEARNING_PR12.txt](audit-scan-13/ATTESTATION_R2_META_LEARNING_PR12.txt) |
| Public claims | audit | **DESCRIPTIVE** | QUALIFIED | [ATTESTATION_R5_PUBLIC_CLAIMS_AND_OVERALL_RSI.txt](audit-scan-13/ATTESTATION_R5_PUBLIC_CLAIMS_AND_OVERALL_RSI.txt) |
| Does an improver of the improver choose the better exam? | second order, exploratory | **NOT SHOWN** | 2 of 8 seeds against 0 of 8, p = 0.23, 3.9 times the operations | [L2_L3_RESULTS.json](rule-search-2026-12-18/L2_L3_RESULTS.json) |
| Is changing the rules better than tuning settings? | second order, exploratory | **NOT SHOWN** | 0.446 against 0.482 of held-out tasks | [B5_RESULTS.json](rule-search-2026-12-18/B5_RESULTS.json) |
| Does trying missing rules first find the removed rule? | second order, exploratory | **SUPPORTED** | 8 of 8 seeds; 0.571 against 0.429 for tuning | [B6_RESULTS.json](rule-search-2026-12-18/B6_RESULTS.json) |
| Is another pre-test better than the default? | second order, exploratory | **NOT SHOWN** | seven settings, none better, one dearer | [B7_RESULTS.json](rule-search-2026-12-18/B7_RESULTS.json) |

| Outcome | Experiments |
|---|---|
| CONTRADICTED | 29 |
| DESCRIPTIVE | 17 |
| INVALID | 2 |
| NOT SHOWN | 82 |
| SUPPORTED | 102 |

| Kind | Experiments |
|---|---|
| audit | 1 |
| benchmark | 14 |
| closed loop | 19 |
| evolution | 39 |
| first order | 58 |
| generations | 11 |
| governance | 3 |
| negative | 42 |
| second order | 16 |
| transfer | 10 |
| verification | 19 |

| Status | Packages |
|---|---|
| LOCALLY_TESTED | 3 |
| PARTIAL | 4 |
| REPRODUCIBLE | 45 |

| Kind | Packages |
|---|---|
| audit | 1 |
| benchmark | 4 |
| closed_loop | 3 |
| evolution | 4 |
| first_order | 9 |
| generations | 2 |
| governance | 2 |
| negative | 15 |
| second_order | 5 |
| verification | 7 |

Outside replications: **0**

**What a status needs:** LOCALLY TESTED: commands to repeat. REPRODUCIBLE: raw results and commands in the package. INDEPENDENTLY VERIFIED: a report by someone outside, on this package. EXTERNALLY REPLICATED: a repeat by someone outside. NOT ESTABLISHED and FAILED are results too.
