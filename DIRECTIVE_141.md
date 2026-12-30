# Directive 141: foreseeing change, answered from the evidence so far
Report of 30 December 2026. It puts finished tests beside the questions of the directive and adds one small new look at public rows. Written by one AI session of this project. "Planned" means the plan was locked before the test; "first look" means exploratory. I grouped the tests after seeing their results.

**A system that foresees change, plans for several futures and gets better at foreseeing over generations is not shown, and no gate is complete.** The parts tested are separate small programs with known methods, never joined into one system.

**What the tests say together: our forecasts did well in simulations and won no planned test on real records, and neither did our warnings. Noticing one unknown part worked in a first look. Being sure at the right moments often failed on real or unfamiliar cases.**

## 1. Forecasting
| Test | Against | Result | |
|---|---|---|---|
| [Equations found for unfamiliar simulated systems](repair-questions-and-real-forecasts-2026-12-29/dynamics/RESULT.md) | the most similar past | error -0.202 (-0.341 to -0.023); unusual start -0.675 (-1.239 to -0.152) | planned, supported |
| [The same program on real El Nino records](repair-questions-and-real-forecasts-2026-12-29/elnino/RESULT.md), 6 months ahead | a very simple rule | -0.003 degrees (-0.161 to +0.144) | planned, **not shown** |
| [Load of a real server](small-switch-and-learning-2026-12-29/forecasts/RESULT.md), 1 hour ahead | "same as now" | +0.020 (-0.067 to +0.105), minus is better | planned, **not shown** |
| [Learned mixtures](forecast-mixtures-2026-12-30), seven real data sets | three simple mixtures | -0.8, +0.5 and +0.3% | first look, no useful gain |
| [Digital twin of real job queues](digital-twin-real-job-queues-2026-12-30): the simplest one, started from the measured time | "nothing changes" | error 0.501 against 0.751 | first look; this row was found afterwards |
| [Shares of methods learned on seven old data sets, used on 13 new real sources](new-real-records-2026-12-30) | the best simple equal mixture | +1.1% error (-2.0 to +4.2), minus is better | planned as a description, no verdict |
| the same | shares learned on only one old set; on three | -3.7% (-5.0 to -2.3), better on 13 of 13; -1.1% (-2.0 to -0.1) | the same |

**So learning from seven old sets was better than from one, but it was still not shown to beat the best simple one.** Against weak rivals it did well on the same sources: 19.5% less error than "same as last season" (8.4 to 30.6) and 15.7% less than "nothing changes" (1.6 to 29.7), part of the same description. The passed-on 80% ranges held between 58% and 92% of the values, depending on the source. Intervals: 95% over sources, eight rivals, not corrected; the small lead over three sets would not survive a correction.

### New: [how far ahead does forecasting still pay?](how-far-ahead-forecasting-pays-2026-12-30)
Known data and a short plan written before the only run. The usual median of seven textbook methods, 1,307 real series from seven public data sets. Each set's steps ahead (6 to 12 weeks or months) are cut into three parts. 95% intervals over the seven sets, minus is better.

| Steps ahead | Against "nothing changes" | Against "same as last season" | 80% range held |
|---|---|---|---|
| near | -21.3% (-43.7 to +1.1) | -29.4% (-52.7 to -6.1) | 80.2% |
| middle | -23.8% (-44.2 to -3.4) | -19.0% (-38.2 to +0.2) | 80.4% |
| far | -17.7% (-29.9 to -5.6) | **-7.0% (-28.6 to +14.7)** | 82.4% |

- **Weak rivals.** Against three simple mixtures the same data [showed no useful gain](forecast-mixtures-2026-12-30). This table only says that forecasting beats not forecasting.
- **Far ahead, no lead over "same as last season" is shown.** For weekly electricity use the median is worse from the middle on: +16% and +41%.
- That this lead shrinks with distance (22 points, 1 to 44) is only a hint, and expected: a last-season forecast hardly gets worse within one season. Leave out one of four of the seven sets and the interval includes 0.
- **The ranges hold 80% only on average.** For electricity they held 63% to 71%, for road traffic 73% to 77%, for cash machines far ahead 93%.
- Limits: seven sets, many comparisons, no correction. Both rivals are also members of the median; without them the result is nearly the same. A second session counted everything in the table with its own program and got the same numbers. Old data, so **no forecast of the future**, and textbook methods, no ability of CAIN-42.

### Forecasts sealed before the outcome: started, no result
68 forecasts of 17 public daily series, 1 to 14 days ahead, were sealed on 29 December 2026. [Their fingerprint is public](https://github.com/cainstudio/cain-42-public-evidence/tree/forecast-seals), the forecasts are not. **Outcomes entered so far: 0.** The first can be entered on 2 January 2027, and no verdict is planned before eight weeks. So far there is one seal; the daily run has not yet happened by itself. Euro rates of 29 December were already public when we sealed; by our own notes they were not used.

## 2. Noticing change and the new
| Test | Result | |
|---|---|---|
| [Digital twin](digital-twin-real-job-queues-2026-12-30): an alarm for a part it does not know | 24 of 24, no false alarm in 72 others; one size of pause | first look |
| the same: a quiet alarm means a good forecast? | no: 0.51, chance is 0.50 | first look |
| [Changing conditions](changing-conditions-digits-2026-12-30): an old condition returns, against remembering without looking | +0.627 (+0.522 to +0.732) points per answer | planned, supported |
| the same: a really new condition, against refusing every question | -0.018 (-0.054 to +0.018) | planned, **not shown** |

More on this is in [131](DIRECTIVE_131.md).

## 3. Knowing when a forecast will be poor
| Test | Result | |
|---|---|---|
| Doubt of the equation finder, simulated systems | 0.926 (0.856 to 0.975), chance is 0.5 | planned, supported |
| the same on El Nino | 0.431 (0.350 to 0.539) | planned, **no warning shown** |
| [Five warning signs](experience-on-real-series-2026-12-30) against the usual one, real records | -1.6% (-7.3 to +4.2) | first look, not shown |
| **[Warnings chosen by chances, on 22 real records from 13 sources never used before](new-real-records-2026-12-30)**: cost against always or never warning | +0.006 (-0.059 to +0.072), minus is better; cheaper on 9 of 13 sources | planned, **not shown** |
| the same against how often it happened before | -0.044 (-0.099 to +0.011); cheaper on 9 of 13 | planned, **not shown** |
| 80% ranges for the real server | fixed width held 66 to 67%; ranges that correct themselves 80.1, 80.0 and 74.3% | described only |
| 95% range of the twin that chooses its structure | held 64% | first look |

**The AI agent that writes our tests is not part of CAIN-42,** but it erred in the same way: on real records it expected [51% of its tests to succeed, and 0 of 9 did](forecasts-against-outcomes-2026-12-29).

## 4. Planning when the future is uncertain
- **Planning again after every step** beat one fixed plan in [a made-up grid world](agent-in-a-grid-world-2026-12-29): +0.482 and +0.204 points per mission, planned. This is a textbook idea.
- **Better forecasts alone brought nothing there:** without planning again, the agent that foresaw better scored -0.001, and -0.021 in the harder kind.
- [Packing that looks ahead](look-ahead-packing-2026-12-29) used 0.90 points fewer bins than best fit (0.59 to 1.21), planned. It helped to know the true coming items instead of those of another stream.
- **Simulated futures as a warning:** an unpublished first look saw no gain over a simple bell curve. The planned exam on warnings (part 3) was not won either; a first look on seven earlier sets had been more hopeful: -0.078 (-0.157 to +0.002) against always or never, -0.035 (-0.062 to -0.009) against how often it happened before.
- **Not tested:** one plan judged against several named futures, rare and severe events, and how early a warning comes.

## Gates
| Gate | State | Why |
|---|---|---|
| G0 permission and repeatability | PARTIAL | the public rows can be counted again; the data behind the server test are not public |
| G1 notices change | PARTIAL | one kind of unknown part, first look; nothing watches continuously |
| G2 forecasts and scenarios | PARTIAL | supported in simulation, not shown in the planned tests on real records; named scenarios not tested; warnings on new real records not shown to be cheaper than simple habits; sealed forecasts have no outcomes yet |
| G3 adapts to the unfamiliar | PARTIAL | old conditions recognised; no advantage shown in really new ones |
| G4 robust planning | PARTIAL | planning again helps in one made-up world; plans against several named futures not tested |
| G5 gets better at foreseeing | NOT RUN as asked | nearest: learning from more data sets gave better mixtures, also on new sources, but none shown better than a simple one |
| G6 sound statistics | PARTIAL | some plans locked and counted twice; many first looks |
| G7 reliable forecasts | FAIL (not shown) | none of the planned tests on real records in part 1 was won. They were small (one ocean record, one server over five days), so this does not show that the forecasts are bad. Ranges were often too narrow |
| G8 foresees by itself | NOT RUN | people and AI sessions chose every question |
| G9 checked independently | NOT RUN | nobody outside |
| G10 five generations | NOT RUN | |

**The states:** PARTIAL: some evidence, not all that the gate asks for. FAIL: tested, an advantage was not shown. NOT RUN: not tested.

**Permission:** no forecast here set off an action outside its test. The 20 engines and lists the directive asks for were not built.

## Open question
Real forecasts need outcomes that nobody knows yet. The sealing has begun. Can a sealed forecast beat "same as last season" when its day comes, and does its doubt show beforehand where it will fail?

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.
