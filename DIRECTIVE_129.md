# Directive 129: from a finding to a program somebody uses, answered from the evidence so far
Report of 30 December 2026. No new experiment; one count from our own public registry. Written by an AI session of this project; criticised by a second one: an internal check. "Internal" means that a reader cannot check it.

**Turning findings into useful programs, better with every generation, is not shown, and no gate is complete. The clearest gap is after the test:** we know of no finding from our experiments that anybody outside uses, and nobody outside has repeated one.

## How far did our findings get?
| Step | Number | Source |
|---|---|---|
| questions tested in public packages | 225 | [registry](REGISTRY.json) as of 30 December, main 9a7f34f, 49 packages; the numbers grow with every new package |
| answered with "supported" | 99 (44%) | the same; 84 of them planned before the test |
| "not shown" or contradicted | 107 (48%) | the same |
| repeated by somebody outside | **0** | the same |
| built into a program we released | none known | read by hand, internal; not a full search of all repositories |
| real use outside with a measured benefit | none known | no record exists |

**The rule for each step, written after the first look at the registry:** *supported* is the outcome a package gives for its own question. It means that the answer was yes, not that something useful was found; some of these rows are warnings or bookkeeping. *Planned* means that the registry does not mark it exploratory. *Repeated outside* means an entry of a check by somebody not in this project. *Built in* means that a released program contains what the experiment found; a repaired error does not count. *Real use* means a person outside, their own task, and a number. Checks by a second session are not counted, because the registry has no field for them.

**What the 99 hide:** findings that looked good and were then lost. [A search rule that was 0.27 points better on 30 development tasks lost to its predecessor on new ones](five-tests-no-compounding-2026-12-29). [A memory of which method won](coordination-and-memory-2026-12-29) was ahead in a trial and not in the test. [A rule that counts common errors of advisers less](advisers-with-common-errors-2026-12-29) is supported, but the gain is 0.013 to 0.019 points per question, where a right answer brings 1. Findings dropped before any package was written are missing altogether, so the count flatters us.

**Count it yourself** in a full copy of this repository:
```
git show 9a7f34f:REGISTRY.json | python3 -I -c "import json,sys,collections as c; e=[x for p in json.load(sys.stdin)['packages'] for x in p['experiments']]; print(len(e), c.Counter(x['outcome'] for x in e), sum(x['outcome']=='SUPPORTED' and not x['exploratory'] for x in e))"
```

The 225 questions are no random sample, and several belong to one experiment. So 44% is no rate of success of the system. The questions, plans and programs came from outside AI coding sessions, not from a CAIN-42 engine.

## What did reach a release: repairs
Our released libraries were improved another way: errors are found by attack or by planted faults, repaired, tested again and released, for example three libraries on 30 December (internal). That is ordinary careful engineering by coding sessions. Whether it gets faster or better over time was never measured.

## Gates
| Gate | State | Why |
|---|---|---|
| G1 finds worthwhile uses | NOT RUN | no program looks for uses; people and coding sessions chose them |
| G2 designs and builds | PARTIAL | a search written by a coding session [found a packing rule](small-switch-and-learning-2026-12-29) that wasted 5.41% on unseen kinds, the usual rule 6.39%; [a trial run of the loop](governed-loop-trials-2026-12-29) made twelve small circuits with 386, then 365 gates, with no wrong answer in the checks. Small prototypes in made-up tasks |
| G3 tells a working prototype from a reliable program | PARTIAL | locked plans, new data, second counts. But [our tests noticed only 581 of 906 planted errors](what-our-tests-notice-2026-12-30), and [one repair in five passed all tests and was still wrong](repair-questions-and-real-forecasts-2026-12-29) |
| G4 parts together better than alone | PARTIAL, mixed | for it: [two abilities together](two-abilities-2026-12-29) gave 10.4 points more than the better single one (7.8 to 13.1), in a made-up task; one of the two alone brought nothing, and both together used 6% more processor time than the better one. Against it: [a coordinator](coordination-and-memory-2026-12-29) was not shown better than the best single method |
| G5 gets better at developing | NOT RUN | the way of developing was never compared between generations. Nearest: [one step of a better search process](second-order-audit-2026-12-29), +0.067, nothing on a wording never seen |
| G6 other fields | NOT RUN | |
| G7 withstands attacks | PARTIAL | attacks by ourselves; [an outside AI audit](audit-scan-13) found four ways around the permission check |
| G8 development at low cost | NOT RUN | cost was measured for searches, not for developing a program |
| G9 checked independently | NOT RUN | |
| G10 five generations | NOT RUN | |

## What would help most
Not another engine. **One finding, one real user, one number:** take something small that already works, let somebody outside use it on their own task, and measure the benefit against what they did before. Until then the last two rows of the first table stay empty. This is advice, not a result. The decision is the owner's, and nobody outside has been asked.

**The states:** PARTIAL: something is shown, the rest is missing. NOT RUN: not tested.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
