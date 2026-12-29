# A brain-inspired memory against ordinary methods: plan, frozen before the exam streams were made

**Question:** hyperdimensional computing stores knowledge by adding up long random-looking vectors. Added sums do not depend on the order, so by design nothing is overwritten. Does it learn the four packing worlds of the lifelong test as well as ordinary methods?

- **Task, training streams (150 per world), loss:** the same as in `../lifelong`. Exam: 120 **new** streams per world (seeds 5000 to 5119).
- **Arms:**
  - *hyperdimensional:* each of the seven features is turned into one of 21 level vectors of 2,048 signs (near levels are alike), bound to a random key by multiplication and bundled; per rule the memory is the sum of coded training streams, weighted by how much better or worse the rule was than the average of the four. The rule with the best match is chosen. One pass, no gradient.
  - *hyperdimensional, corrected:* the same, plus five passes that add or subtract a stream when the choice was wrong. This one does depend on the order (worlds in sequence, order as in the list of worlds).
  - *running sums:* linear regression on the seven features and their squares and products (36 numbers), fitted from sums that are simply added up. An ordinary method that cannot forget either.
  - *five nearest:* keeps all 600 training streams.
  - *keep 10:* the net of the lifelong test, order as in the list of worlds; *one fixed rule.*
- **Two planned tests** (97.5% intervals from resampling streams within worlds): P1 hyperdimensional - one fixed rule (useful if below 0); P2 hyperdimensional - running sums (a better kind of computing here only if below 0).
- **Forecast of the AI agent:** P1 below 0: 0.7. P2 below 0: 0.15.
- **Settings:** 21 levels, 2,048 signs, no tuning on the exam; the strength of the ridge (0.001, 0.1 or 10) is chosen on the development streams.
- **Limits known before:** simulated on an ordinary processor, so nothing is learnt about special hardware or energy. Hyperdimensional computing is decades old (Kanerva 2009; Plate 1995).
