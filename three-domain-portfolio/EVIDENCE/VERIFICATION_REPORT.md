# Offline verification and scope

From the repository checkout:

```sh
cd three-domain-portfolio
sha256sum --strict -c EVIDENCE/SHA256SUMS
python3 -I verify_archive.py
python3 -B -m unittest -q test_verify_archive
sha256sum EVIDENCE/SHA256SUMS
```

The checks validate exact bytes and the file allowlist; projected inventory
accounting and unresolved dispositions; canonical, registry and evidence
references; named rate counts; asset exclusion; internal document links;
and disclosure patterns. A separate local comparison joins the projection
to the preserved private baseline and checks known excluded values without
emitting them. Public users cannot reconstruct redacted addresses, re-hash
omitted source bodies, or authenticate claims from a checksum alone.

The pull request records clean-clone and baseline CI results. Integrity is
not proof of website completeness, commercial delivery, rights clearance
for omitted materials, or scientific validity.

## Recorded release checks

The initial package manifest SHA-256 was `7a605587315e5c0f88ee9d6cb51fe8b8b05086a06e3d69e49068ab60b3d0a251`. A full clean local clone passed the archive verifier, all seven baseline workflow commands, ten archive mutation tests, ten Directive 5 negative tests and ten original archive tests. A fresh GitHub clone then reproduced the same package verifier result and passed the ten archive mutation tests. The current receipt tip and its new checksum are recorded in the PR.
