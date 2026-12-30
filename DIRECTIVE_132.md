# Directive 132: how far can our abilities, and our own checks, be relied on?
Report of 30 December 2026, answered from the evidence so far. No new test was made for it; it puts finished tests beside the questions of the directive. Written by one AI session, criticised by a second one: an internal check. "First look" means exploratory, without a locked plan.

**A system that knows how reliable it is, and gets better at that over generations, is not shown, and no gate is complete.** What we can say is narrower: we measured how much our own checks miss, and it was a lot. The checks got better where we repaired them after seeing what they had missed. That is ordinary repair, not a system improving itself.

## What do our own checks notice?
| What was planted | Noticed | After a repair |
|---|---|---|
| [small errors in our own programs](what-our-tests-notice-2026-12-30) | 581 of 906 (64%) by the existing tests | in the evidence checker alone: 208 of 209, before that 108 of 172 (two different sets of planted errors). The new tests were written after seeing the misses |
| [malformed packages, 360](what-our-tests-notice-2026-12-30) given to the evidence checker | 144 refused, 157 accepted, it stopped at 59 | 355 refused, 5 accepted, never stopped. That holds for these 360: 19 other odd packages stopped the first repair five more times |
| [one changed number in published results](changed-numbers-do-our-checks-notice-2026-12-30), seal renewed | 79 of 192 (41%) | 118 of the same 192 (61%); 2 only changed the printed output, 72 showed nothing |
| [errors in 80 short made-up studies](self-critic-test-2026-12-29) | two AI critics of one model: each found 22 of 22 announced and 2 of 2 unannounced, no good study rejected | no repair; a simple fixed program did just as well |

All were planted by ourselves. **Errors nobody thought of are the harder case:** [an outside AI audit](README.md#external-ai-audit-scan-13-25-december-2026) found four ways around our permission check.

**Programs check numbers, not sentences.** Two false assurances of our own: front pages of ours called some security gaps fixed [while they still worked](README.md#external-ai-audit-scan-16-28-december-2026), found by an outside AI audit; and for about a day one said "worse on 0 of 20 tasks" where "better" was meant. The numbers were right, the word was wrong, and no program noticed.

**An example from this very report:** the program that measured the third row had a fault of its own. It counted "ran out of time" as "noticed". No check found it; a session stumbled over one row that did not fit. The numbers above are measured with the repaired program.

## Is stated sureness right?
It held in some familiar settings and often failed on new ones: [Directive 124](DIRECTIVE_124.md) has the tables. The clearest case: [a learned chooser](designed-schedules-2026-12-29) was too sure by 0.151 (0.105 to 0.201) on new kinds of problems, and its low sureness hardly warned. In [really new conditions](changing-conditions-digits-2026-12-30) an agent that may refuse was not shown to do better than refusing everything, and clearly worse when a wrong answer costs 3.

**Our own first looks held up when nobody had picked the best of many:** [eight of nine](first-looks-against-exams-2026-12-30) kept at least 81% of their size in the locked exam. Of two looked at only afterwards, one kept 90% and one 18%. Of two picked as the best of 18, one vanished and one turned round. And [a program that judged its own changes](coordination-and-memory-2026-12-29) saw a gain of 0.370 where new tasks gave 0.047 (first look).

## Do several checks count more than one?
Only if they do not err together. Our sessions run on models of one family, and the two AI critics above did not differ on a single study. **So agreement between our sessions is no independent confirmation.** In [a made-up world of advisers](advisers-with-common-errors-2026-12-29), counting those less who err together helped a little: +0.019 and +0.013 points per question. How much our own sessions err together has not been measured yet.

## Where should checking effort go?
[Planned test on two real data sets](which-answers-to-check-2026-12-29): ten well-chosen checks beat ten random ones for flights, +3.66 points (+2.35 to +4.97), and not for stocks, -0.18 (-0.49 to +0.14). The plan asked for both, so the claim is not supported.

## Gates
| Gate | State | Why |
|---|---|---|
| G1 a record of what each ability has shown | PARTIAL | a [claim registry](CLAIM_REGISTRY.md) and a [registry of tests](REGISTRY.md) with limits exist; both are about tests, not about every engine, and nothing marks a result as out of date |
| G2 foresees its own failures | PARTIAL | sureness useful in some known settings; on new ones not shown |
| G3 reliability of the whole | PARTIAL, simulation only | only the way [failures spread](failure-cascades-2026-12-29) was named, rightly in 141 of 160 simulated networks. That is not the reliability of a whole, and the chain of CAIN-42 parts was never measured as a whole |
| G4 effort where it is needed | FAIL (advantage not shown) | helped with flights, not with stocks |
| G5 improves its own checking | NOT RUN | sessions repaired the checks; no system did |
| G6 better than frozen earlier versions | NOT RUN as asked | nearest: the repaired checks against the old ones on the same 360 packages and the same 192 changed numbers. Both were repaired after seeing the misses; the gate needs new errors |
| G7 withstands attacks | PARTIAL | attacks by ourselves and one outside AI audit |
| G8 other fields | NOT RUN | |
| G9 repeated independently | NOT RUN | nobody outside |
| G10 second order | NOT RUN | |

Of the twelve files the directive asks for, this page stands for the report. The others are not written: without a system there would be nothing true to put in them.

**The states:** PARTIAL: something is shown, the rest is missing. FAIL (advantage not shown): tested, and the hoped-for advantage was not found. NOT RUN: not tested.

## What would help most
Errors planted by somebody outside, who does not tell us what they are. Until then we only know how well we find the kinds of errors we can think of. This is advice, not a result; the decision is the owner's.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
