# Public offering unresolved register

The [registry](PUBLIC_OFFERING_REGISTRY.json) is the authoritative per-ID disposition: **122 original records** have unresolved verification (`111 PARTIALLY_VERIFIED`, `11 HUMAN_REVIEW_REQUIRED`), even when their first-party listing is reachable. Each has an evidence locator and an open question. The [human review register](HUMAN_REVIEW_REGISTER.json) adds the original reason, recovered evidence, a precise decision and an explicit exclusion from verified claims. Do not equate any lack of evidence here with nonexistence.

| Severity | Open scope | Evidence or decision needed to close |
|---|---|---|
| Moderate | D10-A01: predecessor `training-sandbox` route catalog linkage and validator blind spot | The new reconciliation supplies an exact public receipt. This is an additive correction; the predecessor's maintainer must separately accept or supersede the old linkage. |
| High confidence limitation | 74,741 redacted addresses, the sealed discovery inputs, 110 duplicate-labeled rows without disclosed targets, 9 exact URLs present only in PR #125, and observations missing dates/status | An authorized reviewer would need the original receipts and URL normalization/deduplication mappings under appropriate disclosure controls. No attempt was made to reverse or infer withheld addresses. |
| Moderate | 72 Agentic-75, 21 storefront and 18 forward entries | Publish stable feature/offer IDs, supported access and limitation statements, exact deliverable scope, and public versioned terms or a lawfully reviewable fulfillment receipt. Match by ID, not naming similarity. |
| Moderate | Three proposed alias pairs across the storefront and Agentic-75 | Obtain shared SKU/deliverable documentation or explicit separate terms; formal identity decisions must remain visible for both IDs. |
| Moderate | Context, Eval, Trust Fabric, Academy, and original PROOFLOOP boundary | Product-owner or public documented decisions on scope: feature vs standalone deliverable, active access/enrollment, and open-core vs hosted vs paid delivery. A public page alone does not close these decisions. |
| Moderate | 105 MCPGate docs and the three platform identities; public runtime unverified | Public deployment identifiers, supported access rules, and authorized reproducible operation or independently reviewable receipts; do not invoke paid or authenticated endpoints as part of this directive. |
| Moderate | 11 named rates; 118 other records with advertised amounts; 223 advertised availability signals | Effective versioned commercial terms, currency, billing scope, entitlement, a publicly verifiable engagement/purchase path and fulfillment evidence. Rate references are not proof of limits or allowances. |
| Moderate | 146 asset references; no approval to redistribute; five flagged captures excluded | Asserted rights are not sufficient: obtain specific documentary rights clearance and segregated security review before considering redistribution. |
| Informational | Four Agentic-75 detail URLs not repeated or fetched beyond listing/repository metadata; omitted sources in 19 original source references | Get narrowly scoped and permitted evidence if a claim requires it. Public catalog/repository metadata does not substitute for omitted evidence. |
| Informational | Public developer docs were reachable; `/docs/ecosystem` returned HTTP 404; `/evidence` on ClawX returned an unfollowed 301 | Publish or confirm canonical replacements; these observations do not make a whole platform unavailable. |
| Scientific boundary | Class E independent external scientific replication remains open | A genuinely unaffiliated reimplementation and fresh holdout evidence. The offering audit is not a scientific experiment. |

## Evidence method and verification

The website probes ran between **10:19:46Z and 10:22:56Z** on 2027-01-02: **189** anonymous HTTPS GETs to explicitly selected documentation pages, homepages and read-only catalogs, with no automatic redirects or cookies; **187** returned HTTP 200, one 404, and one 301. Parsing was limited to HTML identity/title signals, structured catalog identifiers, advertised-field presence and published metered rate values. The package does not contain response bodies, purchase-link values or checkout destinations. A separate public release download verified availability of the open-core artifact without installing it. Browser JS and live customer behavior were not tested.

Agentic-75 IDs were matched to the publisher's pinned `PRODUCT_REPOS.json` and all 75 linked public repositories returned HTTP 200 to anonymous HEAD. Those pointers and the public owner-repository metadata search are Tier 2, not operation or coverage evidence. The 99 storefront/Agentic rows were matched by exact listing ID and all 18 forward entries by SKU. First-party public pages are Tier 1 for what is publicly documented, not for whether the publisher's advertised capabilities work. No Tier 3 fulfillment or deployment corroboration was established.

From this directory:

```sh
python3 -IB verify_public_offering_registry.py
python3 -B -m unittest -v test_verify_public_offering_registry
```

Pass `--expected-manifest SHA256` to compare against the detached digest in the publication PR. Pass `--baseline /path/to/fresh/clone` after fetching `refs/pull/126/head` into that clone to additionally verify the original catalog projection directly against the pinned Git object. The offline checks do not prove that web content is still present or substantiate any unaudited claims.
