# CAIN-42 RSI research: public evidence and limits

This index points to the existing public record. It does not release new experiment
data or claim a new reproduction. The links pin the inspected source commit so later
README edits cannot silently change the basis of the summary.

| Study | Directive | Evidence status | Generations | Baselines | Reproduction | Publication |
| --- | --- | --- | --- | --- | --- | --- |
| [Second-order audit][audit] | E172 / E179 | E2: reported and raw artifacts available | One demonstrated improver update in E172; E179 is not a second-order test | Initial and random settings; stronger start discussed | Internal recalculation, not independent | Existing public package |
| [Four parent-rule comparisons][parents] | NOT DOCUMENTED here | E2: reported and raw artifacts available | NOT DOCUMENTED here | OpenEvolve and DGM-inspired rules, not whole systems | Internal recalculation; 12 of 14 replayed rows matched | Existing public package |
| [Five-generation design trials][trials] | 78 | E2: exploratory trials; planned confirmatory test did not run | Five planned; no chain improved five times consecutively | Plain search, textbook solver, guessing | Second internal analysis reported | Existing public package |
| [Fixed versus replaced improver][fixed] | NOT DOCUMENTED here | E2: planned synthetic test, 60 chains | Five | Fixed versus self-replacing top level | Internal second scoring reported | Existing public package |
| [Improver-of-improvers pilot][pilot] | NOT DOCUMENTED here | E2: ten exploratory lineages | Five | Fixed or blind comparisons and matched knowledge | Internal pilot, not independently reproduced | Existing public package |
| [Improver-of-improvers planned test][planned] | NOT DOCUMENTED here | E2: 60 lineages and two-part primary test | Six | First improver, fixed reuse, blind changes, compute sensitivity | Reported internal study | Existing public package |
| [Strong-rival checks][rivals] | NOT DOCUMENTED here | E2: exploratory controls and raw artifacts | Five versus one long run in one comparison | Decision diagram, one long run, textbook planners | Internal subset check reported | Existing public package |

## What the results do and do not support

- E172 reports one useful change to a bounded improvement process, with no gain
  on unseen wording. E179 observed successive gains in some chains but did not
  establish compounding under its own rule.
- In the parent-rule study, the unit was the paired task, not each repeated
  world. The comparison controlled measured candidates, not full-system compute
  or causality. OpenEvolve's replay was incomplete; this is not a four-benchmark
  comparison against the complete external systems.
- In the fixed-versus-replaced study the fixed top level scored better by 0.0098
  (95% interval 0.0055 to 0.0140). In the planned improver study, generational
  knowledge helped, but the last improver did not demonstrably beat fixed
  solution reuse: +0.0002 (95% interval -0.0001 to +0.0005).
- The strong-rival checks report that a textbook circuit construction method
  beat CAIN in all 90 sampled worlds. Five generations were not shown to beat
  one long run in the reported circuit-reduction comparison.

E2 describes recovered evidence, not scientific validity. Where a package
reports a replay or recalculation by another session from the same project, it
is labeled internal. This index does not independently verify CI execution or
assert external certification. Each linked package provides its own methods,
rows, checksums and limitations; use those instructions to distinguish checking
existing bytes or recalculating statistics from running the original experiment.

CAIN-42 passed the owner-commissioned Grokbot [Scan 23][scan] on all seven items
in its public-evidence scope. That was not a security or release certification
and did not test the private engines. [Class E qualification][class-e] does not
itself establish an unaffiliated fresh-holdout reproduction. AGI and sustained
second-order RSI are not established; RSI research remains experimental.

[audit]: https://github.com/cainstudio/cain-42-public-evidence/tree/3117cfbe1f860ada8145dec31b6dbc9938506091/second-order-audit-2026-12-29
[parents]: https://github.com/cainstudio/cain-42-public-evidence/tree/3117cfbe1f860ada8145dec31b6dbc9938506091/parent-rule-recheck-2026-12-28
[trials]: https://github.com/cainstudio/cain-42-public-evidence/tree/3117cfbe1f860ada8145dec31b6dbc9938506091/five-generation-trials-2026-12-29
[fixed]: https://github.com/cainstudio/cain-42-public-evidence/tree/3117cfbe1f860ada8145dec31b6dbc9938506091/fixed-or-replaced-improver-2026-12-30
[pilot]: https://github.com/cainstudio/cain-42-public-evidence/tree/3117cfbe1f860ada8145dec31b6dbc9938506091/improver-of-improvers-pilot-2026-12-31
[planned]: https://github.com/cainstudio/cain-42-public-evidence/tree/3117cfbe1f860ada8145dec31b6dbc9938506091/improver-of-improvers-planned-2026-12-31
[rivals]: https://github.com/cainstudio/cain-42-public-evidence/tree/3117cfbe1f860ada8145dec31b6dbc9938506091/strong-rivals-2026-12-29
[scan]: https://github.com/cainstudio/cain-42-public-evidence/tree/3117cfbe1f860ada8145dec31b6dbc9938506091/audits/scan-23
[class-e]: https://github.com/cainstudio/cain-42-public-evidence/tree/3117cfbe1f860ada8145dec31b6dbc9938506091/class-e-qualification
