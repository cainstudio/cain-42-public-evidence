# Three-domain public portfolio and evidence archive

Coverage: [CAIN Studio](https://cainstudio.online/), [MCPGate](https://mcpgate.online/),
and [ClawX](https://clawx.click/). This is a public evidence inventory and
original documentation, not a mirror, purchase recommendation, or copy of site bodies.

- [Products](CATALOGS/PRODUCT_CATALOG.md) and [services](CATALOGS/SERVICE_CATALOG.md)
- [Platform profiles](CATALOGS/PLATFORM_CATALOG.md) and [relationships](DOCUMENTATION/PLATFORM_ARCHITECTURE.md)
- [Investor overview](INVESTORS/INVESTOR_OVERVIEW.md) and [portfolio status](INVESTORS/PORTFOLIO_STATUS.md)
- [URL accounting](INVENTORY/URL_CLASSIFICATION_REPORT.json) and [disclosure exclusions](INVENTORY/EXCLUSIONS_AND_RESTRICTIONS.md)
- [All 231 reconciled records](CATALOGS/OFFERING_MASTER_REGISTRY.json) and [MCPGate route audit](MCPGATE_SERVICE_ROUTE_AUDIT.md)
- [Evidence index](EVIDENCE/EVIDENCE_INDEX.json), [verification](EVIDENCE/VERIFICATION_REPORT.md), and [final report](REPORTS/DIRECTIVE_6_FINAL_REPORT.md)

From this directory, run `sha256sum --strict -c EVIDENCE/SHA256SUMS`,
`python3 -I verify_archive.py`, and `python3 -B -m unittest -q test_verify_archive`.
