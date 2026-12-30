# Directive 139: mathematics, new algorithms and proofs, answered from the evidence so far
Report of 30 December 2026. It adds no new test; it puts finished tests beside the questions of the directive. Written by an AI session of this project; criticised by a second one: an internal check. "First look" means exploratory, without a locked plan.

**We know of no new mathematics found by any program or session of ours. Improving a program that searches for formulas was tried, and an advantage was not shown.** What exists is smaller and real: a proof checker has accepted proofs of ours, all of known kinds of statements, and searches have found a few useful variants of known methods for small tasks.

The questions, the building blocks and most proofs came from outside AI coding agents, not from a CAIN-42 engine.

## Proofs: checked by Lean, an independent proof program
| What | Result | What it does not show |
|---|---|---|
| [A program finds number patterns and writes the proofs](hypotheses-proofs-tracing-2026-12-29) | Lean accepted 93 of 93 (first look) | all old mathematics, relatives of Fermat's little theorem; the form of the sentences was given |
| [Endless streams on which a packing rule wastes bins](packing-proofs-lean-2026-12-29) | proven for the tables of 50 of 60 formulas from CAIN's earlier search, and for best fit: 2% to 20% waste for ever | that every online rule loses on some stream is long known. That the tables equal the programs was only checked by calculation. For the other 10 nothing is known |
| [A packing rule never overfills a bin; no request runs without a permit](small-switch-and-learning-2026-12-29/safety/README.md) | proven for two small models | the real programs are not proven |

**Lean says that a proof follows from its assumptions.** It does not say that the statement is new, useful, or true of the real program. The second row is a proof against our own earlier formulas.

## Algorithms: found by search
| What | Against | Result |
|---|---|---|
| [A one-line packing rule](small-switch-and-learning-2026-12-29), a switch between two known rules (planned) | best fit | 0.97 points less waste on kinds never seen (0.69 to 1.25); on 4,851 uniform ranges better in 1,752, equal in 2,197, **worse in 902**. A random switch between the same two rules was clearly worse, by 1.72 (1.10 to 2.34) on known kinds, so the search was worth something. The stronger known learning rule SS\* was not tested |
| [G2, a second version of our formula search](five-tests-no-compounding-2026-12-29) (planned, 560 tasks) | greedy search; its own predecessor G1 | 0.274 points less waste than greedy, **but 0.095 more than G1.** Sum of squares beat it in 554 of 560 tasks (not planned) |
| [Schedules of five known solvers](designed-schedules-2026-12-29) (planned) | random design with equal trials, the hardest of four rivals; a tuned fixed rule | cost 0.93 (0.90 to 0.96) and 0.92 (0.88 to 0.96), in counted steps and without the effort of designing. On two of eight kinds the fixed rule was slightly better |
| [Formulas that see the bins](search-policy-studies-2026-12-29) (planned) | sum of squares, a known rule | better on streams of 2,000 items of the kinds they were trained for, **worse on 5,000**. At 2,000 no gain over a published improvement of that rule is shown |
| [Our best circuit search](strong-rivals-2026-12-29) (first look) | a textbook method | **54 against 86 of 100 problems solved;** the textbook was better in 90 of 90 worlds |
| [Smaller circuits over five generations](strong-rivals-2026-12-29) (first look) | one run with the same work | 328.7 against 330.3 gates, three seeds, not shown |

None is claimed to be new, and we chose the rivals ourselves. Schedules of this kind are known since at least 1999, and we made no full search of the literature for any of them. No better growth of the running time with the size of the problem was shown or claimed.

## Trying to refute one's own ideas
[A program wrote hypotheses about packing and tested them on new data](hypotheses-proofs-tracing-2026-12-29): 10.3% of its findings were false, against 17.9% when everything that looks significant is reported (planned). **One strict search in all the data did better: 5.3%, and more true findings.** Most of its false findings came from a flaw in our design. In the number patterns the hunt for counterexamples refuted 0 of 527: the first six values had already settled them.

## Does the search for formulas get better?
- [Evolving the settings of the searcher](search-policy-studies-2026-12-29) (planned): choosing by score did worse than accepting every change, -0.078 (-0.115 to -0.041). 120 of 120 random settings beat the start (not planned).
- [Evolving the improver over several generations](five-tests-no-compounding-2026-12-29) (planned, 40 lines): +0.003 (-0.019 to +0.025) against a fixed improver. It levels off, and all four planned gates failed. In its favour: learned building blocks helped in other packing worlds (38 of 40 lines) and on covering, a new kind of problem (32 of 40).

## Gates
| Gate | State | Why |
|---|---|---|
| G0 scope and repeatable | PARTIAL | plans, rows and check programs for the tests above; the plan for the number patterns was not saved in version control before its run |
| G1 understands mathematical problems | NOT RUN as asked | people or coding agents put every problem into form; no test on held-out mathematics |
| G2 finds algorithms | PARTIAL | variants of known methods, better than the named rivals on small made-up tasks; stronger known rivals sometimes won |
| G3 proofs and counterexamples | PARTIAL | proofs accepted by Lean, streams that break our own formulas; no new theorem, and no reader outside |
| G4 carries structures to another field | NOT RUN as asked | nearest: building blocks learned on packing helped on covering, a related problem |
| G5 gets better at discovering | FAIL (not shown) | the two tests above. [An improver that may change its rules](rule-search-2026-12-18) found again one useful rule, which people had written and taken out |
| G6 scientifically valid | PARTIAL | known results are named as known; no complete search for earlier work |
| G7 right and repeatable | PARTIAL | second counts with other code; the found programs were tested, not proven |
| G8 discovers by itself | NOT RUN as asked | nearest: a program chose sentences and wrote proofs in one given family, and another chose among 4,026 packing rules of a given form |
| G9 checked independently | NOT RUN | Lean is a program from outside and checks the steps; nobody outside has read what the statements mean |
| G10 five generations | NOT RUN as asked | nearest: the generations in the second test above, which level off |

**None of the engines and lists of the directive was made.**

## What would help most
**Somebody who knows the field reads one result.** For the packing rule that means: is this switch already known, and is it worth a page? This is advice, not a result; the decision is the owner's, and nobody has been asked.

**The states:** PARTIAL: something is shown, the rest is missing. FAIL (not shown): tested, and the hoped-for advantage was not found. NOT RUN: not tested.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
