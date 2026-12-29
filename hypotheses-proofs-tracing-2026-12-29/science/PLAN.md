# A program that proposes hypotheses and tries to refute them: plan, frozen before the exam

**Question:** a program looks at packing results, writes down hypotheses by itself and keeps those that survive a test on new data. Are its findings more often true than when it reports what looks significant in the data it searched?

- **World:** simulated streams of 5,000 items from seven kinds (three of `closed_loop`, four of `compact`), each packed with four known rules.
- **What the program may say:** "Overall rule B wastes less than rule A, but for streams with *feature* above / below *value*, A wastes less than B." Seven features, nine values each, both directions, all ordered pairs of rules: up to 1,512 sentences. It proposes **exceptions** only, because the general order of the rules is known. The form of the sentences is given by the AI agent; the program chooses the sentences.
- **One investigation = 120 streams.** 300 investigations, all with the same number of streams in every arm:
  - *search and report:* tests every sentence on all 120, reports up to ten with p < 0.05;
  - *strict search:* the same, p < 0.05 divided by the number of sentences tested;
  - *search, then try to refute:* searches in 60 streams, writes down its best ten, tests only those on the other 60 with p < 0.05 / 10.
- **Truth:** 6,000 other streams. A finding is false if there A does not waste less than B under the condition, or B does not waste less than A overall.
- **Planned tests,** 97.5% intervals from resampling investigations: S1 share of false findings, try to refute - search and report (better if below 0); S2 true findings per investigation, try to refute - strict search (better if above 0).
- **Forecast of the AI agent:** S1 below 0: 0.9. S2 above 0: 0.5.
- **At the end** the program makes one large investigation (3,000 + 3,000 streams) and lists what survives.
- **Known before:** that testing on new data protects against false findings is textbook knowledge. New here is only that our software writes the sentences. Investigations share one pool of 6,000 streams, so they are not fully independent.
