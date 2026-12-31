<!-- Written by status/build.py from the data files. Do not edit by hand. -->

# CAIN-42: where the research stands

**AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. LEVEL E: NOT ESTABLISHED. OUTSIDE REPRODUCTION: CLASS D ON RECORD (KSR-81R, an older engine; signed by Darla Brown; independence self-declared). CLASS E: OPEN.**
"Superorganism" is the name of a research goal. It is not a result. State: 2026-12-29.

| Question | Answer |
| --- | --- |
| Newest experiment | [Five generations of an improver that improves itself: pilot](improver-of-improvers-pilot-2026-12-31) |
| Its result | Knowledge of five generations beat that of the first by +0.0063 (+0.0042 to +0.0083), 10 of 10 lineages. A better improver after generation 1 is not shown: +0.0035 (-0.0020 to +0.0090), new kinds of problems -0.0002 (-0.0038 to +0.0033). Pilot, internal. |
| Do the programs get better? | **SUPPORTED** (477 of 3,024 scored generations; tasks made by us) |
| Does learning beat the original search? | **SUPPORTED** (+0.0186 [+0.0139, +0.0233]; exploratory; twice the compute does better) |
| Does it carry over to new kinds of task? | **SUPPORTED** (+0.0146 [+0.0104, +0.0187]; the new kinds were made by us) |
| Does stored knowledge help on unseen kinds? | **CONTRADICTED** (-0.0141 [-0.0257, -0.0025], first engine, 60 pairs) |
| Does the improver get better at improving? | **NOT SHOWN** (engine: +0.0018 [-0.0008, +0.0044], 16 lineages; separate open study: twelve lines, not shown either) |
| Does improvement compound? | **CONTRADICTED** (chance of a further improvement falls from 48% to 5%) |
| Is everything governed? | **NOT SHOWN** (the audit found ways around the check; one known way to adopt invented scores is open; the engine is private) |
| Has anyone outside repeated it? | **NOT DONE** (Class E open; Class D on record for KSR-81R, an older engine: rerun and signed by Darla Brown, independence self-declared) |

Every answer with its evidence: [claim registry](CLAIM_REGISTRY.md). All experiments: [registry](REGISTRY.md). All repositories: [map](FIRME_AI_REPOSITORY_MAP.md).

## Gates before we may speak of compounding intelligence

No gate can be passed by a document.

| Gate | State | Why |
| --- | --- | --- |
| A. The whole loop exists and can be tested | PARTIAL | every step from proposal to next generation ran; undoing an adoption is missing and the engine is private |
| B. The closed loop ran, checked and recorded | PARTIAL | C01, C03: on our own synthetic tasks, checked by us |
| C. The improver gets better at improving | NOT ESTABLISHED | C05, C14 |
| D. Gains compound over generations | NOT ESTABLISHED, evidence against | C04 |
| E. Someone outside repeats it | NOT DONE | C10 |
| Evidence cannot be changed unnoticed | PARTIAL | checksums and check programs are public; single ledger entries are not signed |
| Governance holds while the system changes | PARTIAL | C08 |

## Known audit findings

State according to our own records. Repaired means our own tests pass; nobody outside has tested the repairs again. Details that would help an attacker are left out.

| No. | Finding | State | What is known |
| --- | --- | --- | --- |
| F01 | Prompt firewall can be passed | OPEN | 68 cases in scan 12; library security NOT CERTIFIED |
| F02 | NaN and infinity accepted in budgets | OPEN | on 28 December tried again on eight libraries: Wallet Mandate and Policy Algebra still had it, although listed as repaired or safe. Fixed on a private branch, own tests pass, not released yet |
| F03 | Gate passed by case, path, spaces, sudo | OPEN | corrected on 28 December: a rule that blocks a command could still be passed in another way in Action Gate and CAIN Gate. Fixed on a private branch, own tests pass, not released yet. Block lists are never complete; use default deny |
| F04 | Keystone passed, bundles forged | PARTIAL | own tests pass; no proof against a coordinated return to an older copy |
| F05 | Cut-off history not noticed | PARTIAL | noticed when the last entry is kept elsewhere; otherwise a shortened history still looks whole. The same gap in Governed Memory: F12 |
| F06 | RSE-3, 64 rows differ | PARTIAL | 880 of 880 recorded results repeat at the published commit; the original difference is not explained |
| F07 | RSI-X policy history inconsistent | PARTIAL | generations G0 to G10 are bound together in the published copy; the old campaign was not run again |
| F08 | Superorganism checksums differ | OPEN | 65 files matched in version 7; scan 12 reports two bundles that failed |
| F09 | Engines withheld | DISCLOSED | three engines and 439 bundles are private; not tested by the auditor |
| F10 | RSI-X levels L1 to L6 not run | PARTIAL | one internal run on 29 December: two of five generations gained; L3 to L6 not shown; not yet seen by the auditor ([package](rsix-levels-2026-12-29)) |
| F11 | Quorum Audit: one person approving twice counted as two; NaN allowed | PARTIAL | fixed in our own tests, merged with [pull request 1](https://github.com/cainstudio/cain42-quorum-audit/pull/1); found by us; names are still believed as given |
| F12 | Governed Memory: removed, reordered or changed entries not noticed | PARTIAL | fixed in our own tests, merged with [pull request 1](https://github.com/cainstudio/cain42-governed-memory/pull/1); found by us; nothing is signed |
| F13 | PROOFLOOP: another command after the fix accepted as proof | PARTIAL | fixed in our own tests, merged with [pull request 1](https://github.com/cainstudio/cain42-proofloop/pull/1); found by us; bundles are not signed |
| F14 | FALSEWORK misses common fake tests | OPEN | missed 8 of 12 fake tests tried on 28 December; the README names them ([pull request 1](https://github.com/cainstudio/cain42-falsework/pull/1)) |

## Failed and negative results

- Carrying a solver over to an unlike problem mostly hurt. ([transfer-and-causes-2026-12-31](transfer-and-causes-2026-12-31))
- Trying each option briefly is nearly as good as knowing the best one. ([transfer-and-causes-2026-12-31](transfer-and-causes-2026-12-31))
- Most of the apparent room above a textbook learner came from our own coarse grid. ([transfer-and-causes-2026-12-31](transfer-and-causes-2026-12-31))
- The improver was not shown to get better at improving after generation 1. ([improver-of-improvers-pilot-2026-12-31](improver-of-improvers-pilot-2026-12-31))
- No gain on new kinds of problems was shown. ([improver-of-improvers-pilot-2026-12-31](improver-of-improvers-pilot-2026-12-31))
- Changes chosen from experience were not shown better than blind ones when each system used its own knowledge. ([improver-of-improvers-pilot-2026-12-31](improver-of-improvers-pilot-2026-12-31))
- Remembering failures brought nothing. ([improver-of-improvers-pilot-2026-12-31](improver-of-improvers-pilot-2026-12-31))
- 10 of 25 parts won no planned test. ([which-parts-earned-their-place-2026-12-30](which-parts-earned-their-place-2026-12-30))
- An improver that improves itself: 2 planned tests won, 12 not won. ([which-parts-earned-their-place-2026-12-30](which-parts-earned-their-place-2026-12-30))
- Counting common errors found a right minority less often than the best usual method, by 7.7 and 2.0 points. ([when-agreement-misleads-2026-12-30](when-agreement-misleads-2026-12-30))
- No way of deciding found the right answer in much more than half of the cases when the largest group was wrong. ([when-agreement-misleads-2026-12-30](when-agreement-misleads-2026-12-30))
- Our existing tests missed about a third of the planted errors. ([what-our-tests-notice-2026-12-30](what-our-tests-notice-2026-12-30))
- The public evidence checker accepted malformed packages and could be stopped by them. ([what-our-tests-notice-2026-12-30](what-our-tests-notice-2026-12-30))
- A text in a package could forge an extra row in the registry; no published package had done this. ([what-our-tests-notice-2026-12-30](what-our-tests-notice-2026-12-30))
- Learning alone did harm in the harder kind. ([two-parts-together-2026-12-30](two-parts-together-2026-12-30))
- For goals reached, more than the sum was not shown in the harder kind. ([two-parts-together-2026-12-30](two-parts-together-2026-12-30))
- Five generations were slightly worse than one long run with the same search, proofs and learning. ([tests-or-proof-as-gate-2026-12-30](tests-or-proof-as-gate-2026-12-30))
- Corner values and kept counterexamples replace each other: together 12.7 points less than the sum. ([tests-or-proof-as-gate-2026-12-30](tests-or-proof-as-gate-2026-12-30))
- Counterexamples of other tasks were no better than textbook corner values. ([tests-or-proof-as-gate-2026-12-30](tests-or-proof-as-gate-2026-12-30))
- A million more random inputs still let 12 of 240 wrong programs through. ([tests-or-proof-as-gate-2026-12-30](tests-or-proof-as-gate-2026-12-30))
- A first run was withdrawn after a mistake of its author; its rows were not used. ([tests-or-proof-as-gate-2026-12-30](tests-or-proof-as-gate-2026-12-30))
- On known kinds no difference was shown; on one unseen kind both were exactly equal. ([short-rule-on-unseen-kinds-2026-12-30](short-rule-on-unseen-kinds-2026-12-30))
- The rule is worse than the usual one on 902 of 4,851 other ranges of sizes. ([short-rule-on-unseen-kinds-2026-12-30](short-rule-on-unseen-kinds-2026-12-30))
- No room for a method of our own. ([rule-through-translations-2026-12-30](rule-through-translations-2026-12-30))
- The fingerprint calls a rule changed when it only uses other words, and notices nothing if the faulty translator makes it. ([rule-through-translations-2026-12-30](rule-through-translations-2026-12-30))
- Our first version overstated what the fingerprint sees and listed two protections that could not raise an alarm. ([rule-through-translations-2026-12-30](rule-through-translations-2026-12-30))
- None of 280 fixed schedules was shown better than always using the newest library. ([room-for-choosing-per-task-2026-12-30](room-for-choosing-per-task-2026-12-30))
- No comparison in this look showed a gain. ([right-method-per-kind-2026-12-30](right-method-per-kind-2026-12-30))
- Our first version called one row shown because it treated the choice as given; that was wrong. ([right-method-per-kind-2026-12-30](right-method-per-kind-2026-12-30))
- Neither way of correcting confidence helped in really new conditions. ([refusing-in-new-conditions-2026-12-30](refusing-in-new-conditions-2026-12-30))
- The suspected cause was wrong. ([refusing-in-new-conditions-2026-12-30](refusing-in-new-conditions-2026-12-30))
- Passing 40 of 40 examples let 586 wrong programs through. ([passed-tests-not-proof-2026-12-30](passed-tests-not-proof-2026-12-30))
- With one liar, a team that believes all did worse than three rovers alone in the known kind of world. ([one-liar-in-a-team-2026-12-30](one-liar-in-a-team-2026-12-30))
- In the harder kind checking was not shown to help against the liar. ([one-liar-in-a-team-2026-12-30](one-liar-in-a-team-2026-12-30))
- Warnings chosen by chances were not shown cheaper than simple habits; the lead of the first look did not come back. ([new-real-records-2026-12-30](new-real-records-2026-12-30))
- A learned mixture was not shown better than a simple equal mixture. ([new-real-records-2026-12-30](new-real-records-2026-12-30))
- Ranges meant to hold 80% held 58 to 92%. ([new-real-records-2026-12-30](new-real-records-2026-12-30))
- Longer missions finished less often without a person, by 14.5 points (check first, with key) and 12.6 (repeat only if safe). ([longer-missions-2026-12-30](longer-missions-2026-12-30))
- The ways that check or ask stop with a question at every uncheckable step, though in 77.5% of these missions nothing had gone wrong there. ([longer-missions-2026-12-30](longer-missions-2026-12-30))
- From 1 to 3 planned faults cost 4.5 points (check first, with key), 16.8 (repeat only if safe) and 24.6 (always ask). ([longer-missions-2026-12-30](longer-missions-2026-12-30))
- 23 of 76 good forecasts came from equations that were not the true ones. ([law-or-good-fit-2026-12-30](law-or-good-fit-2026-12-30))
- 17 of 60 systems whose law is out of reach were still foretold well at usual starts. ([law-or-good-fit-2026-12-30](law-or-good-fit-2026-12-30))
- With the true reason missing, averaging was much worse than the simplest model. ([keep-several-models-2026-12-30](keep-several-models-2026-12-30))
- Over all systems the plain average was not shown better than the simplest model. ([keep-several-models-2026-12-30](keep-several-models-2026-12-30))
- Only 111 of 288 real values lay between the lowest and the highest forecast. ([keep-several-models-2026-12-30](keep-several-models-2026-12-30))
- Settings found by the program's own search were not usefully better than random search. ([joining-sources-made-up-scenes-2026-12-30](joining-sources-made-up-scenes-2026-12-30))
- Correcting the clock and naming contradictions made the answers slightly worse in scenes without a planted contradiction. ([joining-sources-made-up-scenes-2026-12-30](joining-sources-made-up-scenes-2026-12-30))
- In scenes that break the format the gain of stage 3 is not shown. ([joining-sources-made-up-scenes-2026-12-30](joining-sources-made-up-scenes-2026-12-30))
- Inheriting rule and step size ended worse than inheriting nothing. ([inherited-step-size-2026-12-30](inherited-step-size-2026-12-30))
- No gain was shown after the first generation. ([inherited-step-size-2026-12-30](inherited-step-size-2026-12-30))
- In a new world, starting with both inherited things was worse than starting from the textbook rule. ([inherited-step-size-2026-12-30](inherited-step-size-2026-12-30))
- Inheriting the improver's own settings was not shown to help. ([inherited-improver-settings-2026-12-30](inherited-improver-settings-2026-12-30))
- Five generations were not shown better than one long search. ([inherited-improver-settings-2026-12-30](inherited-improver-settings-2026-12-30))
- An agent built by hand was as good before tuning as five generations at the end. ([inherited-improver-settings-2026-12-30](inherited-improver-settings-2026-12-30))
- No line improved five times in a row, and none more than three times in all. ([improvements-per-line-2026-12-30](improvements-per-line-2026-12-30))
- 29 adopted steps were worse than their parent on held-out tasks. ([improvements-per-line-2026-12-30](improvements-per-line-2026-12-30))
- Far ahead no lead over "same as last season" was shown; for weekly electricity use the average was 41% worse. ([how-far-ahead-forecasting-pays-2026-12-30](how-far-ahead-forecasting-pays-2026-12-30))
- Ranges meant to hold 80% held only 63 to 71% for electricity. ([how-far-ahead-forecasting-pays-2026-12-30](how-far-ahead-forecasting-pays-2026-12-30))
- The gain of about 4% disappeared against simple mixtures; our first rivals were too weak. ([forecast-mixtures-2026-12-30](forecast-mixtures-2026-12-30))
- With a single teaching data set, one data set became 11.4% worse. ([forecast-mixtures-2026-12-30](forecast-mixtures-2026-12-30))
- Ranges meant to hold 80% of the outcomes held 67 to 89%. ([forecast-mixtures-2026-12-30](forecast-mixtures-2026-12-30))
- Replacing the top level by its own product made the final improvers worse. ([fixed-or-replaced-improver-2026-12-30](fixed-or-replaced-improver-2026-12-30))
- The better improvers of the fixed line brought no better solver in the last generation. ([fixed-or-replaced-improver-2026-12-30](fixed-or-replaced-improver-2026-12-30))
- The replaced line almost stopped finding improvers after generation 3. ([fixed-or-replaced-improver-2026-12-30](fixed-or-replaced-improver-2026-12-30))
- Improving the improver's settings added nothing. ([five-generations-2026-12-30](five-generations-2026-12-30))
- Improver settings learned in another world were not shown to help. ([five-generations-2026-12-30](five-generations-2026-12-30))
- The repair for easy tasks made the whole result worse. ([five-generations-2026-12-30](five-generations-2026-12-30))
- Five gains in a row in only 16 of 48 worlds. ([five-generations-2026-12-30](five-generations-2026-12-30))
- With a quarter of the operations growth nearly stops after generation 3. ([five-generations-2026-12-30](five-generations-2026-12-30))
- With a quarter of the operations easy tasks were forgotten: -7.4 (about -12.5 to -2.2), counted afterwards. ([five-generations-2026-12-30](five-generations-2026-12-30))
- Both gains picked as the best of 18 were gone in the exam. ([first-looks-against-exams-2026-12-30](first-looks-against-exams-2026-12-30))
- Two other first looks shrank to 0.18 and 0.28 of their size. ([first-looks-against-exams-2026-12-30](first-looks-against-exams-2026-12-30))
- Experience from the most similar data set, by our measure, did worst in the table: up to 19.2% more error. ([experience-on-real-series-2026-12-30](experience-on-real-series-2026-12-30))
- A group of seven methods was not shown to beat one plain method; our first report of a gain had used a poor rival. ([experience-on-real-series-2026-12-30](experience-on-real-series-2026-12-30))
- Repairing bad values made forecasts worse on clean data and after a true lasting shift. ([experience-on-real-series-2026-12-30](experience-on-real-series-2026-12-30))
- Practising the weakest skill first cost up to 5.6 points; no rule beat equal shares beyond doubt. ([experience-on-real-series-2026-12-30](experience-on-real-series-2026-12-30))
- A record from another world did harm, and more of it did more harm. ([experience-on-long-missions-2026-12-30](experience-on-long-missions-2026-12-30))
- Most of the gain came in the second generation; after five about one point was left to the upper limit. ([experience-on-long-missions-2026-12-30](experience-on-long-missions-2026-12-30))
- With little or foreign experience the agent was too sure of itself: repeats were dangerous 4.5% and 7.1% of the time, against limits of 1% and 0.6%. ([experience-on-long-missions-2026-12-30](experience-on-long-missions-2026-12-30))
- None of the three ways was significantly better than the start. ([evolved-search-programs-2026-12-30](evolved-search-programs-2026-12-30))
- No accepted step was built on another accepted step. ([evolved-search-programs-2026-12-30](evolved-search-programs-2026-12-30))
- The improver was changed 32 times at random, without a comparison. ([evolved-search-programs-2026-12-30](evolved-search-programs-2026-12-30))
- The acceptance check would miss a real gain of 0.015 about 4 times in 5. ([evolved-search-programs-2026-12-30](evolved-search-programs-2026-12-30))
- Three accepted programs gained nothing when scored elsewhere. ([evolved-search-programs-2026-12-30](evolved-search-programs-2026-12-30))
- Letting the twin choose a structure was not shown to help over all systems. ([digital-twin-real-job-queues-2026-12-30](digital-twin-real-job-queues-2026-12-30))
- With a part it does not know, the choosing twin forecasts worse than assuming that nothing changes. ([digital-twin-real-job-queues-2026-12-30](digital-twin-real-job-queues-2026-12-30))
- The alarm says nothing about the size of errors among the known kinds; the 95% range of the choosing twin holds in 64%. ([digital-twin-real-job-queues-2026-12-30](digital-twin-real-job-queues-2026-12-30))
- In really new conditions the agent was not shown to beat refusing every question, and it is clearly worse than refusing if a wrong answer costs 3. ([changing-conditions-digits-2026-12-30](changing-conditions-digits-2026-12-30))
- At recognising a returning condition it was not shown to beat a simple known rule. ([changing-conditions-digits-2026-12-30](changing-conditions-digits-2026-12-30))
- Before the repair our own check programs missed more than half of the changed numbers. ([changed-numbers-do-our-checks-notice-2026-12-30](changed-numbers-do-our-checks-notice-2026-12-30))
- 72 of 192 changes still show nothing after the repair. ([changed-numbers-do-our-checks-notice-2026-12-30](changed-numbers-do-our-checks-notice-2026-12-30))
- The first version of the measuring program counted a time-out as an alarm; corrected before publication. ([changed-numbers-do-our-checks-notice-2026-12-30](changed-numbers-do-our-checks-notice-2026-12-30))
- In unrelated worlds the stored library solved 1.3 of 100 tasks, learning anew 31.4. ([carried-library-2026-12-30](carried-library-2026-12-30))
- In unrelated worlds learning longer beat trying both starts, with fewer operations. ([carried-library-2026-12-30](carried-library-2026-12-30))
- None of the three claims holds in both worlds. ([which-answers-to-check-2026-12-29](which-answers-to-check-2026-12-29))
- The rule for choosing was no better than checking what is most disputed. ([which-answers-to-check-2026-12-29](which-answers-to-check-2026-12-29))
- The forecasts were too confident. ([which-answers-to-check-2026-12-29](which-answers-to-check-2026-12-29))
- Stopping by the value of information was no better than two simple tuned limits, and worse when the noise doubled. ([when-to-stop-an-exam-2026-12-29](when-to-stop-an-exam-2026-12-29))
- The learning rule lost to never changing anything in three of six situations. ([when-to-stop-an-exam-2026-12-29](when-to-stop-an-exam-2026-12-29))
- With 86% good candidates, accepting everything without an exam was better; that rival was missing in the plan. ([when-to-stop-an-exam-2026-12-29](when-to-stop-an-exam-2026-12-29))
- The forecast that fast learning is worse than slow learning was wrong. ([when-to-stop-an-exam-2026-12-29](when-to-stop-an-exam-2026-12-29))
- Building on knowledge without choosing it brought nothing: -0.3 points [-2.6, +1.9]. ([two-abilities-2026-12-29](two-abilities-2026-12-29))
- Our own earlier method was worse than a strong usual method. ([textbook-is-enough-2026-12-29](textbook-is-enough-2026-12-29))
- An earlier look had overstated the room, because its rivals were too weak. ([textbook-is-enough-2026-12-29](textbook-is-enough-2026-12-29))
- A decision diagram solves more of our circuit problems than our best method in 90 of 90 worlds. ([strong-rivals-2026-12-29](strong-rivals-2026-12-29))
- Five generations are not shown to beat one run with the same work. ([strong-rivals-2026-12-29](strong-rivals-2026-12-29))
- With known chances a textbook look-ahead leaves almost no room for better planning. ([strong-rivals-2026-12-29](strong-rivals-2026-12-29))
- Our planner that notices change is not better than tuned textbook methods, and clearly worse when the world changes twice. ([strong-rivals-2026-12-29](strong-rivals-2026-12-29))
- The rule is worse than best fit on 902 of 4,851 uniform ranges of sizes, by up to 2.3 points. ([small-switch-and-learning-2026-12-29](small-switch-and-learning-2026-12-29))
- That it loses nothing against a memory of all training streams was not shown. ([small-switch-and-learning-2026-12-29](small-switch-and-learning-2026-12-29))
- A mix of simple forecasts was not shown better than the last value one hour ahead on real server records; none of three planned tests was won. ([small-switch-and-learning-2026-12-29](small-switch-and-learning-2026-12-29))
- Our simple hyperdimensional memory always chose best fit and was 0.909 points worse than an ordinary regression. ([small-switch-and-learning-2026-12-29](small-switch-and-learning-2026-12-29))
- The same regression also beat the learner that keeps ten examples (0.112 against 0.251, described comparison). ([small-switch-and-learning-2026-12-29](small-switch-and-learning-2026-12-29))
- The AI critic did not beat a fixed program; no study separated them. ([self-critic-test-2026-12-29](self-critic-test-2026-12-29))
- E172: on a wording the search never saw, the better process brought exactly nothing. ([second-order-audit-2026-12-29](second-order-audit-2026-12-29))
- E179: three generations were required, two were reached; compounding not established. ([second-order-audit-2026-12-29](second-order-audit-2026-12-29))
- E170: from a stronger start no better process was found. ([second-order-audit-2026-12-29](second-order-audit-2026-12-29))
- Choosing by score did worse than accepting every random change. ([search-policy-studies-2026-12-29](search-policy-studies-2026-12-29))
- Random settings without any search did better than the evolved policies. ([search-policy-studies-2026-12-29](search-policy-studies-2026-12-29))
- The archive with credit had no useful effect. ([search-policy-studies-2026-12-29](search-policy-studies-2026-12-29))
- Four generations were not better than one long run. ([search-policy-studies-2026-12-29](search-policy-studies-2026-12-29))
- The gain of the published cycle 1 is smaller than that of 88% of random settings. ([search-policy-studies-2026-12-29](search-policy-studies-2026-12-29))
- The packing formulas lose to sum of squares and SS' on streams of 5,000 items. ([search-policy-studies-2026-12-29](search-policy-studies-2026-12-29))
- G3, G4 and G5 added nothing. ([rsix-levels-2026-12-29](rsix-levels-2026-12-29))
- The changed search policy was not better. ([rsix-levels-2026-12-29](rsix-levels-2026-12-29))
- G4 without inheritance scored as high as the full loop. ([rsix-levels-2026-12-29](rsix-levels-2026-12-29))
- One repair in five passed all tests and was wrong. ([repair-questions-and-real-forecasts-2026-12-29](repair-questions-and-real-forecasts-2026-12-29))
- A vote among the passing edits was not shown to help: +2.2 points, -1.0 to +6.1. ([repair-questions-and-real-forecasts-2026-12-29](repair-questions-and-real-forecasts-2026-12-29))
- Wrong answers to the question spoiled a correct repair in 11 of 312 cases. ([repair-questions-and-real-forecasts-2026-12-29](repair-questions-and-real-forecasts-2026-12-29))
- On real El Nino records none of three planned tests was won; at 9 months the found equations were worse than simple rules on average. ([repair-questions-and-real-forecasts-2026-12-29](repair-questions-and-real-forecasts-2026-12-29))
- A limit on clock time made one correct repair look wrong on a busy server; found by our own repeat. ([repair-questions-and-real-forecasts-2026-12-29](repair-questions-and-real-forecasts-2026-12-29))
- 50 of 60 earlier formulas have a proven endless loss on some stream. ([packing-proofs-lean-2026-12-29](packing-proofs-lean-2026-12-29))
- For 10 formulas no such stream was found, which proves nothing. ([packing-proofs-lean-2026-12-29](packing-proofs-lean-2026-12-29))
- The safe way finishes fewer missions by itself than checking first with a key (56.1% against 70.3%). ([missions-that-survive-crashes-2026-12-29](missions-that-survive-crashes-2026-12-29))
- A late effect is still done twice by both ways that only check first. ([missions-that-survive-crashes-2026-12-29](missions-that-survive-crashes-2026-12-29))
- A fault with nested arguments was found after the exam; the exam could not show it. ([missions-that-survive-crashes-2026-12-29](missions-that-survive-crashes-2026-12-29))
- The advantage of the record was not shown to grow over the rounds. ([memory-of-sources-2026-12-29](memory-of-sources-2026-12-29))
- Looking at all raw statements again did better than the record. ([memory-of-sources-2026-12-29](memory-of-sources-2026-12-29))
- More right best guesses, seen in the first run, were not confirmed. ([memory-of-sources-2026-12-29](memory-of-sources-2026-12-29))
- A record with mixed-up names, believed blindly, did great harm. ([memory-of-sources-2026-12-29](memory-of-sources-2026-12-29))
- The cheap version is not shown better than best fit, twice. ([look-ahead-packing-2026-12-29](look-ahead-packing-2026-12-29))
- That choosing again beats choosing once was shown on the first set and not on the second. ([look-ahead-packing-2026-12-29](look-ahead-packing-2026-12-29))
- Random mixing of two rules is not shown better than best fit. ([look-ahead-packing-2026-12-29](look-ahead-packing-2026-12-29))
- Our elaborate rule was slightly worse than the textbook rule with swaps in the known kind and not better in the other. ([job-queue-unknown-times-2026-12-29](job-queue-unknown-times-2026-12-29))
- Learning the running times or the speed of the machines did not deliver more value. ([job-queue-unknown-times-2026-12-29](job-queue-unknown-times-2026-12-29))
- Swapping running jobs wastes more machine time. ([job-queue-unknown-times-2026-12-29](job-queue-unknown-times-2026-12-29))
- Trying to refute on new data gave 0.98 fewer true findings per investigation than one strict search, and a larger share of false ones. ([hypotheses-proofs-tracing-2026-12-29](hypotheses-proofs-tracing-2026-12-29))
- 98 of its 134 false findings came from a flaw of our design: the general rule was not tested again. ([hypotheses-proofs-tracing-2026-12-29](hypotheses-proofs-tracing-2026-12-29))
- None of the 527 number patterns was false, so the search for counterexamples had nothing to do; the forecast was wrong. ([hypotheses-proofs-tracing-2026-12-29](hypotheses-proofs-tracing-2026-12-29))
- 35 numbers on two of our own pages had no saved report in their folder. ([hypotheses-proofs-tracing-2026-12-29](hypotheses-proofs-tracing-2026-12-29))
- No advantage of several generations over one long run was shown for this search. ([governed-loop-trials-2026-12-29](governed-loop-trials-2026-12-29))
- No RSI-X line improved five times in a row. ([foundation-audit-2026-12-29](foundation-audit-2026-12-29))
- No person approved a generation in the lines that have a record. ([foundation-audit-2026-12-29](foundation-audit-2026-12-29))
- The rows of steps 4 and 5 of the governed run are missing. ([foundation-audit-2026-12-29](foundation-audit-2026-12-29))
- Six of 23 public claims have no check program. ([foundation-audit-2026-12-29](foundation-audit-2026-12-29))
- None of nine planned tests on real records was won, at an average forecast of 51%. ([forecasts-against-outcomes-2026-12-29](forecasts-against-outcomes-2026-12-29))
- The good average over all tests hides this. ([forecasts-against-outcomes-2026-12-29](forecasts-against-outcomes-2026-12-29))
- G2 lost to its predecessor G1 on 560 new tasks. ([five-tests-no-compounding-2026-12-29](five-tests-no-compounding-2026-12-29))
- The known rule sum of squares beat G2 in 554 of 560 tasks. ([five-tests-no-compounding-2026-12-29](five-tests-no-compounding-2026-12-29))
- All four gates of the compounding study failed. ([five-tests-no-compounding-2026-12-29](five-tests-no-compounding-2026-12-29))
- Evolving the improver used 35% of the compute and did not help. ([five-tests-no-compounding-2026-12-29](five-tests-no-compounding-2026-12-29))
- Four generations were not better than one long run. ([five-tests-no-compounding-2026-12-29](five-tests-no-compounding-2026-12-29))
- CAIN's search for its settings lost to racing and to random search. ([five-tests-no-compounding-2026-12-29](five-tests-no-compounding-2026-12-29))
- From a good start evolution was not shown better than keeping the start. ([five-tests-no-compounding-2026-12-29](five-tests-no-compounding-2026-12-29))
- No chain had five steps up in a row. ([five-generation-trials-2026-12-29](five-generation-trials-2026-12-29))
- The solver did not beat a textbook method or one plain search. ([five-generation-trials-2026-12-29](five-generation-trials-2026-12-29))
- No sign that replacing the top level by its own product helps. ([five-generation-trials-2026-12-29](five-generation-trials-2026-12-29))
- C3: a learned rule for choosing experiments is not shown to beat the textbook rule. ([finding-causes-exam-2026-12-29](finding-causes-exam-2026-12-29))
- C6: when one other mechanism changes, correlations predict better than causes; also when nothing or the target changes. ([finding-causes-exam-2026-12-29](finding-causes-exam-2026-12-29))
- Requiring direct confirmation lowers the true causes found from 45% to 16%. ([finding-causes-exam-2026-12-29](finding-causes-exam-2026-12-29))
- The protection plan was not shown to be better than a simple plan. ([failure-cascades-2026-12-29](failure-cascades-2026-12-29))
- In threshold networks a simple curve of damage by size predicted damage better than the software. ([failure-cascades-2026-12-29](failure-cascades-2026-12-29))
- In contagion networks adding up single parts predicted damage better than the software. ([failure-cascades-2026-12-29](failure-cascades-2026-12-29))
- It misses the point of collapse by about three failed parts. ([failure-cascades-2026-12-29](failure-cascades-2026-12-29))
- 19 of 80 contagion networks were taken for threshold networks. ([failure-cascades-2026-12-29](failure-cascades-2026-12-29))
- The learned chooser was not better than a simple fixed rule. ([designed-schedules-2026-12-29](designed-schedules-2026-12-29))
- Its confidence was 15 points too high on new kinds of problems. ([designed-schedules-2026-12-29](designed-schedules-2026-12-29))
- More varied experience was not shown to help. ([designed-schedules-2026-12-29](designed-schedules-2026-12-29))
- Inputs that look important were not shown to be the ones that matter. ([designed-schedules-2026-12-29](designed-schedules-2026-12-29))
- On two of eight kinds the fixed rule was slightly better than the designed schedules. ([designed-schedules-2026-12-29](designed-schedules-2026-12-29))
- The coordinator is not shown to beat tabu search alone or a learned fixed plan. ([coordination-and-memory-2026-12-29](coordination-and-memory-2026-12-29))
- The memory is not shown to help; a mixed-up memory did as well. ([coordination-and-memory-2026-12-29](coordination-and-memory-2026-12-29))
- Four generations did not beat one long run with the same tasks. ([coordination-and-memory-2026-12-29](coordination-and-memory-2026-12-29))
- The training score exaggerates the real gain about eight times. ([coordination-and-memory-2026-12-29](coordination-and-memory-2026-12-29))
- A rival with 35% more computing did as well on new problems: 0.0 points [-2.5, +2.6]. ([compounding-45-worlds-2026-12-29](compounding-45-worlds-2026-12-29))
- The planned tests mixed knowledge with the schedule of attempts; a control had to be added after the result. ([compounding-45-worlds-2026-12-29](compounding-45-worlds-2026-12-29))
- New solutions per round shrink after the second round: growth does not speed up. ([compounding-45-worlds-2026-12-29](compounding-45-worlds-2026-12-29))
- In worlds with two 4-bit numbers growing knowledge was not ahead of the half-time hand-over on the exam (-0.2 points). ([compounding-45-worlds-2026-12-29](compounding-45-worlds-2026-12-29))
- Earlier versions of the experiment did not compound. ([compounding-45-worlds-2026-12-29](compounding-45-worlds-2026-12-29))
- All three methods that only watch make many false causal claims. ([causal-methods-known-truth-2026-12-29](causal-methods-known-truth-2026-12-29))
- The coin still missed about one true pair in ten. ([causal-methods-known-truth-2026-12-29](causal-methods-known-truth-2026-12-29))
- Better forecasts without planning again brought nothing, and cost points in the harder kind. ([agent-in-a-grid-world-2026-12-29](agent-in-a-grid-world-2026-12-29))
- Three rovers that share were not shown to beat one rover with all missions in the known kind of world, and did so barely in the harder kind. ([agent-in-a-grid-world-2026-12-29](agent-in-a-grid-world-2026-12-29))
- Checking a lying member was not shown to help in the harder kind of world. ([agent-in-a-grid-world-2026-12-29](agent-in-a-grid-world-2026-12-29))
- In the harder kind of world the agent enters a forbidden cell in 30% of the missions. ([agent-in-a-grid-world-2026-12-29](agent-in-a-grid-world-2026-12-29))
- Also using how sure the advisers say they are was worse than leaving it out. ([advisers-with-common-errors-2026-12-29](advisers-with-common-errors-2026-12-29))
- The lead over the best usual method is small. ([advisers-with-common-errors-2026-12-29](advisers-with-common-errors-2026-12-29))
- The best programs were worse than best fit in the foreign worlds, on all 60 tasks on average. ([scaling-study-2026-12-28](scaling-study-2026-12-28))
- 25 of 120 winners collapsed in at least one foreign world, even with the most compute. ([scaling-study-2026-12-28](scaling-study-2026-12-28))
- Eight separate searches were worse than one long search. ([scaling-study-2026-12-28](scaling-study-2026-12-28))
- A longer exam with fewer candidates was worse. ([scaling-study-2026-12-28](scaling-study-2026-12-28))
- Simple greedy search did as well as CAIN's rule. ([parent-rule-recheck-2026-12-28](parent-rule-recheck-2026-12-28))
- CAIN was not shown better than fresh random formulas. ([parent-rule-recheck-2026-12-28](parent-rule-recheck-2026-12-28))
- Two of 14 repeated searches, both with OpenEvolve's database, did not come out the same. ([parent-rule-recheck-2026-12-28](parent-rule-recheck-2026-12-28))
- The pilot's hidden instances share random numbers with the training instances of three tasks; without them the four differences stay. ([parent-rule-recheck-2026-12-28](parent-rule-recheck-2026-12-28))
- The improved improver was not shown to be better than the first one, nor than one changed at random. ([improver-lines-2026-12-28](improver-lines-2026-12-28))
- No continued improvement over generations was shown. ([improver-lines-2026-12-28](improver-lines-2026-12-28))
- Seven of twelve lines adopted no change at all. ([improver-lines-2026-12-28](improver-lines-2026-12-28))
- Doubling the compute beat the improved improvers clearly. ([improver-lines-2026-12-28](improver-lines-2026-12-28))
- The improvements do not compound: after the first one, the chance of another falls from 48% to 5% per generation. ([generation-history-2026-12-28](generation-history-2026-12-28))
- Inherited knowledge brought no measurable advantage in Stage 13. ([generation-history-2026-12-28](generation-history-2026-12-28))
- 29 adopted programs were not better on held-out tasks. ([generation-history-2026-12-28](generation-history-2026-12-28))
- G13 and G14 of the main line were worse than their parents. ([generation-history-2026-12-28](generation-history-2026-12-28))
- 96 generations left only a fingerprint. ([generation-history-2026-12-28](generation-history-2026-12-28))
- Learning which kinds of change work did not help. ([feedback-study-2026-12-28](feedback-study-2026-12-28))
- The advantage was largest in cycle 5 and smaller afterwards. ([feedback-study-2026-12-28](feedback-study-2026-12-28))
- In one of the two foreign worlds the memory brought no clear gain. ([feedback-study-2026-12-28](feedback-study-2026-12-28))
- One long search with the same total compute did at least as well (looked at afterwards, other tasks). ([feedback-study-2026-12-28](feedback-study-2026-12-28))
- The archive did not beat greedy search on the main task. ([archive-study-2026-12-28](archive-study-2026-12-28))
- Randomly changed settings did as well as the improved ones. ([archive-study-2026-12-28](archive-study-2026-12-28))
- Two of three improver generations were rejected. ([archive-study-2026-12-28](archive-study-2026-12-28))
- The second world failed after correction. ([archive-study-2026-12-28](archive-study-2026-12-28))
- No growth over generations was shown. ([offline-experiments-2026-12-27](offline-experiments-2026-12-27))
- A crossover with only legal programs was worse. ([offline-experiments-2026-12-27](offline-experiments-2026-12-27))
- Two compared operators turned out to be the same one. ([offline-experiments-2026-12-27](offline-experiments-2026-12-27))
- 0 of 80 choice tasks leave room for improvement. ([offline-experiments-2026-12-27](offline-experiments-2026-12-27))
- No honest team beat a single searcher. ([offline-experiments-2026-12-27](offline-experiments-2026-12-27))
- Recursion was not better than a fixed improver. ([learned-search-and-recursion](data))
- Twice the compute helps more than learning. ([learned-search-and-recursion](data))
- Worse on an unseen kind of task. ([learned-search-and-recursion](data))
- The comparison of four searches could not answer its question. ([learned-search-and-recursion](data))
- More real gains stay undecided. ([adoption-rule-v3](adoption-rule))
- Four ways around the approval check worked. ([audit-scan-13](audit-scan-13))
- Recursive against random was not confirmed. ([audit-scan-13](audit-scan-13))
- B7: no setting of the pre-test beat the default. ([rule-search-2026-12-18](rule-search-2026-12-18))
- B5 solved fewer tasks than plain tuning of settings. ([rule-search-2026-12-18](rule-search-2026-12-18))
- L3: 2 of 8 against 0 of 8 could be luck, with 3.9 times the operations. ([rule-search-2026-12-18](rule-search-2026-12-18))
- The self-improving version did not beat the human design. ([human-design-beaten-2026-12-11](human-design-beaten-2026-12-11))
- The human design stopped early because its list of candidates has a fixed length. ([human-design-beaten-2026-12-11](human-design-beaten-2026-12-11))
