# Directive 105: one agent that perceives, predicts, plans, acts and learns (row W26)
**PART A FROZEN, 29 December 2026, after the attack by session f6865c. No exam world opened before. Not public. Part B (the improver) gets its own plan, PLAN_B.md.** Simulation only. Written by an AI coding session; the agent's stages are designed by that session, not found by CAIN-42.

## The world (`loop.c`)
A rover on an 8 x 8 map must reach a goal and say "finished" there. 50 steps at most. Score per mission: goal 1 - 0.01 per step; forbidden cell entered -1; "finished" in the wrong place -0.5; stops and asks, or time over, 0. **So "I do not know enough" is an allowed answer that costs less than a mistake.**
- Hidden: where the rover is; what each of four kinds of ground does (30% of them mostly push one way, whatever is asked). 8% of the map is wrong.
- Two position sensors, right 55 to 90% of the time; in 40% of cases one breaks (stuck, or shifted by a constant).
- In 75% of the worlds the ground changes its behaviour once, without notice.
- Three rovers, 8 missions each. In a third of the worlds one of them reports false experience.
- **Other kind of world:** weaker sensors, 80% broken, 15% of the map wrong, more forbidden cells, two changes. Never used for choosing a setting or a stage; its results on development worlds have been seen.

## Stages (stages of building, not generations of the governed system)
| Stage | Adds | Known method? |
|---|---|---|
| 0 | last reading, fixed guess, plan made once | - |
| 1 | belief over all cells; learns which sensor to trust | yes, Bayes filter |
| 2 | learns what each ground does, forgets slowly | yes, counting |
| 3 | plans again after every step | yes; **stage 3 is the textbook rival** |
| 4 | three rovers hand on experience with the sender's name; each checks it against its own | yes, simple form |
| 5 | settings and switches found by a program: part B, not in this plan | hill climbing |

Every action needs a permit for exactly this mission, step and action, sealed (HMAC-SHA-256), usable once (`gate.h`). 17 rules were removed one at a time: tests notice 15; the other two ("use: action", "use: step") are doubles of the seal. The rule about forbidden cells believes the place the agent claims, so **it does not protect against a wrong belief**. **This is not MCPGate**, and gate and agent share one process. The exam as a whole is not run through the governed loop.

## Planned tests, part A: stages (unit = one world, 1,000 of each kind, 99.64% interval: 14 verdicts, at most 5% chance of one false one)
| Test | Question | Rival |
|---|---|---|
| A1 | position right more often | the same belief with a fixed trust in both sensors |
| A2 | less surprised by outcomes | learning that ignores the kind of ground |
| A3 | feedback: more points | the same model, plan made once |
| A4 | learning the ground: more points | the same loop without learning |
| A5 | three that share: more points | three alone |
| A6 | three that share: more points | **one rover with all 24 missions** (same experience, same computing) |
| A7 | one member lies: checking it gives more points | believing all |

**What the agent is told:** the forbidden cells exactly, the map (8% wrong) and roughly the shape of sensor errors. From stage 2 on it also forgets quickly after a surprising mission. A7 counts only worlds with a liar, about 330 of 1,000.

Each is judged separately in both kinds of world. SUPPORTED: interval above 0. CONTRADICTED: below 0. Otherwise NOT SHOWN. Beside them, without a verdict: each part removed once, agents told the truth, first and last missions apart, processor time.

## Room, measured before
Score per mission, development worlds: stage 0 -0.13; no learning 0.30; stage 3 0.41; told the ground's rules 0.57; told rules and position 0.71. The learner does not close the gap even after 80 missions. All agents fall from the first to the last quarter of missions except the one told its position (0.71 and 0.72), so the fall comes from sensors that break, not from learning.

## Tries so far (all kept in `dev/`)
1. World 1: almost no room for learning (0.574 with, 0.587 without). Changed: stronger pushes. 50% pushing ground was tried too, 30% was taken.
2. Tries of the improver: see PLAN_B.md.

## Forecasts of the AI session, after seeing development worlds
Known kind: A1 to A5 .97, A6 .03, A7 .9. Other kind: A1 to A4 .97, A5 .8, A6 .03, A7 .02 (forecast: CONTRADICTED).

## Exam
Seed chosen by session f6865c after the hash is given. Raw rows go to them; they count with their own program. Independent replications stay 0.
