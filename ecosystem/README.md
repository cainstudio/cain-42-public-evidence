# CAIN-42 ecosystem and public evidence

CAIN-42 is an AGI research and development platform by FIRME AI CORPORATION. [CAIN Studio](https://cainstudio.online/) is the hosted surface, [MCPGate](https://mcpgate.online/) documents self-hosted enforcement and related tools, and [ClawX](https://clawx.click/evidence/) publishes evidence and offline verification material. The [public ClawX repository](https://github.com/cainstudio/clawx) is a local registry prototype, not the implementation of every service on the website.

## Evidence archive

| Source | Archived original | Other original records |
| --- | --- | --- |
| CAIN Studio | [Public research text](originals/cainstudio/research-record.txt) | [AGI evidence index](https://cainstudio.online/agi-evidence-index.html), [RSI evidence index](https://cainstudio.online/rsi-evidence-index.html) |
| MCPGate | [AGI/RSI portal data](originals/mcpgate/agi-rsi-portal.json) | [Explore](https://mcpgate.online/explore), [documentation](https://mcpgate.online/docs) |
| ClawX | [Evidence catalog](originals/clawx/evidence-catalog.json), [claim and evidence index](originals/clawx/cain42-evidence-index.json) | [Live evidence registry](https://clawx.click/evidence/) |

[Evidence index](EVIDENCE_INDEX.json) covers the 1,212 published catalog rows and links discovered in CAIN Studio's evidence indexes. [Archive provenance](ARCHIVE_PROVENANCE.json) records the exact originals copied and the disposition of sampled study files. **Indexed does not mean mirrored, downloadable, verified, or independently replicated.** The catalog reports over 45,000 files; full bundle payloads are not included in this deposit. Original website snapshots retain source wording and dates, including claims or status descriptions that may since have changed. The archive does not endorse them as current. The catalog reports its own pin-check counts; copying the index does not verify every referenced file or signature.

[Manifest checks](MANIFEST_CHECKS.json) record a separate local Ed25519 check against embedded publisher keys and a digest-tree calculation for the archived manifests. Neither authenticates the publisher independently, reruns the experiments, nor validates all the underlying bundle files.

The [D016–D021 release](../research/d016-d021/README.md) remains canonical for that series. It publishes rejected interventions and failed advancement gates alongside the narrow development gains. The [2027 research roadmap](../research/d016-d021/RSI_RESEARCH_ROADMAP_2027.md) states what would be needed to advance. The [external review ledger](https://github.com/cainstudio/cain-42-external-review-ledger) separates external review and frozen-engine reproduction from independent scientific replication.

**AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. LEVEL E: NOT ESTABLISHED.** The owner-commissioned Grokbot Scan 23 passed 7/7 on its narrowed public-evidence scope; it was not security or release certification, did not test private engines, and was not scientific replication. The local evidence record includes one verified signed external Class D frozen-engine reproduction of KSR-81R, not a Class E replication. Class E remains open. A historical index reporting no live reproduction is not the current reconciled record.

## Product navigation and measurement

| Area | Canonical public starting point | Evidence boundary |
| --- | --- | --- |
| Hosted development | [CAIN Studio docs](https://cainstudio.online/docs), [MCPGate quickstart documentation](https://mcpgate.online/docs/quickstart) | Documentation and page availability are not hosted operation or production readiness. |
| APIs and SDKs | [Python documentation](https://mcpgate.online/docs/sdk-python), [TypeScript documentation](https://mcpgate.online/docs/sdk-typescript), [API and developer docs](https://mcpgate.online/docs) | SDK documentation exists; package installation, published versions, and end-to-end behavior were not established by this inventory. |
| Authorization and architecture | [MCPGate](https://mcpgate.online/products/mcpgate), [CAIN-42 architecture documents](https://github.com/cainstudio/cain-42-architecture-docs) | Public documentation is not publication of proprietary enforcement source or proof of deployment conformance. |
| Evidence and provenance | [ClawX](https://github.com/cainstudio/clawx), [PROOFLOOP open core](https://github.com/cainstudio/cain42-proofloop) | Reproducible local scope is not a production-trust claim. |
| Evaluation | [FALSEWORK open core](https://github.com/cainstudio/cain42-falsework), [published FALSEWORK live evaluation](https://github.com/cainstudio/cain-42-falsework-live-eval), [KEYSTONE research evidence](https://github.com/cainstudio/cain-42-study-ksr2-keystone-supreme-rsi-evolution) | Preserve FALSEWORK misses and separate KEYSTONE research evidence from a product certification or publicly available engine. |
| Agentic-75 | [Per-SKU delivery evidence](https://github.com/cainstudio/cain-42-agentic-75), [frozen historical sweep](https://github.com/cainstudio/cain-42-agentic-75-live-sweep/tree/d7e052f2740ad777f0c7f9af92b8dd77db2db19d) | 75 product IDs; 259/259 recorded verdicts agreed with publisher-authored expectations on 2026-12-04. All recorded trial receipts were unsigned. This is limited historical live verification, not independent rule validation, current availability, or proof of customer delivery. |
| Research and benchmarks | [Public RSI](https://github.com/cainstudio/cain42-rsi), [synthesis benchmarks](https://github.com/cainstudio/cain42-synth-playground), [D016–D021 evidence](../research/d016-d021/README.md) | Local, scoped experiments; no claimed independent evaluation of D016–D021. |

[Product and service inventory](PRODUCTS.json) reconciles the **100** primary sellable offer IDs, including **75** Agentic-75 IDs and the separately listed PROOFLOOP offer, alongside **105** listed service IDs and **18** separate annual catalog IDs. These are counts within named catalogs. The annual catalog and services are not summed into a claimed unique ecosystem total, and pricing/availability assertions were not exercised. [Discovery metadata](DISCOVERY.json) records input URLs, content hashes and the crawl checkpoint; discovery coverage is not a product count.

## Reproduce and report gaps

```sh
git clone https://github.com/cainstudio/cain-42-public-evidence.git
cd cain-42-public-evidence/ecosystem
sha256sum --strict -c SHA256SUMS
python3 verify_ecosystem.py
```

The checker verifies the catalog/offer linkage, Agentic-75 aggregate counts, and mirrored study SHA-256s. It is not a live client, does not send input to product endpoints and does not execute bundled verifiers. To re-score the original historical Agentic-75 record, follow the [pinned repository's offline instructions](https://github.com/cainstudio/cain-42-agentic-75-live-sweep/tree/d7e052f2740ad777f0c7f9af92b8dd77db2db19d). Publish corrections as new records rather than silently editing original material.

Use [ClawX's security disclosure instructions](https://github.com/cainstudio/clawx/blob/main/SECURITY.md) for that project and the [MCPGate disclosure contact](https://mcpgate.online/.well-known/security.txt) for its site. Do not post credentials, customer data or vulnerability details in a public issue.
