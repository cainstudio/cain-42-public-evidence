# Learning four worlds one after another: plan, frozen before the exam streams were made

**Question:** when one small learner is taught four packing worlds in sequence, how much does it forget, and does keeping a few old examples prevent that?

- **Task:** see the first 250 items of a stream (seven simple features), choose one of four known packing rules for the whole stream of 5,000. Loss = bins wasted above the best of the four, in percent points.
- **Worlds:** triangle, two humps, tiny items, near a third. Known from development streams: sum of squares is best on triangles and bad near a third, so the worlds disagree.
- **Learner:** a net with 12 hidden units that predicts the waste of each rule. 150 training streams and 3,000 steps per world; the same number of steps in every arm. All 24 orders of the worlds.
- **Arms:** plain (one world after another); keep 10 (ten old streams per earlier world, half of the steps); hold on (weights important for earlier worlds are held, strength chosen on development streams); own net (one net per world, chosen by the nearest mean of the features); all at once (upper bound, not a sequence); only first (stops after one world); one fixed rule (the single best rule over all training streams).
- **Exam:** 120 fresh streams per world. Three tests, 98.3% intervals from resampling streams within each world, averaged over orders:
  F1 plain: loss on earlier worlds at the end - directly after learning them (forgetting if above 0);
  F2 keep 10 - plain, loss over all four worlds at the end (helps if below 0);
  F3 keep 10 - one fixed rule, same measure (useful if below 0).
- **Described only:** the other arms; loss on the fourth world before it was taught, against the fixed rule of the first three worlds (forward transfer).
- **Forecast of the AI agent:** F1 0.85, F2 0.8, F3 0.75.
- **Known before:** forgetting and keeping old examples are textbook knowledge (replay; elastic weight consolidation, Kirkpatrick and others 2017). A win is not new to science and is not self-improvement: the learning method itself does not change.
