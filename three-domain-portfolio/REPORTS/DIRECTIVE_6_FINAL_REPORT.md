# Directive 6: three-domain public portfolio and evidence archive

**PUBLISHED WITH EXPLICIT UNRESOLVED RECORDS — ALL ELIGIBLE MATERIAL IS PUBLISHED, BUT SOME OFFERING IDENTITIES, AVAILABILITY, OR CLASSIFICATIONS REMAIN UNVERIFIED.**

## Preserved and reproduced baseline

The sealed Directive 5 review reproduced 81,441 in-domain URL records:
71,743 classified, including 52,536 resolved from its predecessor, and
9,698 unresolved. It also reproduced 231 original offering records
(4 platform identities, 216 unverified, 11 human-review), 105 parsed
public service detail pages, no verified standalone product or service,
and no redistributable assets. Original evidence and the separate metadata
deposit in [PR #125](https://github.com/cainstudio/cain-42-public-evidence/pull/125) were preserved without modification.

## Final URL accounting

| Domain | Total | Classified | Unresolved | Exact URLs | Redacted |
| --- | ---: | ---: | ---: | ---: | ---: |
| `cainstudio.online` | 16,676 | 13,711 | 2,965 | 3,171 | 13,505 |
| `clawx.click` | 47,714 | 44,098 | 3,616 | 2,900 | 44,814 |
| `mcpgate.online` | 17,051 | 13,948 | 3,103 | 629 | 16,422 |

All **81,441** baseline records are represented, with **6,700**
screened exact URLs and **74,741** redacted identifiers.
There are **71,757 classified and 9,684 unresolved**.
The previously unresolved cohort was reviewed by family and prioritized by
available evidence. 148 targeted read-only observations across the three
domains include 94 HTML parses, redirect and status receipts, and
analysis of static metadata. Not every outstanding URL received a new
request. No rendered browser behavior was verified. Unresolved rows retain
individual reasons and next actions in the [unresolved ledger](../INVENTORY/UNRESOLVED_RECORDS.jsonl).
Full counts by domain and classification are available in the
[classification report](../INVENTORY/URL_CLASSIFICATION_REPORT.json).

## Offerings and public service evidence

- [CAIN-42](../PLATFORMS/CAIN_42/README.md) — public identity verified, `EXPERIMENTAL` for documented access scope.
- [CAIN Studio](../PLATFORMS/CAIN_STUDIO/README.md) — public identity verified, `AVAILABLE` for documented access scope.
- [ClawX Evidence Registry](../PLATFORMS/CLAWX/README.md) — public identity verified, `AVAILABLE` for documented access scope.
- [MCPGate](../PLATFORMS/MCPGATE/README.md) — public identity verified, `UNVERIFIED` for documented access scope.

All 231 original IDs and dispositions are in the
[offering registry](../CATALOGS/OFFERING_MASTER_REGISTRY.json). The
216 unverified and 11 human-review decisions remain visible, including
overlaps and missing evidence. Verified standalone products: **0**.
Verified standalone services: **0**. All 105 MCPGate route
observations are in the [audit](../MCPGATE_SERVICE_ROUTE_AUDIT.md), and eleven
named rates remain separate from runtime, commercial access, terms and delivery.
No form, sign-in, purchase or example was executed.

## Rights and security

All 146 asset references have rights decisions; permission
established and assets redistributed: **0**. Exact URL disclosure is
separate from accounting and offering verification.

- `EXACT_URL_NOT_IN_DISCLOSURE_ALLOWLIST`: 21,333 redacted URL records.
- `PRESERVED_SECURITY_EXCLUSION`: 5 redacted URL records.
- `PRIOR_DISCLOSURE_WITHHOLDING`: 68 redacted URL records.
- `RESEARCH_PATH_NOT_CLEARED`: 48,461 redacted URL records.
- `RESTRICTED_OR_SENSITIVE_ROUTE`: 4,874 redacted URL records.

No raw website response body, checkout URL, private corpus, private engine,
or third-party asset is included. Prior flagged artifacts remain excluded.
The inventory includes no address, path or private evidence hash for
redacted URL rows. Supporting sources for published claims are indexed
under [evidence](../EVIDENCE/EVIDENCE_INDEX.json).

## Verification and publication

Repository: `cainstudio/cain-42-public-evidence`; base `7159e3b3aed7140f7015fc4cbcbe6a47555f5914`.
Branch: `archive/three-domain-complete-public-portfolio-2027-01-01`.
Initial published package commit: `bfe98638cf491c301807c590cc374c654119f647`. [Publication PR](https://github.com/cainstudio/cain-42-public-evidence/pull/126) records the current head and manifest digest. This report is a later additive receipt on the same branch; a file cannot embed its own commit or manifest checksum.

The initial package manifest SHA-256 was `7a605587315e5c0f88ee9d6cb51fe8b8b05086a06e3d69e49068ab60b3d0a251`. A full clean local clone passed the archive verifier, all seven baseline workflow commands, ten archive mutation tests, ten Directive 5 negative tests and ten original archive tests. A fresh GitHub clone then reproduced the same package verifier result and passed the ten archive mutation tests. The current receipt tip and its new checksum are recorded in the PR.

[Verification procedure and scope](../EVIDENCE/VERIFICATION_REPORT.md)
and [detached checksums](../EVIDENCE/SHA256SUMS). The PR records exact
verification results and the detached manifest SHA-256. No merge is authorized.
