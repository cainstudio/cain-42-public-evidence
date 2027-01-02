# Three-domain website metadata candidate

Local, unpublished review copy. This package contains URL inventories for
`cainstudio.online`, `mcpgate.online`, and `clawx.click`, plus coverage and
withheld-row counts. It contains no captured response bodies.

The original crawl was bounded. `UNRESOLVED` includes unattempted URLs and failed
retrievals. Rows withheld from these detail ledgers still count in the original
discovery totals. A capture hash identifies previously observed response bytes;
it is not an assertion of publisher identity, copyright ownership, authorization,
current availability, or archive completeness. `APPEARS_FIRST_PARTY` is an
attribution signal only. No response body is approved for redistribution.

Run the package checks offline:

```sh
sha256sum --strict -c SHA256SUMS
python3 -I verify_metadata.py
```

The verifier checks detached hashes, permitted files and metadata fields, and
ledger arithmetic. It cannot verify omitted response bodies or authenticate
publisher claims. Local verification is not independent third-party review.
