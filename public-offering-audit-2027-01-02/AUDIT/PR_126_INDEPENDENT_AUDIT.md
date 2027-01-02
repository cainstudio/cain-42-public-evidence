# PR #126 independent retrieval and archive audit

**Verdict: `PASS_WITH_LIMITATIONS` for the published projection. A route-to-offering lineage correction is required.** All headline counts reconcile and the package bytes match; the predecessor verifier accepts an unrelated but existing offering association. This is a fresh GitHub retrieval and separately implemented recount, commissioned by the owner through this directive, not organizationally independent certification. No upstream capture workspace, private engine, or sealed predecessor data was used.

## Retrieval and scope

Source: [cainstudio/cain-42-public-evidence PR #126](https://github.com/cainstudio/cain-42-public-evidence/pull/126). Observed 2027-01-02 UTC, starting at **10:05:31Z**. Environment: Linux x86_64, Git 2.53.0, GitHub CLI 2.46.0, Python 3.14.4. The independent GitHub clone completed at **10:05:34Z**. The baseline was checked out detached; the delivery branch starts from unmodified `main`, not either predecessor PR.

```sh
GIT_TERMINAL_PROMPT=0 git -c credential.helper= clone --no-checkout --no-tags \
  https://github.com/cainstudio/cain-42-public-evidence.git baseline
cd baseline
GIT_TERMINAL_PROMPT=0 git -c credential.helper= fetch --no-tags origin \
  refs/pull/126/head:refs/audit/pr126 refs/pull/125/head:refs/audit/pr125
git rev-parse refs/audit/pr126 refs/audit/pr125 origin/main
git merge-base origin/main refs/audit/pr126
git rev-list --left-right --count origin/main...refs/audit/pr126
git rev-list --left-right --count origin/main...refs/audit/pr125
git -c core.hooksPath=/dev/null switch --detach refs/audit/pr126
sha256sum three-domain-portfolio/EVIDENCE/SHA256SUMS
(cd three-domain-portfolio && sha256sum --strict -c EVIDENCE/SHA256SUMS && python3 -IB verify_archive.py)
```

Git output, in command order:

```text
ad0c5e36375b28b56baf34659e9e722239cf0df8
2b871ba505758c8e9100084101ac8993a1bab5b6
7159e3b3aed7140f7015fc4cbcbe6a47555f5914
7159e3b3aed7140f7015fc4cbcbe6a47555f5914
0  2
0  1
HEAD is now at ad0c5e3 Record public archive delivery and verification receipt
612883607c96fa3fad12f716aeb9a78c5cf519ea7719bf11efda3652b0ed9abc  three-domain-portfolio/EVIDENCE/SHA256SUMS
```

At baseline, `gh pr view 125` and `gh pr view 126` (each against `cainstudio/cain-42-public-evidence`, with `--json url,state,mergedAt,headRefName,headRefOid,baseRefName`) returned `OPEN`, `mergedAt: null`, and base `main`. PR #125 head was `archive/three-domain-metadata-deposit-2027-01-01`; PR #126 head was `archive/three-domain-complete-public-portfolio-2027-01-01`. `gh api repos/cainstudio/cain-42-public-evidence/branches/main --jq '.commit.sha'` returned the `main` SHA above. Only the new topic branch and PR are authorized write targets.

All **42/42** archive manifest entries returned `OK`. The manifest and the repository-root README are not self-covered entries: the manifest was checked against the detached hash above, and the sole change outside the package was a two-line root README link inspected in the exact Git diff. The reviewed predecessor verifier returned:

```json
{"assets_redistributed": 0, "manifest_sha256": "612883607c96fa3fad12f716aeb9a78c5cf519ea7719bf11efda3652b0ed9abc", "offers": 231, "platforms": 4, "records": 81441, "routes": 105, "status": "PASS", "unresolved": 9684, "urls_disclosed": 6700}
```

From the new package, run `python3 -IB AUDIT/reconcile_pr126.py /path/to/baseline` and `python3 -B AUDIT/test_pr126_mutations.py /path/to/baseline` to reproduce the [independent recount](PR_126_RECONCILIATION.json) and [mutation results](PR_126_MUTATION_RESULTS.json). Both read the pinned Git material; mutation tests use a temporary copy and assert the verifier's exit code and exact diagnostic. Semantic tests recompute the mutated file's manifest entry to ensure a field check, not just a checksum mismatch, rejects the change.

## Independent accounting

| Domain | Original records represented | Classified | Unresolved | Exact URLs | Redacted | Duplicate classification | Flagged captures excluded | Missing observation date or HTTP status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| cainstudio.online | 16,676 | 13,711 | 2,965 | 3,171 | 13,505 | 2 | 2 | 16,621 |
| mcpgate.online | 17,051 | 13,948 | 3,103 | 629 | 16,422 | 90 | 3 | 16,996 |
| clawx.click | 47,714 | 44,098 | 3,616 | 2,900 | 44,814 | 21 | 0 | 47,677 |
| **Total** | **81,441** | **71,757** | **9,684** | **6,700** | **74,741** | **113** | **5** | **81,294** |

- No per-domain rollup discrepancy: `71,757 + 9,684 = 81,441` and `6,700 + 74,741 = 81,441`. Master, domain projections, unresolved ledger, reason/confidence totals and published exact URL counts agree. Prior classification columns show 13 `UNCLASSIFIED` to `UNAVAILABLE` and one to `DOCUMENTATION`, all on `cainstudio.online`. The older 71,743/9,698 baseline is not the final total.
- All disclosed URLs have the expected HTTPS host, allowed public path shape and matching published URL ID; zero duplicate exact URLs or duplicate inventory IDs. The 13 explicit canonical edges are terminal, refer to disclosed rows and originate at redirect/duplicate rows. Of 113 duplicate-labeled rows, three have a disclosed canonical target; the other 110 cannot be independently re-deduplicated from this archive. Path case, slash conventions, discovery rules, previous redirects and identity of redacted originals cannot be inferred beyond the published projection.
- All 74,741 redactions have reasons. Five are specifically flagged security captures; other withholding categories are broken down in the recount. Of 81,294 rows without a date or status, 1,445 lack an HTTP status. Missing timestamps are not invented. PR #125 shares 6,585 exact URLs with PR #126; nine PR #125 exact URLs are not in PR #126's exact set, and 115 PR #126 exact URLs are not in PR #125's exact set. The nine absences do not establish removal from the redacted inventory. PR #125's counts are for a different bounded deposit.
- Predecessor totals reproduce 231 catalog entries (4 identity-verified, 216 unverified, 11 human review), 105 MCPGate route rows, 11 rate observations and zero verified standalone products/services in that predecessor. Zero of 146 asset entries has permission recorded. These are counts of the archival dispositions, not a finding that the operator never offered products or services.

## Negative tests and finding

Ten hostile-to-integrity fixture changes were rejected: changed record bytes, changed manifest hash, missing file, unexpected file, duplicate record, wrong domain, malformed URL, missing redaction reason, nonexistent evidence reference and incorrect inventory count.

**D10-A01 — Moderate, confirmed route lineage defect.** `training-sandbox` has a valid published route URL record; `surface-training-sandbox` cites only the shared storefront listing, not the route URL record. The original validator checks the route ID, inventory record and catalog ID separately without requiring the expected association. The extra mutation changing a route to an unrelated existing catalog ID returned exit **0** after its checksum was updated. The [new route reconciliation](../MCPGATE_ROUTE_AND_RATE_RECONCILIATION.json) preserves the old lineage and independently cites the public detail page; the new verifier rejects that association error. No predecessor file was changed.

The [rights and security review](PR_126_SECURITY_AND_RIGHTS_REVIEW.md) found no confirmed exposure in this deposit. This verdict does not certify captures, site coverage, rights, operational behavior, commercial availability or research results. Raw inputs, omitted bodies and withheld materials remain outside this audit.
