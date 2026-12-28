# Plan, fixed before the first real run (28 December 2026)

**Status:** a local study outside the engine. It adopts nothing, uses no approval and supports no adoption in any ledger. No language model is involved.

**Task.** Online bin packing: small formulas decide where each item goes. World 1, "weibull": the distribution used by FunSearch, bins of 100. World 2, "uniform": sizes 20 to 100, bins of 150 (as in the OR-Library). Our own instances, not the published files. Result: share of bins above the lower bound; lower is better.

**First order.** 1,000 measured candidates per search for everyone. The best on 4 training instances (1,000 items each) is measured once on 20 hidden ones (2,000 items each).
Arms: random formulas; greedy (change the best); greedy with five starts; archive (parents drawn from all kept kinds, weak ones too); two fixed rules made by people.

**Second order.** The improver is ten numbers: how often each kind of change is made, step sizes, how often the best is the parent. Three generations: 39 changed improvers and the present one, 6, then 12, then 24 searches each for fewer and fewer. The winner replaces its parent only if it is better on 60 unused tasks (t > 1.67). Weibull world only. A later generation starts from the adopted one.

**Final test.** 100 unused tasks per world, paired. Four main questions, two-sided t-test, Holm correction, 5%:
- H1 archive better than greedy? H2 archive better than random? (weibull)
- H3 last adopted improver better than the first one? (weibull, new tasks) H4 the same in the uniform world, which the improver search never saw?

If no improver is adopted, H3 and H4 are "not shown". Everything else is secondary, without correction. Also reported: a randomly changed improver as control, and the price of the improver search.

**What it could show at most:** one-step or few-step improvement of ten settings of a small search, on two kinds of one problem. Not an agent that rewrites itself, not sustained recursion, not a comparison with any other system.

**Seen before:** a pilot with 3 tasks per world (seeds 900000 to 900002) at 1,500 candidates: greedy was very uneven. Small trial runs used seeds 1 to 126 (improver search only), 910001, 910002, 920000 and 930000 upwards. The budget was then set to 1,000 to save time. The final test seeds have not been touched.

No changes after the start. Any later look is called exploratory.
