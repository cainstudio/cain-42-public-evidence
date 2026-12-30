# Plan: do five joined generations compound, or do they only search more?
Final when its hash stands in LOCKED.sha256. Attacked by two other sessions (253d32: plan; f370dc: gate, 33 attacks) before the lock; their points are worked in. Directives 157 to 162. Session e85a32, 30 December 2026.

**This is an instrument test first.** The tasks are made up, and in the main world big parts are built out of small parts. A system that stores parts CAN grow there; that was put in by construction. Learning such parts ("library learning") is a known method, not our invention. So growth by itself proves nothing about real tasks or about general intelligence. What the test can show is which of the five generations does the work, whether any of it remains at equal computing, and whether improving the improver adds anything.

**The one bottleneck (162 IV):** we know of no test in this project in which compounding could have been seen if it were there. Main engine: 0 of 396 lines improved five times, tie with controls that inherit nothing, without knowing whether the tasks had room. The benchmark of Directive 156 gave 0.000 for every comparison, 24 of 24 ties.

## The system
| | Does | Receives | Hands on |
|---|---|---|---|
| G1 | finds a program for input/output examples (two-sided search, 8 operations on 16-bit words) | library | solved programs |
| G2 | cuts recurring pieces out of solved programs | solved programs, settings | proposed library |
| G3 | proposes changed settings for G2; what is measured decides | settings | second proposal |
| G4 | gate: signed grant, origin of each entry, measures itself on 50 validation tasks, adopts only what solves more | two proposals | next generation, linked by hash |
| G5 | exam after everything is sealed | chains | scores, never back to a learner |
Cost: an entry of length m costs m operations each time. 20,000 operations per task for everyone.

## Arms (each world runs all of them on the same tasks)
| Arm | Library handed on | Settings handed on | Answers |
|---|---|---|---|
| frozen | no learning | | 162 condition A |
| wiped | no | no | condition B: rediscovery |
| fixed | yes | no | condition C: inheritance |
| full | yes | yes | condition D: all five generations |
| setonly | no | yes | fourth corner of the 2x2 |
| long | one round with all 300 training and 250 validation tasks | | same data and measurements, no generations |
| moresearch | none, but the whole learning budget of 'fixed' goes into the exam search | | "only more computing?" |
| keepall | yes, nothing forgotten | no | is forgetting useful? |
| placebo | random programs of the same lengths | no | is it the content? |
| nogate | yes, changed proposal taken unmeasured | yes | is the gate useful? |
| randset | yes | settings drawn at random | are settings important? |
| given | yes | settings a 'full' line ended with in a separate world | does a learned improver carry over? |
| tuned | yes | best of 36 random settings, found on other worlds (tune.py) | is there room for G3? |
Two kinds of worlds: shared (parts recur) and none (same lengths, nothing recurs: negative control).

## Exam
100 tasks per world, 20 of each of five depths. Tasks whose behaviour occurred in any training or validation task are replaced. The random stream is drawn after all chains are sealed. Score: share solved. **Unit: the world.** Pairs within a world.

## Read first: the controls. If one fails, the main results are not read.
C1 shared: fixed minus frozen at generation 5 is above +10 points (interval above 0).
C2 none: the 95% interval of fixed minus frozen lies between -2 and +2 points.
C3 shared: placebo minus frozen is not above +2 points.

## Questions
**Primary P1 (inheritance):** shared, generation 5, fixed minus wiped, above 0.
**P2 (more than search):** fixed minus moresearch. **P3 (more than data):** fixed minus long.
**P4 (G3):** full minus fixed. **P5 (improver carried over):** given minus fixed.
Five tests: paired t interval at 1 - 0.05/5 (Bonferroni). Smallest useful difference: 2 points. An interval inside -2 to +2 is called "no useful difference"; one that crosses 0 is "not shown".
P1 mixes inheritance with five times the learning data; only P3 has the same data. So "later steps are possible only because of earlier ones" needs P1, P2 and P3 together.

**Compounding has two meanings.** (a) Later steps build on earlier ones: P1 + P2 + P3. (b) The steps get LARGER: not testable here, verdict NOT RUN whatever the numbers look like. A second session (253d32) showed that even a perfect learner cannot get above 0 on that measure in this world, because the scale ends at 100. We withdrew it as a planned test for this reason, before the run.

**Described only, 95% intervals:** tuned, randset, nogate, keepall minus fixed; interaction full - fixed - setonly + wiped (the word synergy only if its interval is above 0); gain per step; lines with five gains in a row; tasks of depth 1 that a line can no longer solve (lost abilities); operations and processor time per arm. In the settings search (tune.txt) none of 36 random settings beat the default; 'tuned' is the best of them. If 'tuned' is not above 'fixed' either, P4 is reported as "no room found for G3 in these settings", not as "G3 cannot work".

## Rules
Worlds: 48 shared, 24 none, prefix 'main157', never used in a pilot, plus as many donor worlds for 'given'. 48 because the pilot (8 worlds) gave a spread of 3.2 points for P4: 2 points are then seen with more than 90% power at 0.01. For P5 (spread 11) only about 6 points can be seen. A world is taken only if an exam of new tasks can be built for it; this is checked before learning, in order of number. One run. No look before all chains are sealed. No world is left out; a crash is repaired and noted, the same grant cannot run a line twice. Forecast (e85a32, before the run): all three controls hold; P1 about +33, P2 about +45, P3 about +28; P4 not shown, near -1; P5 not above 0, maybe -5; every second line gains five times in a row; some depth-1 tasks are lost. These come from the pilot, so they are no blind forecast.
Authorization: Directive 157 section 16 allows local tests; the grant is signed with a throwaway TEST key of the project. No person approved single generations. One machine, one administrator.
Known limits of the gate: learner and gate run in one process, so a learner that wants to cheat could call the gate's functions, try validation tasks uncounted, or delete a line and run it again. The learner here is our own fixed code.
Not tested: third order, real tasks, other fields, language models, outside repetition.
