"""Verify this metadata and original-text portfolio, with no network access."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import re
from urllib.parse import urlsplit

DOMAINS = ("cainstudio.online", "mcpgate.online", "clawx.click")
TYPES = set(("PRODUCT SERVICE PLATFORM APPLICATION FEATURE INTEGRATION DOCUMENTATION API PRICING COMPANY "
             "MARKETING SUPPORT RESOURCE THIRD_PARTY REDIRECT DUPLICATE UNAVAILABLE RESTRICTED NON_CONTENT_ROUTE UNCLASSIFIED").split())
STATE = {"VERIFIED_PUBLIC_PLATFORM_IDENTITY", "UNVERIFIED", "HUMAN_REVIEW_REQUIRED"}
HEX = re.compile(r"[a-f0-9]{64}\Z")
IDENT = re.compile(r"url-[a-f0-9]{64}\Z")
SECRET = re.compile(rb"(?i)-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{25,}|"
                    rb"github_pat_[A-Za-z0-9_]{42,}|(?:AKIA|ASIA)[A-Z0-9]{16}|Bearer\s+[A-Za-z0-9_.-]{24,}|"
                    rb"sk-(?:proj-)?[A-Za-z0-9_-]{25,}|eyJ[\w-]{8,}\.eyJ[\w-]{8,}\.[\w-]{8,}|"
                    rb"(?:mailto:|tel:|file://|/root/|/home/)|[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}")
MARKERS = (b"-----begin ", b"ghp_", b"gho_", b"ghu_", b"ghs_", b"ghr_", b"github_pat_", b"akia", b"asia",
           b"bearer", b"sk-", b"eyj", b"mailto:", b"tel:", b"file://", b"/root/", b"/home/", b"@")
BAD_ROUTE = re.compile(r"(?i)(?:^|[/._-])(?:account|auth|login|signup|session|admin|checkout|private|internal|"
                       r"execute|invoke|rpc|reset|token|secret|password|sandbox|delete|kill|subscribe|purchase|run|"
                       r"sealed|superorganism|ksr[-_]?81r|meta[-_]?v3|rsi[-_]?42|holdout|customers?|profile|employee|"
                       r"staff|bastion|intranet|vpn|passwd|id_rsa|staging)(?:$|[/._-])")
APPROVED_EXCEPTION = "https://mcpgate.online/service/training-sandbox"
FILES = set("""
README.md verify_archive.py test_verify_archive.py
CATALOGS/PRODUCT_CATALOG.md CATALOGS/SERVICE_CATALOG.md CATALOGS/PLATFORM_CATALOG.md
CATALOGS/OFFERING_MASTER_REGISTRY.json
PLATFORMS/CAIN_STUDIO/README.md PLATFORMS/MCPGATE/README.md PLATFORMS/CLAWX/README.md PLATFORMS/CAIN_42/README.md
DOCUMENTATION/COMPANY_OVERVIEW.md DOCUMENTATION/PLATFORM_ARCHITECTURE.md DOCUMENTATION/PUBLIC_CAPABILITIES.md
DOCUMENTATION/PUBLIC_INTEGRATIONS.md DOCUMENTATION/PUBLIC_API_DOCUMENTATION.md
DOCUMENTATION/PRICING_AND_PUBLIC_RATES.md DOCUMENTATION/SUPPORT_AND_ACCESS.md
INVENTORY/MASTER_URL_INVENTORY.jsonl INVENTORY/CAINSTUDIO_URL_INVENTORY.jsonl INVENTORY/MCPGATE_URL_INVENTORY.jsonl
INVENTORY/CLAWX_URL_INVENTORY.jsonl INVENTORY/URL_CLASSIFICATION_REPORT.json INVENTORY/LINKED_HOST_INVENTORY.json
INVENTORY/UNRESOLVED_RECORDS.jsonl INVENTORY/EXCLUSIONS_AND_RESTRICTIONS.md
REGISTRIES/PRODUCT_REGISTRY.json REGISTRIES/SERVICE_REGISTRY.json REGISTRIES/PLATFORM_REGISTRY.json
REGISTRIES/OFFERING_RECONCILIATION.json REGISTRIES/MCPGATE_SERVICE_ROUTE_INVENTORY.json
ASSETS/ASSET_INVENTORY.json ASSETS/ASSET_RIGHTS_REVIEW.md
MCPGATE_SERVICE_CATALOG.md MCPGATE_SERVICE_ROUTE_AUDIT.md
INVESTORS/INVESTOR_OVERVIEW.md INVESTORS/PORTFOLIO_STATUS.md INVESTORS/PUBLIC_OFFERING_SUMMARY.md
EVIDENCE/EVIDENCE_INDEX.json EVIDENCE/VERIFICATION_REPORT.md
CHANGELOGS/THREE_DOMAIN_ARCHIVE_CHANGELOG.md REPORTS/DIRECTIVE_6_FINAL_REPORT.md
""".split())
MANIFEST = "EVIDENCE/SHA256SUMS"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def parse(raw):
    def pairs(entries):
        out = dict(entries)
        require(len(out) == len(entries), "duplicate JSON key")
        return out
    return json.loads(raw, object_pairs_hook=pairs)


def read(root, name):
    return parse((root / name).read_bytes())


def lines(root, name):
    with (root / name).open("rb") as f:
        return [parse(line) for line in f]


def safe_url(url):
    if not isinstance(url, str):
        return False
    try:
        p = urlsplit(url)
    except ValueError:
        return False
    if (p.scheme != "https" or p.netloc not in DOMAINS or p.query or p.fragment or
            not re.fullmatch(r"/[A-Za-z0-9/_.-]{0,160}", p.path) or ".." in p.path.split("/") or
            any(len(part) > 80 for part in p.path.split("/")) or SECRET.search(url.encode())):
        return False
    return url == APPROVED_EXCEPTION or not BAD_ROUTE.search(p.path)


def suspicious(blob):
    folded = blob.lower()
    present = [m for m in MARKERS if m in folded]
    if not present:
        return False
    return any(SECRET.search(line) for line in folded.splitlines() if any(m in line for m in present))


def manifest(root):
    paths = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() or p.is_symlink()}
    require(paths == FILES | {MANIFEST}, "unexpected or missing package file")
    require(all(not p.is_symlink() for p in root.rglob("*")), "package symlink")
    declared = {}
    for line in (root / MANIFEST).read_text().splitlines():
        d, name = line.split("  ", 1)
        pp = PurePosixPath(name)
        require(not pp.is_absolute() and ".." not in pp.parts and str(pp) == name, "manifest path traversal")
        require(name not in declared and name in FILES and HEX.fullmatch(d), "invalid manifest entry")
        declared[name] = d
    require(declared.keys() == FILES, "manifest coverage mismatch")
    for name, digest in declared.items():
        path = root / name
        blob = path.read_bytes()
        require(sha256(blob).hexdigest() == digest, "checksum mismatch")
        if path.suffix != ".py":
            require(not suspicious(blob), "potential disclosure pattern")
        if path.suffix == ".md":
            for link in re.findall(r"\]\(([^()\s]+)\)", blob.decode()):
                if not link.startswith(("https://", "#")):
                    dest = (path.parent / link.partition("#")[0]).resolve()
                    require(dest.is_relative_to(root) and dest.is_file(), "broken internal documentation link")
        if path.suffix == ".json":
            parse(blob)


def validate_inventory(rows, expected_by_domain):
    keys = {"id", "url", "domain", "classification", "previous_classification", "confidence", "publication",
            "observation", "evidence", "canonical_id", "unresolved", "next_action", "exclusion"}
    indexed = {}
    urlset = set()
    for r in rows:
        require(set(r) == keys and IDENT.fullmatch(r["id"]) and r["id"] not in indexed, "duplicate or invalid inventory ID")
        require(r["domain"] in DOMAINS and r["classification"] in TYPES and r["previous_classification"] in TYPES,
                "invalid inventory classification")
        require(r["confidence"] in {"HIGH", "MEDIUM", "LOW"} and bool(r["evidence"]), "missing inventory evidence")
        if r["url"]:
            require(r["publication"] == "PUBLIC_URL" and safe_url(r["url"]) and
                    urlsplit(r["url"]).hostname == r["domain"] and not r["exclusion"], "unsafe or inconsistent public URL")
            require(r["url"] not in urlset, "duplicate disclosed URL")
            urlset.add(r["url"])
        else:
            require(r["publication"] == "REDACTED_RECORD" and bool(r["exclusion"]), "unexplained disclosure exclusion")
        require(r["classification"] != "UNCLASSIFIED" or (bool(r["unresolved"]) and bool(r["next_action"])),
                "unexplained unresolved record")
        indexed[r["id"]] = r
    require(dict(Counter(r["domain"] for r in rows)) == expected_by_domain, "missing inventory records")
    for r in rows:
        target = r["canonical_id"]
        require(target is None or (target != r["id"] and target in indexed and
                                   r["classification"] in {"REDIRECT", "DUPLICATE"}), "broken canonical reference")
    return indexed


def validate_offerings(offers, index, evidence):
    ids = {r["id"]: r for r in offers}
    require(len(ids) == len(offers), "duplicate offering ID")
    require(len(offers) == 231, "missing original catalog record")
    for r in offers:
        require(r["status"] in STATE, "invalid offering status")
        require(r["source_record_ids"] and all(key in index for key in r["source_record_ids"]), "broken offering evidence")
        require(all(code in evidence for code in r["evidence"]), "broken external evidence reference")
        require(set(r["source_urls"]) == {index[k]["url"] for k in r["source_record_ids"] if index[k]["url"]},
                "offering URL differs from projected inventory")
        alias = r["possible_overlap"]
        require(alias is None or (alias != r["id"] and alias in ids and ids[alias]["possible_overlap"] == r["id"]),
                "invalid offering overlap")
    return ids


def verify(root):
    root = root.resolve()
    manifest(root)
    m = read(root, "INVENTORY/URL_CLASSIFICATION_REPORT.json")
    expected = dict(zip(DOMAINS, (16676, 17051, 47714)))
    rows = lines(root, "INVENTORY/MASTER_URL_INVENTORY.jsonl")
    index = validate_inventory(rows, expected)
    for domain, name in zip(DOMAINS, ("CAINSTUDIO", "MCPGATE", "CLAWX")):
        group = [r for r in rows if r["domain"] == domain]
        require(lines(root, f"INVENTORY/{name}_URL_INVENTORY.jsonl") == group, "per-domain inventory mismatch")
        summary = m["domains"][domain]
        require(summary["classifications"] == dict(Counter(r["classification"] for r in group)) and
                summary["redaction_reasons"] == dict(Counter(r["exclusion"] for r in group if r["exclusion"])),
                "classification rollup mismatch")
    unresolved = [r for r in rows if r["classification"] == "UNCLASSIFIED"]
    require(lines(root, "INVENTORY/UNRESOLVED_RECORDS.jsonl") == unresolved, "unresolved ledger mismatch")
    evmap = read(root, "EVIDENCE/EVIDENCE_INDEX.json")
    require(all(safe_url(x) for e in evmap.values() for x in e["public_sources"]), "unsafe source evidence")
    offers = read(root, "CATALOGS/OFFERING_MASTER_REGISTRY.json")
    ids = validate_offerings(offers, index, evmap)
    require(read(root, "REGISTRIES/OFFERING_RECONCILIATION.json") == offers, "reconciliation differs")
    platforms = read(root, "REGISTRIES/PLATFORM_REGISTRY.json")
    require(len(platforms) == 4 and {p["original_review_id"] for p in platforms} ==
            {r["id"] for r in offers if r["status"] == "VERIFIED_PUBLIC_PLATFORM_IDENTITY"}, "platform registry differs")
    for p in platforms:
        require(p["document"] in FILES and (root / p["document"]).is_file() and p["evidence"] in evmap and
                bool(p["sources"]) and all(safe_url(u) for u in p["sources"]), "invalid platform evidence")
    for reg in ("PRODUCT", "SERVICE"):
        require(read(root, f"REGISTRIES/{reg}_REGISTRY.json") == [], "unsupported standalone offering")
    routes = read(root, "REGISTRIES/MCPGATE_SERVICE_ROUTE_INVENTORY.json")
    require(len(routes) == len({r["route_id"] for r in routes}) == 105, "missing or duplicate service route")
    require(sum(r["rate"] is not None for r in routes) == 11, "named rate count mismatch")
    for r in routes:
        require(r["review_id"] in ids and r["url_record_id"] in index and r["url"] == index[r["url_record_id"]]["url"] and
                all(k in evmap for k in r["evidence"]), "broken service evidence")
        require(r["DOCUMENTATION_STATUS"] == "PUBLIC_DETAIL_PARSED" and r["OPERATIONAL_ACCESS_STATUS"] == "UNVERIFIED"
                and r["COMMERCIAL_AVAILABILITY_STATUS"] == "UNVERIFIED", "unsupported service availability claim")
        if r["rate"] is not None:
            p = r["rate"]
            require(p["currency"] == "USD" and p["unit"] == "1000 calls" and p["amount"] >= 0 and
                    p["source"] == "https://mcpgate.online/pricing", "invalid service rate")
    hosts = read(root, "INVENTORY/LINKED_HOST_INVENTORY.json")
    require(len(hosts) == len({r["hostname"] for r in hosts}) == 12 and all(r["scope_decision"] for r in hosts), "missing host decision")
    assets = read(root, "ASSETS/ASSET_INVENTORY.json")
    require(len(assets) == 146 and all(not a["redistribution_permission"] and
            a["ownership"] in {"UNKNOWN_OWNERSHIP", "RESTRICTED"} and (not a["url"] or safe_url(a["url"])) for a in assets),
            "restricted asset inclusion")
    return {"status": "PASS", "records": len(rows), "unresolved": len(unresolved), "offers": len(offers),
            "routes": len(routes), "platforms": len(platforms), "assets_redistributed": 0,
            "urls_disclosed": sum(r["url"] is not None for r in rows),
            "manifest_sha256": sha256((root / MANIFEST).read_bytes()).hexdigest()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    try:
        print(json.dumps(verify(parser.parse_args().root), sort_keys=True))
    except (ValueError, KeyError, TypeError, OSError) as ex:
        raise SystemExit(f"FAIL: {ex}") from None
