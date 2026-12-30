# Cycle 2: get back the abilities that inheritance costs
Follows from the pilot of cycle 1, not from its main run: lines that inherit a library solved about 87 of 100 depth-1 tasks at generation 5, a solver without library 99. Long entries use up the operations limit before the easy answer is found.
**Repair (arm "safe"):** the first 20% of the SAME limit is searched without the library, the rest with it. Learning, validation and exam all work this way. Total limit per task unchanged: 20,000. This is the textbook idea of an algorithm portfolio. The share of 20% comes from the pilot table (3,000 operations without a library already solve 99% of depth 1); it was not tuned.
**Comparison:** safe minus fixed, generation 5, worlds with shared parts, prefix 'cycle2', 100 new worlds, same rules, gate and exam as in cycle 1 (code copy in `cycle2/kernel`, differences only in Solver.solve and who uses it).
**Q1:** depth-1 tasks solved (of 20, shown as points of 100), above 0. **Q2:** all tasks: above 0 is a gain; an interval above -2 means "costs nothing that matters".
Two tests, paired t intervals at 1 - 0.05/2, unit = world. Adopted for later work only if Q1 is above 0 and Q2's interval stays above -2.
**Room and power:** the main run of cycle 1 (counted before this plan was locked) shows a smaller loss than its pilot: 95.4 against 98.1 points at depth 1. At most about 3 points can be won back. Pilot of this cycle (6 worlds, no evidence): Q1 -2.5, Q2 -2.5, spread 6. With 100 worlds the interval is about +-1.4 points.
**Q3 (does cycle 1 hold on new worlds?):** fixed minus frozen and the share of lines with five gains in a row, described with 95% intervals.
The exam now asks before learning whether every depth has 20 new tasks left (repair of the crash in cycle 1).
Forecast (e85a32, before the run): Q1 +2, Q2 -1; the repair is probably NOT adopted.

# Cycle 3: the same system with a quarter of the operations
Prefix 'cycle3', 40 new worlds with shared parts, 5,000 instead of 20,000 operations per task in learning, validation and exam. Arms fixed, wiped, long, and frozen / moresearch. Nothing is tuned for it.
**R1** fixed - wiped, **R2** fixed - long, **R3** fixed - moresearch, each above 0 at 1 - 0.05/3 (generation 5, unit = world). Forecast: all three above 0, but smaller than with 20,000.
This is the version of cycle 1, unless cycle 2 adopts the repair; then the repair is reported beside it and not used here, because both runs start together.
