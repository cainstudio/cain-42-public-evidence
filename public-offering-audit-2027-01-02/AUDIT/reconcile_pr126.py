"""Recount the published PR without importing its verifier."""

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import urlsplit


PR126 = "ad0c5e36375b28b56baf34659e9e722239cf0df8"
PR125 = "2b871ba505758c8e9100084101ac8993a1bab5b6"
MANIFEST = "612883607c96fa3fad12f716aeb9a78c5cf519ea7719bf11efda3652b0ed9abc"
DOMAINS = {"cainstudio.online": "CAINSTUDIO", "mcpgate.online": "MCPGATE", "clawx.click": "CLAWX"}


def json_file(path):
    return json.loads(path.read_bytes())


def ledger(path):
    return [json.loads(line) for line in path.read_bytes().splitlines()]


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def require(condition, message):
    if not condition:
        raise ValueError(message)


def published_url(url, domain):
    parts = urlsplit(url)
    return (
        parts.scheme == "https" and parts.netloc == domain
        and re.fullmatch(r"/[A-Za-z0-9/_.-]{0,160}", parts.path)
        and not parts.query and not parts.fragment and parts.geturl() == url
        and not {".", ".."}.intersection(parts.path.split("/"))
        and "//" not in parts.path
        and all(len(segment) <= 80 for segment in parts.path.split("/"))
    )


SIGNALS = {
    "structured_token_or_private_key": rb"(?i)(?:-----BEGIN [A-Z ]*PRIVATE KEY-----|"
        rb"\b(?:gh[pousr]_[A-Za-z0-9]{25,}|github_pat_[A-Za-z0-9_]{40,}|"
        rb"xox[baprs]-[A-Za-z0-9-]{15,}|(?:AKIA|ASIA)[A-Z0-9]{16}|"
        rb"sk-(?:proj-)?[A-Za-z0-9_-]{25,}|AIza[A-Za-z0-9_-]{35}|"
        rb"eyJ[A-Za-z0-9_-]{8,}\.eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,})\b)",
    "possible_secret_assignment": rb"""(?i)(?:api[_-]?key|password|access[_-]?token|client[_-]?secret|"""
        rb"""authorization|set-cookie|session[_-]?id)["']?\s*[:=]\s*["']?[A-Za-z0-9_./+-]{16,}""",
    "contact_like": rb"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b",
    "infrastructure_like": rb"(?i)(?:\b(?:10|127|192\.168|172\.(?:1[6-9]|2\d|3[01]))(?:\.\d{1,3}){2,3}\b|"
        rb"(?:/root/|/home/|file://|\.internal(?:[/:\" ]|$)|\.local(?:[/:\" ]|$)))",
    "body_or_asset_like": rb"(?i)(?:<!doctype\s+html|<html[\s>]|data:(?:image|video|application)/|"
        rb"\"(?:response_body|body_base64|screenshot|set-cookie)\"\s*:)",
}


def scan(root, paths):
    signals = {}
    types = Counter()
    for path in sorted(paths):
        blob = (root / path).read_bytes()
        blob.decode("utf-8")
        types[Path(path).suffix or "(none)"] += 1
        for key, pattern in SIGNALS.items():
            matches = len(re.findall(pattern, blob))
            if matches:
                signals.setdefault(path, {})[key] = matches
    return {"text_files_by_extension": dict(types), "pattern_counts_by_file": signals}


def reconcile(repo):
    require(git(repo, "rev-parse", "HEAD").decode().strip() == PR126, "not the pinned PR #126 checkout")
    require(not git(repo, "status", "--porcelain", "--untracked-files=all"), "checkout is not clean")
    root = repo / "three-domain-portfolio"
    manifest = (root / "EVIDENCE/SHA256SUMS").read_bytes()
    require(sha256(manifest).hexdigest() == MANIFEST, "wrong detached manifest digest")
    paths = {}
    for line in manifest.decode().splitlines():
        digest, name = line.split("  ", 1)
        require(name not in paths and not Path(name).is_absolute() and ".." not in Path(name).parts,
                "bad manifest path")
        paths[name] = digest
    require(set(paths) | {"EVIDENCE/SHA256SUMS"} == {
        p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() or p.is_symlink()
    }, "unexpected or missing file")
    for path, digest in paths.items():
        require(not (root / path).is_symlink() and sha256((root / path).read_bytes()).hexdigest() == digest,
                "package checksum mismatch")

    rows = ledger(root / "INVENTORY/MASTER_URL_INVENTORY.jsonl")
    index = {x["id"]: x for x in rows}
    require(len(index) == len(rows) and all(re.fullmatch(r"url-[a-f0-9]{64}", k) for k in index), "bad IDs")
    unresolved = [x for x in rows if x["classification"] == "UNCLASSIFIED"]
    require(unresolved == ledger(root / "INVENTORY/UNRESOLVED_RECORDS.jsonl"), "unresolved projection differs")
    report = json_file(root / "INVENTORY/URL_CLASSIFICATION_REPORT.json")
    previous_count = sum(x["previous_classification"] == "UNCLASSIFIED" for x in rows)
    require(len(rows) == report["baseline"]["in_domain"] and previous_count == report["baseline"]["unclassified"]
            and len(rows) - previous_count == report["baseline"]["classified"], "predecessor rollup differs")
    transitions = Counter(f'{x["domain"]}: {x["previous_classification"]} -> {x["classification"]}'
                          for x in rows if x["previous_classification"] != x["classification"])
    out = {}
    mismatches = []
    require({x["domain"] for x in rows} == DOMAINS.keys(), "unexpected domain")
    for domain, stem in DOMAINS.items():
        group = [x for x in rows if x["domain"] == domain]
        require(group == ledger(root / "INVENTORY" / f"{stem}_URL_INVENTORY.jsonl"), "domain projection differs")
        public = {x["url"] for x in group if x["url"] is not None}
        redacted = [x for x in group if x["url"] is None]
        unknown = [x for x in group if x["classification"] == "UNCLASSIFIED"]
        counts = Counter(x["classification"] for x in group)
        exclusions = Counter(x["exclusion"] for x in redacted)
        require(len(public) + len(redacted) == len(group), "duplicate exact URL")
        require(all(published_url(u, domain) for u in public), "published URL syntax mismatch")
        require(all(x["id"] == "url-" + sha256(x["url"].encode()).hexdigest()
                    and x["publication"] == "PUBLIC_URL" and not x["exclusion"]
                    for x in group if x["url"] is not None), "public URL ID or publication mismatch")
        require(all(x["exclusion"] and x["publication"] == "REDACTED_RECORD" and x["canonical_id"] is None
                    for x in redacted), "redacted row has missing reason or retains target")
        require(all(x["unresolved"] and x["next_action"] for x in unknown), "missing unresolved reason")
        actual = {
            "classifications": dict(counts), "confidence": dict(Counter(x["confidence"] for x in group)),
            "redaction_reasons": dict(exclusions),
            "unresolved_reasons": dict(Counter(x["unresolved"] for x in unknown)), "urls_disclosed": len(public),
        }
        require(actual == report["domains"][domain], "coverage rollup differs")
        p125 = [json.loads(line) for line in git(
            repo, "show", f"{PR125}:METADATA_ONLY_CANDIDATE/{domain}.jsonl").splitlines()]
        p125_urls = {x["url"] for x in p125}
        out[domain] = {
            "original_records_represented": len(group), "classified": len(group) - len(unknown),
            "unresolved": len(unknown), "exact_urls": len(public), "redacted_exact_urls": len(redacted),
            "duplicate_classification": counts["DUPLICATE"],
            "duplicate_classification_with_canonical_target": sum(
                x["classification"] == "DUPLICATE" and x["canonical_id"] is not None for x in group),
            "duplicate_public_urls": 0, "redaction_reasons": dict(exclusions),
            "excluded_pattern_flagged_captures": exclusions["PRESERVED_SECURITY_EXCLUSION"],
            "missing_observed_date": sum(x["observation"]["date"] is None for x in group),
            "missing_http_status": sum(x["observation"]["http_status"] is None for x in group),
            "missing_date_or_http_status": sum(None in (x["observation"]["date"], x["observation"]["http_status"])
                                               for x in group),
            "pr125_exact": len(p125_urls), "pr125_pr126_exact_intersection": len(public & p125_urls),
            "pr125_only_exact": len(p125_urls - public), "pr126_only_exact": len(public - p125_urls),
            "published_rollup_discrepancies": [],
        }
    canonical = [x for x in rows if x["canonical_id"] is not None]
    require(all(x["canonical_id"] in index and x["id"] != x["canonical_id"]
                and x["url"] is not None and index[x["canonical_id"]]["url"] is not None
                and x["classification"] in {"DUPLICATE", "REDIRECT"} for x in canonical), "invalid canonical reference")
    require(all(index[x["canonical_id"]]["canonical_id"] is None for x in canonical), "canonical target is not terminal")
    offers = json_file(root / "CATALOGS/OFFERING_MASTER_REGISTRY.json")
    offer_index = {x["id"]: x for x in offers}
    evidence = json_file(root / "EVIDENCE/EVIDENCE_INDEX.json")
    require(len(offers) == len(offer_index) == 231, "offering count differs")
    require(offers == json_file(root / "REGISTRIES/OFFERING_RECONCILIATION.json"), "offer projection differs")
    for offer in offers:
        source = [index[k]["url"] for k in offer["source_record_ids"]]
        require(set(offer["source_urls"]) == {u for u in source if u}
                and offer["source_urls_redacted"] == source.count(None)
                and set(offer["evidence"]) <= evidence.keys(), "offer references differ")
    routes = json_file(root / "REGISTRIES/MCPGATE_SERVICE_ROUTE_INVENTORY.json")
    for route in routes:
        rid, oid = route["route_id"], route["review_id"]
        require(route["url"] == index[route["url_record_id"]]["url"] and oid in offer_index
                and set(route["evidence"]) <= evidence.keys(), "route references differ")
        if route["url_record_id"] not in offer_index[oid]["source_record_ids"]:
            mismatches.append({"route_id": rid, "original_catalog_id": oid,
                               "finding": "ROUTE_URL_RECORD_NOT_CITED_BY_OFFER"})
    assets = json_file(root / "ASSETS/ASSET_INVENTORY.json")
    return {
        "commit": PR126, "manifest_sha256": MANIFEST, "manifest_entries": len(paths), "domains": out,
        "totals": {k: sum(x[k] for x in out.values()) for k in next(iter(out.values()))
                   if isinstance(next(iter(out.values()))[k], int)},
        "canonical_references": len(canonical), "routes": len(routes),
        "classification_transitions": dict(transitions),
        "named_rates": sum(x["rate"] is not None for x in routes), "route_discrepancies": mismatches,
        "original_offering_statuses": dict(Counter(x["status"] for x in offers)),
        "assets_cleared": sum(bool(x["redistribution_permission"]) for x in assets),
        "asset_publication_decisions": dict(Counter(x["publication_decision"] for x in assets)),
        "linked_host_scope_decisions": dict(Counter(x["scope_decision"] for x in json_file(
            root / "INVENTORY/LINKED_HOST_INVENTORY.json"))),
        "security_pattern_review": scan(root, set(paths) | {"EVIDENCE/SHA256SUMS"}),
        "coverage_boundary": "PUBLISHED_PROJECTION_ONLY_SEALED_RAW_INPUTS_NOT_RETRIEVED",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    print(json.dumps(reconcile(parser.parse_args().baseline), indent=2, sort_keys=True))
