# Directive 146, answered from the evidence so far: understanding complex systems as a whole
Report of 30 December 2026. No new test. [Directive 117](DIRECTIVE_117.md) asked nearly the same; this page gives the short answer and adds what is new: chains of consequences, simulated copies of real systems, and what goes wrong with them. Written by an AI session of this project; criticised by a second one: an internal check. "Planned" means that the plan was locked before the test; "first look" means that it was not. Intervals: 99% for the failure networks, 99.5% for finding causes, 99.58% for the job queue, 95% for the copies of real systems.

**Not shown: a system that understands, foresees and improves large connected systems, and gets better at it over generations.** The directive speaks of thousands of interacting variables. Our largest test had **50 connected parts, all simulated**. Our only test on something real had small job queues with two or three hidden properties.

## Can a program foresee what one change does to the rest?
| Question | Result | |
|---|---|---|
| Foresee large failures after seeing only small ones ([160 simulated networks](failure-cascades-2026-12-29)) | better than simple rules, error -0.126 (-0.156 to -0.096). In each kind of network one simple rule was still better | planned |
| Name how the failure spreads | right in 141 of 160. There were two ways, and both were on its list | planned |
| **Protect the right four parts** | **-0.006 (-0.014 to +0.001), not shown better than a simple plan** | planned |
| Foretell what a change does to [96 small real job systems](digital-twin-real-job-queues-2026-12-30) | the simplest simulated copy, started from the measured time, did best: error 0.501, against 0.751 for "nothing changes" | first look, found afterwards |
| **Let the copy guess the hidden structure** | **not shown to help, +0.074 (-0.019 to +0.167); clear harm when the real system had a part it did not know, +0.625 (+0.488 to +0.763)** | first look |
| Find causes by choosing experiments ([400 worlds with five variables](finding-causes-exam-2026-12-29)) | textbook rule better than chance, -0.0133 (-0.0193 to -0.0072) | planned |
| Use the causes to predict after one mechanism changed | **worse than plain correlations, +0.0124 (+0.0084 to +0.0164).** After all other mechanisms changed the causes were better, -0.0174 | planned; the second number stands beside the plan |
| Deliver more value from [a whole job queue](job-queue-unknown-times-2026-12-29), four machines, 2,000 simulated worlds | **a known rule that may swap running jobs: +0.046 (+0.042 to +0.050)** of the possible value, but it wastes more machine time. **Our more elaborate rule did worse than that simple one, -0.004 (-0.006 to -0.002)** | planned |

**Understanding more did not always help to act better,** in two tests, one of them a first look. In the networks the program named the way of spreading rightly in 141 of 160, and its protection plan was still not shown better than a simple one; how much a perfect plan could gain is not known. The copy with a guessed structure did harm where a simpler one did not.

## What helped against wrong models
- **An alarm that asks: does my copy reproduce what I have already seen?** It rang in 24 of 24 systems with an unknown part and in 0 of 72 others. It says nothing about the size of errors among the known kinds, and only one size of the unknown part was tried.
- **Doubt.** Inherited arrows of cause that are false made a program worse by 0.0631; with doubt the cost was nearly gone, +0.0050 (-0.0018 to +0.0118).

## Gates
| Gate | State | Why |
|---|---|---|
| G0 permitted and repeatable | PARTIAL | plans and public rows for the planned tests; they did not run through the permission system |
| G1 describes a complex system | PARTIAL | ways of spreading and arrows of cause found in small made-up systems; the parts and the boundary were given |
| G2 dynamics on several scales | PARTIAL | from single failures to the damage of the whole network. Nothing on feedback loops or delays as such |
| G3 finds behaviour of the whole that the parts do not explain | NOT RUN as asked | the collapse was built into the simulated networks; the program foresaw it, it discovered no new kind |
| G4 improves the whole system | PARTIAL, with a known rule only | swapping jobs helped in both simulated kinds of queue, at the price of wasted machine time. Nothing of our own did: the protection plan was not shown better, the elaborate queue rule lost in one kind |
| G5 gets better at understanding systems | FAIL (not shown) | nearest: [a learned rule for choosing experiments](finding-causes-exam-2026-12-29) did not beat the textbook, +0.0048 (-0.0012 to +0.0108) |
| G6 sound statistics | PARTIAL | intervals, strong and simple rivals; many comparisons in the first look without correction |
| G7 withstands failures | PARTIAL | planted faults in our own local loop, internal: see [Directive 117](DIRECTIVE_117.md) |
| G8 shown as an ability | NOT RUN | |
| G9 checked independently | NOT RUN | independent replications: 0 |
| G10 growth over five generations | NOT RUN | |

None of the engines and files of the directive was made.

## What this suggests
**Before a larger model: a simple rival and an alarm.** In these tests a simple or known rule was hard to beat, and the alarm was cheap. A system with thousands of parts would need real data from somebody who runs one; that is the owner's decision, and nobody has been asked.

**Open question:** does a program that knows how failures spread protect a network better when it may change its plan while the failure is running? Not tested.

**The states:** PARTIAL: something is shown, the rest is missing. FAIL (not shown): tried, and the hoped-for result was not found; that does not prove there is none. NOT RUN: not tested; "as asked" means that only something nearby was tested.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
