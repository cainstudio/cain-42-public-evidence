"""Check ecosystem export integrity without running downloaded product or evidence code."""
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def data(path):
    return json.loads((ROOT / path).read_bytes())


def check(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    inventory = data("PRODUCTS.json")
    a75 = inventory["agentic75"]
    check(len(a75) == 75 and {r["id"] for r in a75} == {f"CAIN-A75-{n:03d}" for n in range(1, 76)}, "Agentic-75 IDs")
    check(all(r["catalog_offer_id"] == "a75-" + r["id"][-3:] for r in a75), "Agentic-75 offer linkage")
    check(sum(r["recorded_trials"] for r in a75) == sum(r["recorded_matches"] for r in a75) == 259, "historical tallies")
    check(sum(r["recorded_signed_trials"] for r in a75) == 0, "signature boundary")
    for key, n in (("other_offers", 25), ("services", 105), ("annual_offers_not_summed", 18)):
        check(len(inventory[key]) == len({r["id"] for r in inventory[key]}) == n, key)
    originals = data("originals/clawx/evidence-catalog.json")["bundles"]
    refs = data("EVIDENCE_INDEX.json")["records"]
    check(len(originals) == len(refs) == 1212, "catalog coverage")
    check({x["bundle"] for x in originals} == {x["id"] for x in refs}, "catalog identity")
    registry = data("ARCHIVE_PROVENANCE.json")
    seen = set()
    for artifact in registry["mirrored_indexes"] + registry["sample_file_dispositions"] + registry["manifest_dispositions"]:
        if artifact["status"] != "mirrored byte-for-byte":
            check("archive_path" not in artifact, "excluded artifact unexpectedly has a local path")
            continue
        path = (ROOT / artifact["archive_path"]).resolve()
        check(path.is_relative_to(ROOT / "originals") and path not in seen, "mirrored path boundary")
        blob = path.read_bytes()
        check(len(blob) == artifact.get("bytes", artifact.get("publisher_bytes")), str(path))
        check(sha256(blob).hexdigest() == artifact.get("sha256", artifact.get("publisher_sha256")), str(path))
        seen.add(path)
    check(seen == {p for p in (ROOT / "originals").rglob("*") if p.is_file()}, "unregistered original files")
    print(f"75 Agentic-75 identities; 259/259 historical matches; {len(refs)} catalog identities; {len(seen)} exact originals.")


if __name__ == "__main__":
    main()
