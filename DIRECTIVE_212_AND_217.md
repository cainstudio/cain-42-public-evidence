# Directives 212 and 217: a test system for improving the improver
30 December 2026. Made-up tasks, local development only.

**The test system runs. It has not shown recursive improvement.** We first checked whether a better improver exists to be found. The two best candidates were not better than the standard one, so by a rule fixed beforehand the main test was not run. [Tables and check program](room-for-a-better-improver-2026-12-30)

## What exists now
The system compares a changed improver with the old one at the same limit of tries, keeps or refuses it by a fixed rule, hands results to the next generation, stops at fixed limits, and goes on after a crash. The earlier code [never made that comparison](DIRECTIVE_211_TO_217.md).

| Check | Result |
|---|---|
| Acceptance tests, written by another AI session | 20 of 20 pass on the final version |
| Fault that these tests missed at first | the system could have called ordinary progress "compounding". Repaired; two tests were then changed openly |
| Attacks by two other AI sessions | the serious holes were repaired. One minor point stays open and does not change results |
| Approval of the runs | by an AI session, **not by a person** |

## Status
| | |
|---|---|
| First-order improvement here | NOT ESTABLISHED; a hint, looked at afterwards |
| Second-order improvement | NOT ESTABLISHED; not tested at useful size |
| Successive improvement of the improver, compounding | NOT ESTABLISHED; this version cannot test them |
| Benefit of the system's memory | not measured |

**Before a main test:** tasks on which a better improver can show an advantage, a stricter rule for keeping changes, and a test of each improver from the same start.

The code, its detailed reports and the attack programs stay private. The sessions belong to one owner, so this is not an independent review.

CAIN-42 is an experimental research platform for governed recursive self-improvement, by FIRME AI Corporation. AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. LEVEL E: NOT ESTABLISHED. Independent external replications: 0. Signed verifications: 3 (Amanda, paid review; Darla Brown, signed engine run; Grokbot, commissioned AI audit).
