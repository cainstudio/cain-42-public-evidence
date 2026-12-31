# Readiness audit
| | Criterion | Met | Evidence |
|---|---|---|---|
| A | whole architecture implemented | yes | `classe/`, `qualify.py` |
| B | every component has tests | yes | 39 of 39 |
| C | tampering fixtures found | yes | attacks "evidence": all caught |
| D | declarations and corroboration kept apart | yes | `Reviewers`: levels I1, I2, I3 |
| E | statistics recalculated from raw rows | yes | S04, `Compatible` |
| F | decision fails closed | yes | 216 single gaps, all blocked |
| G | demonstration runs | yes | `demo.py` |
| H | works offline in a clean place | yes | below |
| I | kit unchanged | yes | `D201_BASELINE.txt` |
| J | boundaries and risks documented | yes | threat model, 13 risks |
| K | all documents present | yes | 15 |
| L | manifest written and checked | yes | `SHA256SUMS`, checked with sha256sum |
| M | no hidden critical defects | yes, as far as we know | 0 skipped tests; open risks are listed |

## Clean place
```
== Python 3.8, no network, commit 9add840
Ancestry: Ran 1 test OK|exit 0
attacks: OSError: [Errno 101] Network is unreachable|89 of 93 attacks caught; 0 of 14 honest packages refused|attack report: same bytes as committed|exit 0
Compatible: Ran 6 tests OK|exit 0
Damage: Ran 3 tests OK|exit 0
Decision: Ran 6 tests OK|exit 0
demo: as expected|demo reports: same bytes as committed|15 documents fit|ok      Python 3.8.20|ok      specification is the frozen one|ok      protocol is the frozen one|ok      study rows present|ok      signature test|ok      at
Execute: Ran 4 tests OK|exit 0
Reviewers: Ran 1 test OK|exit 0
Signatures: Ran 3 tests OK|exit 0
Statistics: Ran 6 tests OK|exit 0
Whole: Ran 9 tests OK|exit 0
== Python 3.14, no network, commit 9add840
Ancestry: Ran 1 test OK|exit 0
attacks: OSError: [Errno 101] Network is unreachable|89 of 93 attacks caught; 0 of 14 honest packages refused|attack report: same bytes as committed|exit 0
Compatible: Ran 6 tests OK|exit 0
Damage: Ran 3 tests OK|exit 0
Decision: Ran 6 tests OK|exit 0
demo: as expected|demo reports: same bytes as committed|15 documents fit|ok      Python 3.14.11|ok      specification is the frozen one|ok      protocol is the frozen one|ok      study rows present|ok      signature test|ok      a
Execute: Ran 4 tests OK|exit 0
Reviewers: Ran 1 test OK|exit 0
Signatures: Ran 3 tests OK|exit 0
Statistics: Ran 6 tests OK|exit 0
Whole: Ran 9 tests OK|exit 0
```

## Verdicts
**A. Infrastructure: COMPLETE** as software, by the criteria above, checked by its author only.

**B. Readiness for Class E: CONDITIONALLY READY.** A package can be handed in and checked today. **It cannot be qualified yet.** What is missing:
1. Three reviewers outside CAIN.
2. A trust store that CAIN does not control alone.
3. An outside review of this program.
4. The machines and keys of the original team in the registry.

| Count | |
|---|---|
| genuine outside submissions | 0 |
| independently corroborated researchers | 0 |
| independently verified replications | 0 |
| failed submissions | 0 |
| pending reviews | 0 |
| open blockers | 4, above |
| Class E designations | **none** |
