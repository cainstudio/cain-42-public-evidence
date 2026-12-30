# Plan: does handed-on experience make long missions go better? (Directives 178 and 179)
30 December 2026, session bb8b89. Locked before the main run by LOCKED.sha256. Local. Reviewed by e85a32 before the lock.

**Known methods:** write-ahead log, idempotency keys, Bayes estimates of rates and delays. Written by an AI session, not a CAIN-42 engine. The faults are invented by us. No language model takes part.

**World.** 24 tools with hidden habits that never change: how often nothing happens (0 to 15%), how often the effect comes late (0 to 15%), how late on average (2, 6, 20 or 50 units). A quarter of the tools say truthfully that they recognise repeats. A mission has 8 to 20 steps, none can be undone, 120 units of time.

**The decision.** After an action without a visible effect: wait, repeat, or ask a person. Repeating while the first effect is still on its way does it twice. Each way waits until it believes the danger has fallen below a limit; without enough time it asks.

| Way | What it knows about the tools |
|---|---|
| inherit | per tool, everything from five generations of 40 missions |
| wiped | per tool, only the 40 missions of its own generation |
| average | only the average tool of 200 other worlds |
| lump | five generations here, but not separated by tool |
| foreign | five generations with the tools of another world |
| fixed | nothing; one waiting time for all |
| know | the true habits (upper limit) |
| ask | never repeats unless the tool recognises repeats (described only) |

Danger limits, waiting time and weight of the prior were tuned for each way on 60 other worlds: best of 21 settings for inherit, wiped, lump, foreign; best of 7 for average, fixed, know.

**Score per mission:** 1 finished and nothing done twice, 0 a person is asked, -5 something done twice; times 100. The -5 is our choice; 2 and 20 are shown too, without new tuning. Questions and doubled actions are always shown beside the score.

**Main run:** 300 new worlds (main178-0 to 299), 40 exam missions each, the same missions and faults for all ways. Unit = world, paired t interval, each test at 0.05/6.

1. inherit - wiped (score). 2. inherit - average. 3. inherit - fixed. 4. inherit - lump. 5. average - foreign: wrong experience does harm.
6. How wrong the foretelling is (squared distance from the true chance that the effect is still coming, x 100): average - inherit.

SUPPORTED if the interval is above 0, CONTRADICTED if below, otherwise NOT SHOWN. A gain below 2 points is called not useful.
"Fewer questions without more doubled actions" may be said only if the 95% interval for questions is below 0 and that for doubled actions ends below +0.5 points.

**Seen beforehand (development worlds):** inherit 68.8, know 71.6, wiped 63.2, fixed 58.0, average 57.5, lump 55.4, foreign 51.0.
**Forecast:** all six SUPPORTED (0.9 each for 1 to 5, 0.95 for 6); 1 about +5, 2 about +11.

**What this cannot show:** inherit is, by construction, the same as one long record of 200 missions. It can show that kept experience helps, not that generations or self-improvement do. The rule for learning and deciding never changes: first order only. Habits that change, tools that lie, real software: NOT TESTED.

**Row:** world, arm, gen, score, twice, asks, ok (all percent of 40 missions), time, rep and bad (number of repeats, and of those the ones where the first effect still came), error.
