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
