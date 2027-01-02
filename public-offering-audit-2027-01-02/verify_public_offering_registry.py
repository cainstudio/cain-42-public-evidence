"""Verify the sealed public offering snapshot offline with Python's standard library."""

import argparse
from collections import Counter
from datetime import date, datetime
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import urlsplit


MANIFEST = "SHA256SUMS"
FILES = frozenset("""
AUDIT/PR_126_INDEPENDENT_AUDIT.md AUDIT/PR_126_SECURITY_AND_RIGHTS_REVIEW.md
AUDIT/PR_126_MUTATION_RESULTS.json AUDIT/PR_126_RECONCILIATION.json
AUDIT/reconcile_pr126.py AUDIT/test_pr126_mutations.py
PUBLIC_OFFERING_REGISTRY.json PUBLIC_OFFERING_EVIDENCE_INDEX.json
PUBLIC_PRODUCTS_AND_SERVICES_CATALOG.md PUBLIC_OFFERING_UNRESOLVED_REGISTER.md
HUMAN_REVIEW_REGISTER.json MCPGATE_ROUTE_AND_RATE_RECONCILIATION.json
verify_public_offering_registry.py test_verify_public_offering_registry.py
""".split())
CLASSIFICATIONS = frozenset("""
VERIFIED_PUBLIC_PRODUCT VERIFIED_PUBLIC_SERVICE VERIFIED_PUBLIC_PLATFORM VERIFIED_PUBLIC_FEATURE
VERIFIED_PUBLIC_RESEARCH_PROJECT DOCUMENTATION_OR_INFORMATIONAL_PAGE INTERNAL_OR_RESTRICTED_COMPONENT
HISTORICAL_OR_DEPRECATED DUPLICATE_OR_ALIAS UNVERIFIED HUMAN_REVIEW_REQUIRED
""".split())
STATUSES = frozenset("VERIFIED PARTIALLY_VERIFIED UNVERIFIED CONTRADICTED HUMAN_REVIEW_REQUIRED NOT_APPLICABLE".split())
ORIGINAL = frozenset("VERIFIED_PUBLIC_PLATFORM_IDENTITY UNVERIFIED HUMAN_REVIEW_REQUIRED".split())
ACCESS = {
    "PUBLIC_LISTING_ONLY": {"PUBLIC_LISTING", "FORWARD_LISTING"},
    "PUBLIC_DOCUMENTATION_ONLY": {"DESCRIPTION_PAGE", "ROUTE_DOCUMENTATION"},
    "PUBLIC_PLATFORM_SURFACE": {"PLATFORM_IDENTITY"},
    "PUBLIC_RESEARCH_SURFACE": {"RESEARCH_IDENTITY"},
    "DOWNLOADABLE_OPEN_CORE_ARTIFACT": {"VERIFIED_PUBLIC_DISTRIBUTION"},
}
AVAILABILITY = {"UNVERIFIED", "NOT_APPLICABLE", "ADVERTISED_NOT_VERIFIED", "VERIFIED_AVAILABLE"}
PRICING = {"UNVERIFIED", "NOT_APPLICABLE", "ADVERTISED_AMOUNT_NOT_VERIFIED", "PUBLISHED_RATE_NOT_PURCHASE_PRICE"}
SHAPES = {
    "VERIFIED_PUBLIC_PRODUCT": {"VERIFIED_PUBLIC_DISTRIBUTION"},
    "VERIFIED_PUBLIC_SERVICE": {"VERIFIED_SERVICE_DELIVERY"},
    "VERIFIED_PUBLIC_PLATFORM": {"PLATFORM_IDENTITY"},
    "VERIFIED_PUBLIC_FEATURE": {"VERIFIED_FEATURE_OPERATION"},
    "VERIFIED_PUBLIC_RESEARCH_PROJECT": {"RESEARCH_IDENTITY"},
    "DOCUMENTATION_OR_INFORMATIONAL_PAGE": {"ROUTE_DOCUMENTATION", "DESCRIPTION_PAGE"},
}
ROLES = set().union(*ACCESS.values(), *SHAPES.values(), {
    "OPERATOR_ROUTE_CLAIM", "PUBLISHED_METERED_RATE", "FIRST_PARTY_SUPPORT", "DESCRIBED_CAPABILITY",
    "CONTRADICTORY_EVIDENCE",
})
FIELDS = frozenset("""
record_id original_catalog_id official_name domain source_url classification verification_status
public_access_status commercial_availability_status pricing_status evidence_references evidence_tier
last_checked limitations unresolved_questions review_required supersedes_record notes original_lineage
original_review_status related_original_catalog_ids
""".split())
BASELINE = "ad0c5e36375b28b56baf34659e9e722239cf0df8"
LINEAGE = "a7d88ece2b744dcc9deb46b1c5d2f971b1667b446f480831f7a7d44fcfe293e0"
SNAPSHOT = "2027-01-02"
HEX = re.compile(r"[0-9a-f]{64}\Z")
ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
SOURCE_ID = re.compile(r"url-[0-9a-f]{64}\Z")
HOSTS = {"cainstudio.online", "mcpgate.online", "clawx.click", "github.com"}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def decode(blob):
    def unique(items):
        result = dict(items)
        require(len(result) == len(items), "duplicate JSON key")
        return result

    def reject_constant(_):
        raise ValueError("nonfinite JSON value")

    return json.loads(blob, object_pairs_hook=unique, parse_constant=reject_constant)


def read(root, name):
    return decode((root / name).read_bytes())


def strings(value, minimum=0):
    return isinstance(value, list) and len(value) >= minimum and all(
        isinstance(item, str) and item.strip() for item in value)


def published_url(url):
    if not isinstance(url, str):
        return False
    parts = urlsplit(url)
    return (
        parts.scheme == "https" and parts.netloc in HOSTS and not parts.query and not parts.fragment
        and parts.geturl() == url and re.fullmatch(r"/[A-Za-z0-9_./-]*", parts.path)
        and "//" not in parts.path and not {".", ".."}.intersection(parts.path.split("/"))
        and (parts.netloc != "github.com" or parts.path.startswith("/cainstudio/"))
    )


def manifest(root, expected):
    paths = list(root.rglob("*"))
    require(not any(p.is_symlink() for p in paths), "package contains symbolic link")
    require({p.relative_to(root).as_posix() for p in paths if not p.is_dir()} == FILES | {MANIFEST},
            "unexpected or missing package file")
    payload = (root / MANIFEST).read_bytes()
    digest = sha256(payload).hexdigest()
    if expected is not None:
        require(digest == expected, "detached manifest digest mismatch")
    entries = {}
    for line in payload.decode("ascii").splitlines():
        want, name = line.split("  ", 1)
        require(HEX.fullmatch(want) and name in FILES and name not in entries, "invalid manifest entry")
        entries[name] = want
    require(entries.keys() == FILES, "incomplete manifest")
    for name, want in entries.items():
        require(sha256((root / name).read_bytes()).hexdigest() == want, "checksum mismatch")
    return digest


def lineage_digest(records):
    payload = json.dumps(sorted(records, key=lambda x: x["id"]), separators=(",", ":"), sort_keys=True,
                         ensure_ascii=True).encode()
    return sha256(payload).hexdigest()


def check_baseline(repo):
    def show(path):
        return subprocess.check_output(["git", "-C", str(repo), "show", f"{BASELINE}:{path}"])

    prefix = "three-domain-portfolio/"
    require(sha256(show(prefix + "EVIDENCE/SHA256SUMS")).hexdigest()
            == "612883607c96fa3fad12f716aeb9a78c5cf519ea7719bf11efda3652b0ed9abc", "wrong predecessor manifest")
    original = decode(show(prefix + "CATALOGS/OFFERING_MASTER_REGISTRY.json"))
    projection = [{"id": x["id"], "status": x["status"], "source_record_ids": x["source_record_ids"],
                   "redacted_source_count": x["source_urls_redacted"]} for x in original]
    require(lineage_digest(projection) == LINEAGE, "independent predecessor lineage mismatch")


def check_evidence(package):
    require(package.keys() == {"schema_version", "evidence"} and package["schema_version"] == 1
            and isinstance(package["evidence"], dict), "invalid evidence index")
    evidence = package["evidence"]
    for key, entry in evidence.items():
        url = entry["source_url"]
        require(published_url(url) and key == "ev-" + sha256(url.encode()).hexdigest()[:16], "invalid evidence URL or ID")
        kind = entry["evidence_type"]
        tier = entry["evidence_tier"]
        if kind == "HTTP_GET":
            require(tier == 1 and urlsplit(url).netloc != "github.com" and entry["http_status"] == 200
                    and entry["media_type"] in {"text/html", "application/json", "application/octet-stream"},
                    "invalid first-party receipt")
        else:
            require(tier == 2 and kind in {"PUBLIC_REPOSITORY_METADATA", "PUBLIC_RELEASE_ASSET"}
                    and urlsplit(url).netloc == "github.com", "invalid supporting receipt")
        if kind != "PUBLIC_REPOSITORY_METADATA":
            require(HEX.fullmatch(entry["response_sha256"]), "missing receipt digest")
        if kind == "PUBLIC_RELEASE_ASSET":
            require(entry["http_status"] == 200, "release asset not observed")
        when = entry["retrieved_at"]
        if len(when) > 10:
            require(datetime.fromisoformat(when).utcoffset() is not None, "receipt timestamp has no timezone")
        require(date.fromisoformat(when[:10]).isoformat() == SNAPSHOT, "receipt outside audit date")
        require(isinstance(entry["subjects"], dict) and entry["subjects"], "evidence has no subject")
        for roles in entry["subjects"].values():
            require(isinstance(roles, dict) and roles and roles.keys() <= ROLES
                    and all(isinstance(locator, str) and locator.strip() for locator in roles.values()),
                    "invalid evidence roles or locator")
            require((kind == "PUBLIC_RELEASE_ASSET") == ("VERIFIED_PUBLIC_DISTRIBUTION" in roles),
                    "distribution claim without release asset")
            if kind == "PUBLIC_REPOSITORY_METADATA":
                require(set(roles) == {"FIRST_PARTY_SUPPORT"}, "repository metadata cannot demonstrate operation")
            require(not ({"VERIFIED_SERVICE_DELIVERY", "VERIFIED_FEATURE_OPERATION"} & roles.keys()),
                    "this no-execution snapshot cannot substantiate runtime or delivery")
        rate_subjects = {rid for rid, roles in entry["subjects"].items() if "PUBLISHED_METERED_RATE" in roles}
        rate_values = entry.get("rate_values_usd_per_1000_calls", {})
        require(rate_subjects == rate_values.keys() and all(type(v) in {int, float} and v >= 0
                                                           for v in rate_values.values())
                and (not rate_values or url == "https://mcpgate.online/pricing"), "invalid rate receipt")
    return evidence


def check_registry(package, evidence):
    require(package.keys() == {"schema_version", "records", "counts"} and package["schema_version"] == 1
            and isinstance(package["records"], list), "invalid registry structure")
    rows = package["records"]
    seen = {}
    originals = {}
    lineages = []
    for row in rows:
        require(isinstance(row, dict) and FIELDS <= row.keys(), "missing required record field")
        rid, oid = row["record_id"], row["original_catalog_id"]
        require(ID.fullmatch(rid) and rid not in seen, "duplicate or invalid record ID")
        seen[rid] = row
        classification, status = row["classification"], row["verification_status"]
        require(classification in CLASSIFICATIONS, "invalid classification")
        require(status in STATUSES, "invalid verification status")
        require((classification == "HUMAN_REVIEW_REQUIRED") == (status == "HUMAN_REVIEW_REQUIRED")
                == (row["review_required"] is True), "human-review flag mismatch")
        require(status != "VERIFIED" or classification in SHAPES, "verification does not match classification")
        require(not classification.startswith("VERIFIED_") or status == "VERIFIED", "unsupported verified classification")
        require(published_url(row["source_url"]) and urlsplit(row["source_url"]).netloc == row["domain"],
                "invalid source URL or domain")
        require(row["official_name"] is None or isinstance(row["official_name"], str) and row["official_name"].strip(),
                "invalid official name")
        require(strings(row["limitations"], 1) and strings(row["notes"]) and row["last_checked"] == SNAPSHOT,
                "missing limitations or audit date")
        require(strings(row["unresolved_questions"], int(status != "VERIFIED")), "unresolved entry lacks reason")
        require(strings(row["related_original_catalog_ids"]) and row["supersedes_record"] is None,
                "invalid review lineage")
        refs = row["evidence_references"]
        require(strings(refs, 1), "record lacks evidence")
        require(len(set(refs)) == len(refs) and all(k in evidence and rid in evidence[k]["subjects"] for k in refs),
                "invalid or unrelated evidence reference")
        require(row["evidence_tier"] == min(evidence[k]["evidence_tier"] for k in refs), "evidence tier differs")
        roles = set().union(*(evidence[k]["subjects"][rid].keys() for k in refs))
        require(status != "VERIFIED" or bool(SHAPES[classification] & roles), "unsubstantiated verification promotion")
        access = row["public_access_status"]
        require(access in ACCESS and any(
            evidence[k]["source_url"] == row["source_url"] and ACCESS[access] & evidence[k]["subjects"][rid].keys()
            for k in refs), "source URL does not match access evidence")
        commercial = row["commercial_availability_status"]
        require(commercial in AVAILABILITY and commercial != "VERIFIED_AVAILABLE",
                "false commercial availability claim: delivery not tested")
        advertised_roles = {"OPERATOR_ROUTE_CLAIM", "PUBLIC_LISTING", "FORWARD_LISTING"}
        require(commercial != "ADVERTISED_NOT_VERIFIED" or roles & advertised_roles, "unsupported advertisement")
        price = row["pricing_status"]
        require(price in PRICING and (price != "PUBLISHED_RATE_NOT_PURCHASE_PRICE" or "PUBLISHED_METERED_RATE" in roles)
                and (price != "ADVERTISED_AMOUNT_NOT_VERIFIED" or roles & advertised_roles), "unsupported price status")
        if status == "CONTRADICTED":
            require(isinstance(row.get("original_assertion"), str) and row["original_assertion"].strip()
                    and "CONTRADICTORY_EVIDENCE" in roles, "contradiction lacks original assertion or evidence")
        lineage = row["original_lineage"]
        if oid is None:
            require(rid.startswith("supplement-") and lineage is None and row["original_review_status"] is None
                    and row["related_original_catalog_ids"], "missing original catalog ID")
        else:
            require(oid == rid and oid not in originals and isinstance(lineage, dict)
                    and lineage.keys() == {"id", "status", "source_record_ids", "redacted_source_count"}
                    and lineage["id"] == oid and lineage["status"] in ORIGINAL
                    and row["original_review_status"] == lineage["status"], "invalid original catalog lineage")
            ids = lineage["source_record_ids"]
            require(strings(ids, 1) and all(SOURCE_ID.fullmatch(i) for i in ids)
                    and type(lineage["redacted_source_count"]) is int
                    and 0 <= lineage["redacted_source_count"] <= len(ids), "invalid original source lineage")
            require(lineage["status"] != "HUMAN_REVIEW_REQUIRED" or status == "HUMAN_REVIEW_REQUIRED",
                    "human-review disposition silently removed")
            originals[oid] = row
            lineages.append(lineage)
    require(len(originals) == 231 and lineage_digest(lineages) == LINEAGE, "original catalog lineage missing or changed")
    for row in rows:
        require(set(row["related_original_catalog_ids"]) <= originals.keys(), "unknown related original record")
    for key, entry in evidence.items():
        require(all(rid in seen and key in seen[rid]["evidence_references"] for rid in entry["subjects"]),
                "orphan or unreferenced evidence subject")
    counts = {
        "original_records": len(originals), "supplemental_records": len(rows) - len(originals),
        "unresolved_original_verification": sum(
            row["verification_status"] != "VERIFIED" for row in originals.values()),
    }
    for key, field in (
        ("classification", "classification"), ("verification", "verification_status"),
        ("public_access", "public_access_status"), ("commercial_availability", "commercial_availability_status"),
        ("pricing", "pricing_status"),
    ):
        counts[key] = dict(Counter(row[field] for row in rows))
    require(counts == package["counts"], "registry rollup or unresolved accounting differs")
    return originals, counts


def check_routes(package, rows, evidence):
    require(package.keys() == {"schema_version", "routes", "route_count", "named_rate_count"}
            and package["schema_version"] == 1, "invalid route index")
    routes = package["routes"]
    require(isinstance(routes, list) and len(routes) == package["route_count"] == 105, "incorrect route count")
    ids, rates, corrected = set(), set(), set()
    for route in routes:
        rid, oid = route["route_id"], route["original_catalog_id"]
        require(ID.fullmatch(rid) and rid not in ids and oid == f"surface-{rid}" and oid in rows,
                "wrong or duplicated route-to-offering association")
        ids.add(rid)
        row = rows[oid]
        require(route["source_url"] == row["source_url"] == f"https://mcpgate.online/service/{rid}"
                and route["route_class"] == "DOCUMENTED_CAPABILITY_PAGE"
                and row["classification"] == "DOCUMENTATION_OR_INFORMATIONAL_PAGE"
                and route["evidence_references"] == row["evidence_references"]
                and route["operational_access_status"] == "UNVERIFIED"
                and type(route["owner_claims_live"]) is bool
                and route["commercial_availability_status"] == row["commercial_availability_status"],
                "route and catalog scope differ")
        old_url_id = "url-" + sha256(route["source_url"].encode()).hexdigest()
        cited = old_url_id in row["original_lineage"]["source_record_ids"]
        require(route["original_url_record_id"] == old_url_id
                and route["predecessor_offering_cited_route_url_record"] is cited, "wrong predecessor route lineage")
        if not cited:
            corrected.add(rid)
        rate = route["rate"]
        require((rate is not None) == (row["pricing_status"] == "PUBLISHED_RATE_NOT_PURCHASE_PRICE"),
                "route rate does not match registry")
        if rate is not None:
            rates.add(rid)
            key = rate["evidence_reference"]
            require(key in row["evidence_references"] and "PUBLISHED_METERED_RATE" in evidence[key]["subjects"][oid]
                    and rate["amount"] == evidence[key]["rate_values_usd_per_1000_calls"][oid]
                    and rate["kind"] == "PUBLISHED_METERED_RATE" and rate["currency"] == "USD"
                    and rate["per_calls"] == 1000 and type(rate["amount"]) in {int, float} and rate["amount"] >= 0
                    and rate["matches_pr126_observation"] is True
                    and all(rate[k] is False for k in ("purchase_price_verified", "rate_limit_verified",
                                                       "quota_verified", "usage_allowance_verified")),
                    "invalid route rate or false purchasing/usage claim")
    require(len(rates) == package["named_rate_count"] == 11 and corrected == {"training-sandbox"},
            "rate count or predecessor correction differs")


def check_reviews(package, rows):
    require(package.keys() == {"schema_version", "records"} and package["schema_version"] == 1, "invalid review index")
    reviews = package["records"]
    seen = set()
    for review in reviews:
        rid = review["original_catalog_id"]
        require(rid in rows and rid not in seen and rows[rid]["review_required"]
                and review["evidence_references"] == rows[rid]["evidence_references"]
                and review["public_product_or_service_claim"] == "EXCLUDE"
                and all(isinstance(review[k], str) and review[k].strip() for k in
                        ("prior_reason", "open_decision", "resolution_without_owner_authorization")),
                "missing or invalid human-review decision")
        seen.add(rid)
    require(len(seen) == 11 and seen == {rid for rid, row in rows.items() if row["review_required"]},
            "human-review records missing")


def verify(root, expected_manifest=None, baseline=None):
    digest = manifest(root, expected_manifest)
    evidence = check_evidence(read(root, "PUBLIC_OFFERING_EVIDENCE_INDEX.json"))
    originals, counts = check_registry(read(root, "PUBLIC_OFFERING_REGISTRY.json"), evidence)
    check_routes(read(root, "MCPGATE_ROUTE_AND_RATE_RECONCILIATION.json"), originals, evidence)
    check_reviews(read(root, "HUMAN_REVIEW_REGISTER.json"), originals)
    if baseline is not None:
        check_baseline(baseline)
    return {"status": "PASS", "predecessor_git_objects_checked": baseline is not None,
            "manifest_sha256": digest, "counts": counts, "routes": 105, "named_rates": 11}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--expected-manifest")
    parser.add_argument("--baseline", type=Path, help="checkout with the pinned PR #126 object locally available")
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.root, args.expected_manifest, args.baseline), sort_keys=True))
    except (ValueError, KeyError, TypeError, AttributeError, OSError, subprocess.CalledProcessError) as error:
        raise SystemExit(f"FAIL: {error}") from None
