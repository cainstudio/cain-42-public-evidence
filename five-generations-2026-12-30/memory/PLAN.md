# Plan: does a memory of our finished tests foresee the outcome of another test?
Written on 30 December 2026 before any forecast was computed. The author had read the table of claims before (about 90 lines of it), so this is a first look with a plan fixed beforehand, not a blind test.

**Data.** claims.csv, copy of the table of Directive 152. Used: outcome SUPPORTED (1) against NOT_SHOWN or CONTRADICTED (0). Left out: DESCRIPTIVE, INVALID.
**Unit.** The package (column folder). Tests of one package never forecast each other.
**Text used.** The question only. Not the name of the claim, not the result.
**Forecasts.**
- base: share of 1 among all claims of the other packages.
- memory: (3 x base + sum of similarity x outcome) / (3 + sum of similarity), over the claims of the other packages; similarity = cosine of tf-idf of words, fitted on the other packages only.
- shuffled memory: the same with outcomes mixed up inside the memory, 200 times, mean score. Control for the form of the formula.
- opponent rule: base rate among the other packages for the same kind of opponent. Kind by words in the question, first match: strong = best, textbook, known rule, strong, rival, usual, standard, optimal, simple rule; weak = random, chance, blind, rotation, without, new start, nothing, first, before, old; otherwise other. Shrunk with 3 x base.
**Main result.** Brier score, memory minus base (minus is better); 95% interval by drawing packages again 10,000 times, seed 158.
**Called useful** if the difference is -0.02 or better and the whole interval is below 0. Otherwise: not shown.
**Second results, described only.** Opponent rule minus base; memory minus shuffled; the same forecasts using only claims of earlier dates; share of supported claims lost if the third with the lowest forecast had not been run, against 1/3 expected by chance; the most similar pairs of questions from different packages.
**No setting is changed after the first run.**
**Limits known beforehand.** The questions were written down after the tests, partly by sessions that knew the outcome, so wording can give the outcome away: a gain would be an upper limit. The claims are not a random sample of tests.
