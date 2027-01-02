# PR #126 rights and disclosure review

**Disposition: No confirmed secret or unauthorized asset found in the pinned PR #126 package. This is a bounded disclosure review, not a security or rights certification.**

The scope is the 42 manifest entries, the detached manifest and the two-line repository README addition. The audit enumerated the exact PR file delta, checked package file types and hashes, checked the per-record disclosure fields, and scanned UTF-8 bytes for structured credentials and private keys, secret/session assignments, contact-like and infrastructure-like patterns, and common indicators of embedded response bodies or media. Match counts, not values, appear in the [recount](PR_126_RECONCILIATION.json).

| Review | Result and limit |
|---|---|
| Credentials, tokens, cookies, session data | No structured credential, private-key or secret-assignment pattern matched. The test verifier contains a synthetic contact-like URL fixture; it is not a confirmed credential or customer record. |
| Private infrastructure/customer information | The infrastructure-like matches are literals in the old verifier's denial rules. No confirmed disclosure identified. Unlimited free-text detection, identities and unpublished infrastructure cannot be ruled out by pattern matching. |
| Restricted research/engines | No private-engine payload, withheld corpus or sealed raw capture was observed in the scoped file deltas. Public references, labels and digests are not equivalent to redistributing private content. |
| Raw response bodies, screenshots, downloadable assets | No captured body or binary asset was present within the manifest scope. The 146 asset entries are 54 link-only and 92 redacted, with no redistribution permission recorded. Linking discloses a location, not ownership or a redistribution license. |
| Excluded captures | Five capture rows preserve exclusion reasons without the captured body or exact URL. No attempt was made to retrieve them. Their original contents, authorization and screening cannot be independently re-established from public metadata. |
| Redactions | Every redacted master row omits the exact URL and canonical target and carries a reason. The identifiers and digest relationships are metadata, not a promise of anonymity. This audit did not try to recover withheld addresses. |

No suspected credential was tested. No private system was accessed. The new deposit contains audit text, record identifiers, permitted source links, field-level observations, pricing-rate metadata, digests and audit code. It does not redistribute website HTML, purchase destinations, release binaries, private source, screenshots or assets. For any future redistribution, obtain asset-specific written permission or independently verified license before expanding the scope.
