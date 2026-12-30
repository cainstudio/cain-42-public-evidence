# Directive 142, answered from the evidence so far: one system for all kinds of problems
Report of 30 December 2026. No new test and no new calculation. Most of this directive was already asked in others; this page points to those answers and adds only what is new. Written by an AI session of this project; criticised by a second one: an internal check. "Planned" means that the plan was locked before the test; "first look" means that it was not. I grouped the tests after seeing their results.

**Not shown: a system that understands unfamiliar problems, joins knowledge from different fields and gets better at that over generations.** What we have are separate small programs, each made for one kind of problem. **The one rule of ours that we know was tried on three kinds of planning problems won all its tests (7 of 7) only on the first. What held in more than one place were textbook ideas, such as asking the most useful question next, and those not everywhere.**

## Already answered
| Question of the directive | Answer | Page |
|---|---|---|
| does something learned carry over to unfamiliar problems? | sometimes near home; further away one head start, which fresh examples matched, otherwise nothing or harm | [120](DIRECTIVE_120.md) |
| does it form concepts and build new solutions from known parts? | not shown | [130](DIRECTIVE_130.md) |
| do joined parts give more than the parts alone? | twice, for reasons known beforehand; no new ability | [122](DIRECTIVE_122.md) |
| does it find a better arrangement of its parts? | three times by a search made beforehand; while running mostly not shown | [138](DIRECTIVE_138.md) |
| do its engines understand each other? | tested only for made-up rules in a fixed form | [134](DIRECTIVE_134.md) |
| what does it do under unfamiliar conditions? | recognises old ones; in really new ones not shown better than refusing | [115](DIRECTIVE_115.md) |

## What is new here
### 1. The same thing in several fields
Packing, scheduling, knapsack and covering are neighbours: all ask for the best arrangement under limits. A reader would hardly call them different fields. That makes the first rows weaker news for us, not better: even between neighbours little carried over.

| What | Field | Result | |
|---|---|---|---|
| **CAIN's rule for choosing parents** ([runs](https://github.com/cainstudio/cain-42-parent-selection-comparison)) | packing | 7 of 7 tests won; greedy and random search beat the rivals too | planned |
| | scheduling | 1 of 7; this run has a weakness we found ourselves | planned |
| | knapsack | 0 of 7 | planned |
| **Knowledge learned in packing, as a head start** ([study](five-tests-no-compounding-2026-12-29)) | covering | better in 32 of 40 lines; **a plain search with fresh examples did as well** | planned study, all four main gates failed |
| **Ask the most useful question next** (textbook) | [finding causes](finding-causes-exam-2026-12-29), minus is better | -0.0133 (-0.0193 to -0.0072) against chance | planned |
| | [repairing code](repair-questions-and-real-forecasts-2026-12-29), against a random question | +10.6 points (+4.2 to +17.6) | planned |
| | [which answers to check](which-answers-to-check-2026-12-29), real flight records, against random checks | +3.66 (+2.35 to +4.97) | planned, but see below |
| | the same, real stock records | **-0.18 (-0.49 to +0.14), not shown** | planned |
| **Do not hold on to the first plan** (textbook) | [grid world](agent-in-a-grid-world-2026-12-29), planning again after every step | +0.482 and +0.204 points per mission | planned |
| | [job queue](job-queue-unknown-times-2026-12-29), swapping a running job | +0.046 (+0.042 to +0.050) and +0.041 (+0.037 to +0.046) of the value in time; wastes more machine time | planned |
| | [packing](look-ahead-packing-2026-12-29), choosing again, minus is better | -0.60 (-1.11 to -0.09), but **second set -0.27 (-0.76 to +0.23): not shown** | planned |

- **The flights are half a result:** the plan asked for a gain on flights and stocks together, so that test counts as not shown.
- **More against the first idea:** no rule for [the next skill to practise](experience-on-real-series-2026-12-30) beat equal shares beyond doubt (first look); choosing experiments [by evidence](offline-experiments-2026-12-27) gained +0.0061, below the 0.01 we had called worthwhile, and simply taking the best so far did as well. **The learned version** [did not beat the textbook one](finding-causes-exam-2026-12-29): +0.0048 (-0.0012 to +0.0108), minus is better.
- **The list is not complete.** I picked these two ideas after seeing the results.
- **These are different programs that follow the same idea,** each written by an AI coding session for its field. No program noticed that an idea fits. So this shows that the ideas are general, not that our system is.

### 2. Seeing what kind of problem it is
| Test | Result | |
|---|---|---|
| a coordinator of search methods ([look](right-method-per-kind-2026-12-30), see [123](DIRECTIVE_123.md)) | gave about 70% of the work to the same method on every kind, although another did better on two | first look |
| does likeness tell whether experience will help? ([seven real data sets](experience-on-real-series-2026-12-30)) | the most similar teacher raised the error by up to 19% | first look |
| the same: a small trial on the new problem | noticed 15 of 16 harmful cases, but also refused 11 of 26 helpful ones | first look |
| the same problem in other words ([audit](second-order-audit-2026-12-29)) | the improved improver gained exactly nothing on a wording it had never seen | first look |

**Reading, not tested:** trying a little on the new problem told more than judging by likeness.

### 3. Does it know which way to go: use, combine, learn or refuse?
No program of ours chooses among all of these. Pieces were tested: [refusing](changing-conditions-digits-2026-12-30) in really new conditions was not beaten (-0.018, -0.054 to +0.018, planned), and [a learned chooser](designed-schedules-2026-12-29) of solving methods was too sure of itself on new kinds by 15 points (+0.105 to +0.201, planned).

## Gates
| Gate | State | Why |
|---|---|---|
| G0 permitted and repeatable | PARTIAL | locked plans and public rows for many tests; as far as we checked, the tests above did not use the permission step; for E172 we did not check it |
| G1 describes any problem by its structure | NOT RUN | every program gets its problem in a form made for it. Nearest: the coordinator in part 2 did not recognise the kind |
| G2 joins knowledge from different fields | FAIL (not shown) | one-way use only. From packing, a formula and a rule brought nothing or harm elsewhere, see [130](DIRECTIVE_130.md); learned knowledge helped on covering, but fresh examples did as well. We know of no problem solved with knowledge from two fields |
| G3 joined abilities solve unfamiliar problems better | PARTIAL, one field | [two abilities](two-abilities-2026-12-29): +10.4 points over the better one (+7.8 to +13.1), planned, on new problems of the same kind, at equal counted steps but 6% more processor time; a textbook method solves far more |
| G4 broad abilities without losing old ones | PARTIAL, mixed | gains on kinds not seen inside one field; losses in foreign worlds. Forgetting tested in one small task only |
| G5 gets better at generalising | NOT RUN | nearest: E172, one better improvement process, nothing on an unseen wording |
| G6 sound statistics | PARTIAL | plans, controls and negative results are public; our own pages still needed corrections |
| G7 reliable and repeatable | PARTIAL | many counts can be repeated by a reader; most engines are private |
| G8 solves general problems by itself | NOT RUN | |
| G9 checked by outsiders | NOT RUN | |
| G10 five generations | NOT RUN | |

None of the 20 engines and lists of the directive was built. **There is no general benchmark either:** our tests are mostly small made-up problems chosen by this project, so they cannot measure how broad a system is.

## What this suggests
**No "universal" engine now.** Joining programs that each work in one field would give one program with many fields, not a general one. If breadth is to be tested, the honest first step is small: a set of tasks from several fields that somebody else chose, the same computing for everyone, and simple rivals beside. Such a test needs its own plan and the owner's yes.

**Open question:** does a short trial on the new problem choose the right method more often than always using one good textbook method, across fields? Not tested.

**The states:** PARTIAL: something is shown, the rest is missing. FAIL (not shown): tried, and the hoped-for result was not found; that does not prove there is none. NOT RUN: not tested.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
