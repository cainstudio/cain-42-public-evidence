# W19, Directive 92: does choosing experiments well find causes sooner, and is causal knowledge worth inheriting? (29 December 2026, draft 2 after the review in REVIEW.md. Frozen only when FROZEN.sha256 exists)
**Engine:** `cause.c`, exact Bayesian averaging over all 29,281 graphs of five yes/no variables. All methods are published ones; a win is not new science. No language model takes part.
**Worlds:** made up, true causes known. One experiment = one variable set to one value, ten samples. Start: 20 samples of watching.

## Ten planned tests (`exam.py`, 99.5% intervals, unit of chance = the world, or the line of generations)
| Test | Claim | Rival | Forecast |
|---|---|---|---|
| C1 | the information rule finds arrows sooner | chance (weak; "most unsure" is shown beside it) | 0.95 |
| C2 | the same | fixed order | 0.6 |
| C3 | a **learned** rule beats the information rule (second order) | textbook information rule | 0.05 |
| C4 | hidden common cause: claims confirmed by a direct experiment are false in under 5% (upper limit; the higher of drawing worlds again and the exact binomial limit) | the limit | 0.7 |
| C5 | what-if: the right noise rule beats the wrong one | same engine, other assumption | 0.97, nearly a check: **the worlds follow the right rule by construction** |
| C6 | **one** other mechanism changed: causes predict better | all correlations | 0.02 (trials say the opposite) |
| C7 | one variable held, eight steps ahead: step model better | average of the times when that variable had that value | 0.97, nearly a check |
| C8 | generation 5 with inherited arrows | inheriting only how common arrows are | 0.95 |
| C9 | false inheritance, with doubt, costs less than 0.02 (about a sixth of the usual error of 0.12) | no inheritance | 0.7 |
| C10 | more data still helps from generation 2 to 5; **not** better learning | line without inheritance | 0.85 |

Words: SUPPORTED = whole interval on the claimed side; CONTRADICTED = whole interval on the other side; otherwise "not shown". The interval factor follows the t distribution. Shown beside them without a test: the cases in which **everything** else changed (the best case for causes), nothing changed, the target changed; causes against the average; processor time per rule. The shift worlds are only those in which the target has a cause and an effect.

**After the trials** the forecasts of C1, C6, C8 and C10 were changed and C5 to C7 got harder rivals. The exam worlds were not opened.

## Seeds and size (`exam.sh`)
discover and learned rule 1,000,000 to 1,000,399; hidden 2,000,000 to 2,000,399; time 3,000,000 to 3,000,599; counter 4,000,000 to 4,000,399; shift 5,100,000 to 5,100,599; inheritance lines 6,100 to 6,159 (trials used 6,000 to 6,013). C3: 40 candidate rules on 64 learning worlds (8,000 to 8,063), the best is written to `RULE.txt` before the freeze. If the textbook rule itself is the best (weights 0 0 0 0), C3 is reported as "no better rule found" without a test. The exam runs once. If one part fails, only that part is started again with the same line; its old .tmp file is kept and the failure is noted.

**Checks:** `second.py` and `second_parts.py` (other code for the engine), `test_cause.c` (known answers), `second_count.py` (other code and another kind of interval for the ten tests), every 40th discover world run again.

## What no result here can show
- **Compounding self-improvement.** Handing on what was seen is the same as one learner with more data (exact Bayes: the order and the number of generations do not matter). A "generation" here is a portion of data. C8 and C10 are about knowledge, not about a better improver. Only C3 is a second-order test.
- Real causes in the real world, G0 to G5, G6 to G10, third order, engines working together (none of them has a causal part).
- That a what-if answer is true for a real case: no experiment can check the assumption about the noise.

## Order
attack by another session (done) -> repairs (done) -> its look at the changes -> freeze -> run (the user said yes on 29 December: "run the Directive 92 exam after review and freeze") -> second count -> publication only with a yes to the text.
