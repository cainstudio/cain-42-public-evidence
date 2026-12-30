# Directive 135, answered from the evidence so far: finding problems, inventing, and getting better at inventing
Report of 30 December 2026. It adds no new test; it puts finished tests beside the questions of the directive. Written by an AI session of this project and criticised by a second one: an internal check. "First look" means exploratory, without a locked plan.

**Not shown: a system that finds its own problems, invents something new to science, and gets better at inventing over generations. We claim no invention.** What exists: programs that search among building blocks people or an AI coding agent gave them. Twice they found something clearly useful that also worked on kinds of problems never seen, and a third time by a very small amount. The two clear finds put known methods together.

## What our searches found, and how new it is
| Found | Did it help? | How new? |
|---|---|---|
| [A one-line rule for packing](small-switch-and-learning-2026-12-29), out of 4,026 tried | yes, planned: 5.41% waste against 6.39% for best fit on kinds never seen. Worse in 902 of 4,851 other cases | **Recombined.** Both parts and the idea of switching are known. A short search did not find this exact rule; that proves nothing |
| [Schedules for five solving methods](designed-schedules-2026-12-29) | yes, planned: cost 0.92 (0.88 to 0.96) of a tuned rule, 0.93 (0.90 to 0.96) of random designs with equal trials | **Adapted.** Evolving such schedules has been known since at least 1999 |
| [Packing formulas that see the bins](search-policy-studies-2026-12-29) | on 2,000 items yes, by 0.20 points (0.07 to 0.33); **on 5,000 items they lost** to the known rules | Novelty not checked |
| [Number patterns with proofs](hypotheses-proofs-tracing-2026-12-29) | an outside proof checker accepted 93 of 93 (first look) | **Existing.** Old mathematics |
| [Hypotheses about packing](hypotheses-proofs-tracing-2026-12-29) | 10.3% of the reported findings were false; a strict textbook search had 5.3% and found more true ones | **Existing.** The forms of the sentences were given |
| [A learned way of writing programs](offline-experiments-2026-12-27) | yes, planned, very small: +0.0038 (+0.0033 to +0.0043) on new kinds of tasks | Novelty not checked |

| [Equations of motion from data](repair-questions-and-real-forecasts-2026-12-29) | in a simulation yes, planned: error -0.675 (-1.239 to -0.152) against using similar past states; **on real El Nino records not shown,** -0.003 (-0.161 to +0.144) | Novelty not checked |
| [A rule we had taken away](rule-search-2026-12-18) | found again in 8 of 8 runs, choosing by chance in 3 of 8 (small internal experiments) | **Existing.** A rediscovery |

No full search of the literature was made for any of them.

**A search does not always beat chance.** Evolution beat random designs for the schedules. But [120 of 120 random settings](search-policy-studies-2026-12-29) beat the policy our searches start from, and random search beat [our search for its own settings](five-tests-no-compounding-2026-12-29) in 46 of 48 chains.

**Who had the ideas?** People and an outside AI coding agent chose the problems, the building blocks and the tests. The programs chose among what they were given. That is no invention by CAIN-42, and none of these programs contains a language model.

## Gates
| Gate | State | Why |
|---|---|---|
| G1 finds problems by itself | NOT RUN | no program of ours has ever done it, see [Directive 125](DIRECTIVE_125.md) |
| G2 original ideas | FAIL (not shown) | one program was tested: its hypotheses came from given forms, and a textbook search did better. Nothing original is known to us |
| G3 working prototypes, tested | PARTIAL | the rule and the schedules were found by programs, fixed, and examined on new kinds. The problem and the test came from outside the program |
| G4 inventing together | NOT RUN | nearest: [teams of searchers at equal computing](offline-experiments-2026-12-27), where no honest team beat one searcher (first look) |
| G5 gets better at inventing | NOT RUN as asked | nobody tested it on inventing. Nearest, for us: [a process CAIN chose among given settings](second-order-audit-2026-12-29) made better improvements than its first version, +0.067 (+0.059 to +0.076), repeated +0.077. Against us: exactly 0 on a wording it never saw, and only one step. The learned way of writing programs did not keep growing (generation 8 against 4: +0.0004, 0.0000 to +0.0009) |
| G6 better than frozen rivals | PARTIAL | the first two rows of the table; against it: the lost comparisons above |
| G7 withstands attacks | PARTIAL | attempts to break the packing rule found where it is worse; made by ourselves |
| G8 new kinds of problems | PARTIAL | the first two rows, one field each. In another field [a packing formula lost all 20 comparisons](DIRECTIVE_130.md) |
| G9 repeated by outsiders | NOT RUN | independent replications: 0 |
| G10 growth over five generations | NOT RUN as asked | never tested on inventing. Nearest, on search programs: [six trial chains](five-generation-trials-2026-12-29) never rose five times in a row, and one plain search did better on average (first look); [all four planned gates failed](five-tests-no-compounding-2026-12-29) in a study of two generations; [3,584 counted generations](generation-history-2026-12-28) show improvements, but no growth of the growth |

The twelve files of the directive were not written: without an inventing system there would be nothing true to put in them.

## What would be needed
- **A judge from outside for "new".** We cannot certify our own novelty.
- **Building blocks that are not given.** With a fixed set, a program can only find new arrangements. New kinds of parts would need a program that writes freely, for instance a language model; none is used in these experiments, and that is the owner's decision.

**Open question:** can a program find a useful method that is in none of its building blocks and that an outside expert does not know? Not tested.

**The states:** PARTIAL: something is shown, the rest is missing. FAIL (not shown): tried or looked for, and the hoped-for result was not found; that does not prove there is none. NOT RUN: not tested; "as asked" means that only something nearby was tested.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
