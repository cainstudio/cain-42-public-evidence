# Attack tests
**Genuine outside submissions: 0. Class E: not reached. All submissions in the tests are invented.**

`tests/attacks.py` changes a complete invented package and sends it through the whole pipeline. Each attack names the requirements that must catch it. Many come from the owner of the key, who makes digests, chain and signature anew. `attack_report.json` holds what was expected and found. It is bound to the digest of the code: after any change to the code, X01 blocks until the tests have run again.

**Result:** 89 of 93 caught, 0 of 14 honest variations refused. **These are attacks we thought of ourselves. The share says nothing about attacks we did not think of.**

**Not caught by any program:** ten bad lines left out, plan rewritten, 60 of 70; numbers invented with care, everything consistent; false name with a new key, not registered; chain written in one go afterwards. They stop at UNDER_REVIEW, because people have to confirm the time stamp, the identity and a rerun.

**Honest variations:** as a folder, as a zip file, as a tar file, rows in another order, Windows line ends in the results, 72 lines, as planned, a crash, declared and repeated, program in C, result against us, nothing found, paid, and said so, differences declared in plan and attestation, binary signature file, long program with many files.

Attacks on the review itself: `Reviewers.test_attacks_on_the_review`. Random damage: `Damage.test_random_damage`, 200 packages.
