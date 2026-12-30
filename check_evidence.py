#!/usr/bin/env python3
"""Check evidence packages and build the registry from them. Python 3.8+ only, no network.

    python3 -I check_evidence.py ROOT            check every package under ROOT (folders with an evidence.json)
    python3 -I check_evidence.py ROOT --write    write REGISTRY.json and REGISTRY.md as well, only if everything passes
    python3 -I check_evidence.py --seal FOLDER   write FOLDER/SHA256SUMS

It finds: missing, changed and unlisted files, names that lead nowhere, claims without a file, a status without what it needs, unknown commits,
the same raw results in two packages, keys and private paths. It cannot find: invented results that are consistent, or a wrong description.
"""
import hashlib, json, re, subprocess, sys, unicodedata
from pathlib import Path

STATUS = ("NOT_ESTABLISHED", "FAILED", "PARTIAL", "IMPLEMENTED", "LOCALLY_TESTED", "REPRODUCIBLE", "INDEPENDENTLY_VERIFIED", "EXTERNALLY_REPLICATED")
FIELDS = {"id", "initiative", "title", "category", "date", "question", "result", "status", "source_revision", "raw_results", "reproduce", "claims", "negative_findings", "limitations", "related", "outside_checks", "exploratory", "experiments"}
CATEGORY = ("closed_loop", "governance", "verification", "evolution", "first_order", "second_order", "generations", "transfer", "benchmark", "negative", "census", "audit")
SECRET = re.compile(rb"-----BEGIN [A-Z ]*PRIVATE KEY-----|\b(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_\w{20,}|AKIA[0-9A-Z]{16}|sk-[\w-]{20,})|(/root/|/home/[a-z_]\w*/)|[\w.+-]+@gmail\.com")
OUTCOME = ("SUPPORTED", "NOT_SHOWN", "CONTRADICTED", "INVALID", "DESCRIPTIVE")   # of one experiment; NOT_SHOWN is not the same as CONTRADICTED
SKIP = {"SHA256SUMS"}
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

seen = lambda c: c.isalnum() and not re.search("FILLER|BLANK", unicodedata.name(c, ""))      # some letters show nothing
text = lambda x: isinstance(x, str) and any(map(seen, x))                   # spaces or invisible characters alone are no text
plain = lambda x: not any(c == "|" or unicodedata.category(c) in ("Cc", "Cf", "Zl", "Zp", "Cs", "Co", "Cn") for c in x)      # nothing that ends a table cell or a line, or hides or turns text

def inside(folder, name):
    p = folder / str(name)
    return isinstance(name, str) and not Path(name).is_absolute() and p.resolve().is_relative_to(folder.resolve()) and p.is_file() and not p.is_symlink()

def content(folder):
    return sorted(p for p in folder.rglob("*") if (p.is_file() or p.is_symlink()) and "__pycache__" not in p.parts and not (p.parent == folder and p.name in SKIP))

def seal(folder):
    (folder / "SHA256SUMS").write_text("".join(f"{sha(p)}  {p.relative_to(folder).as_posix()}\n" for p in content(folder)))

def kinds(e):
    """a value of the wrong kind is named and the package refused; it must never stop the check of the others"""
    r = e["source_revision"]
    bad = [f"must be text: {k}" for k in ("id", "initiative", "title", "category", "date", "question", "result", "status") if not isinstance(e[k], str)]
    bad += [f"must be a list of texts: {k}" for k in ("raw_results", "reproduce", "negative_findings", "limitations", "related") if not isinstance(e[k], list) or not all(map(text, e[k]))]
    bad += [f"must be a list: {k}" for k in ("claims", "outside_checks", "experiments") if not isinstance(e[k], list)]
    if not isinstance(e["exploratory"], bool): bad.append("must be true or false: exploratory")
    if r is not None and not (isinstance(r, dict) and isinstance(r.get("commit", ""), (str, type(None)))): bad.append("must be null or a record with a commit: source_revision")
    return bad

def check(folder):
    """whatever a package holds, it gets a verdict, and the others are still checked"""
    try: return check_one(folder)
    except (ValueError, OSError, RecursionError) as x: return None, [f"cannot be checked: {type(x).__name__}"]

def check_one(folder):
    bad = []; say = bad.append
    try: e = json.loads((folder / "evidence.json").read_text())
    except (OSError, ValueError): return None, ["evidence.json: missing or unreadable"]
    if not isinstance(e, dict) or set(e) != FIELDS: return None, [f"evidence.json: fields differ: {sorted(set(e) ^ FIELDS) if isinstance(e, dict) else 'not an object'}"]
    if kinds(e): return None, kinds(e)
    json.dumps(e, ensure_ascii=False).encode()                               # half characters cannot be written into the registry: refused here
    if e["status"] not in STATUS: return None, ["unknown status"]
    if e["category"] not in CATEGORY: say("unknown category")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{4,79}", str(e["id"])): say("malformed id")
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", str(e["date"])): say("malformed date")
    for k in ("question", "result", "title", "initiative"):
        if not text(e[k]): say(f"empty: {k}")
        elif not plain(e[k]): say(f"characters that could forge or hide a line of the registry: {k}")
    if not e["limitations"]: say("no limitations given")
    if not e["negative_findings"]: say("negative findings: write what failed, or 'none observed'")
    listed = {}                                                              # --- the files and their list
    try:
        for line in (folder / "SHA256SUMS").read_text().splitlines():
            h, n = line.split("  ", 1)
            if n in listed: say(f"listed twice: {n}")
            listed[n] = h
    except (OSError, ValueError): say("SHA256SUMS: missing or unreadable")
    for p in content(folder):
        n = p.relative_to(folder).as_posix()
        if p.is_symlink(): say(f"link instead of file: {n}"); continue
        if n not in listed: say(f"not in the list: {n}")
        elif listed[n] != sha(p): say(f"changed: {n}")
        if SECRET.search(p.read_bytes()): say(f"key, private path or mail address: {n}")
    for n in listed:
        if not inside(folder, n): say(f"listed but missing or outside: {n}")
    for n in e["raw_results"]:                                               # --- what the package points to
        if not inside(folder, n): say(f"raw result missing: {n}")
        elif not (folder / n).stat().st_size: say(f"raw result empty: {n}")
    for c in e["claims"]:
        if not isinstance(c, dict) or set(c) != {"claim", "file", "contains"} or not all(isinstance(v, str) for v in c.values()) or not text(c["claim"]): say("malformed claim"); continue
        if not inside(folder, c["file"]): say(f"claim points to a missing file: {c['file']}")
        elif not str(c["contains"]).strip() or c["contains"] not in (folder / c["file"]).read_text(errors="replace"): say(f"claim not found in {c['file']}: {c['contains']!r}")
    names = [str(x.get("id")) for x in e["experiments"] if isinstance(x, dict)]
    if not names or len(names) != len(set(names)): say("experiments: at least one, every id once")
    for x in e["experiments"]:
        if not isinstance(x, dict) or set(x) != {"id", "category", "question", "outcome", "result", "file", "exploratory"} or x["category"] not in CATEGORY or x["outcome"] not in OUTCOME or not all(text(x[k]) and plain(x[k]) for k in ("id", "question", "result", "file")) or not isinstance(x["exploratory"], bool): say(f"malformed experiment: {x.get('id') if isinstance(x, dict) else x}"); continue
        if x["file"] not in e["raw_results"]: say(f"experiment without its raw result: {x['id']}")
    r = e["source_revision"]
    if r and r.get("commit") and r.get("public") and r.get("local"):         # a commit of this same repository
        if subprocess.run(["git", "-C", str(folder), "cat-file", "-e", f"{r['commit']}^{{commit}}"], capture_output=True).returncode: say(f"unknown commit: {r['commit']}")
    rank = STATUS.index(e["status"])                                         # --- the status needs its evidence
    if rank >= STATUS.index("LOCALLY_TESTED") and not e["reproduce"]: say("status needs commands to repeat")
    if rank >= STATUS.index("REPRODUCIBLE") and not e["raw_results"]: say("status needs raw results")
    for c in e["reproduce"]:
        m = re.search(r"python3?\s+(?:-\w+\s+)*([\w./-]+\.py)", c)
        if m and not (inside(folder, m[1]) or inside(folder.parent, m[1])): say(f"command names a missing program: {m[1]}")
    outside = [x for x in e["outside_checks"] if isinstance(x, dict) and x.get("same_project") is False and all(text(x.get(k)) for k in ("by", "kind")) and inside(folder, x.get("report", ""))]
    if len(outside) != len(e["outside_checks"]): say("an outside check needs: by, kind, report (a file here), same_project false")
    if e["status"] == "INDEPENDENTLY_VERIFIED" and not outside: say("INDEPENDENTLY_VERIFIED without an outside report")
    if e["status"] == "EXTERNALLY_REPLICATED" and not any(x.get("kind") == "replication" for x in outside): say("EXTERNALLY_REPLICATED without an outside replication report")
    if not all(isinstance(x, dict) and isinstance(x.get("id"), str) for x in e["experiments"]): return None, bad      # nothing to compare with the other packages
    return e, bad

def check_all(root):
    E, bad, raw = {}, {}, {}
    folders = sorted(p.parent for p in root.rglob("evidence.json") if ".git" not in p.parts)
    for f in folders:
        name = f.relative_to(root).as_posix(); e, b = check(f); bad[name] = b
        if not e: continue
        used = {x["id"] for o in E.values() for x in o["experiments"]}
        b += [f"experiment id used twice: {x['id']}" for x in e["experiments"] if x["id"] in used]
        if any(o["id"] == e["id"] for o in E.values()): b.append(f"id used twice: {e['id']}")
        E[name] = e
        for n in e["raw_results"]:
            if inside(f, n):
                other = raw.setdefault(sha(f / n), name)
                if other != name: b.append(f"same raw results as in {other}: {n}")
    ids = {e["id"] for e in E.values()}
    for name, e in E.items(): bad[name] += [f"related package unknown: {i}" for i in e["related"] if i not in ids]
    return E, bad

def write(root, E):
    rows = [{"folder": n, **{k: e[k] for k in ("id", "initiative", "title", "category", "date", "status", "result", "source_revision", "reproduce", "limitations", "negative_findings", "related", "exploratory", "experiments")},
             "manifest_sha256": sha(root / n / "SHA256SUMS"), "outside_replications": sum(x["kind"] == "replication" for x in e["outside_checks"])} for n, e in sorted(E.items(), key=lambda x: (x[1]["date"], x[0]), reverse=True)]
    (root / "REGISTRY.json").write_text(json.dumps({"schema": "cain-studio.evidence-registry.v1", "packages": rows}, indent=1, ensure_ascii=False) + "\n")
    count = lambda k: "".join(f"| {v} | {sum(r[k] == v for r in rows)} |\n" for v in sorted({r[k] for r in rows}))
    X = [(r, x) for r in rows for x in r["experiments"]]; per = lambda k: "".join(f"| {v.replace('_', ' ')} | {sum(x[k] == v for _, x in X)} |\n" for v in sorted({x[k] for _, x in X}))
    (root / "REGISTRY.md").write_text("# Evidence registry\n\nWritten by `check_evidence.py` after every package passed. One line per package; the counts are packages, not proofs of RSI.\n\n| Package | Date | Kind | Status | Result |\n|---|---|---|---|---|\n"
        + "".join(f"| [{r['title']}]({r['folder']}) | {r['date']} | {r['category'].replace('_', ' ')}{', exploratory' if r['exploratory'] else ''} | {r['status'].replace('_', ' ')} | {r['result']} |\n" for r in rows)
        + "\n## Experiments and checks\n\n| Question | Kind | Outcome | Result | Raw data |\n|---|---|---|---|---|\n"
        + "".join(f"| {x['question']} | {x['category'].replace('_', ' ')}{', exploratory' if x['exploratory'] else ''} | **{x['outcome'].replace('_', ' ')}** | {x['result']} | [{x['file'].split('/')[-1]}]({r['folder']}/{x['file']}) |\n" for r, x in X)
        + f"\n| Outcome | Experiments |\n|---|---|\n{per('outcome')}\n| Kind | Experiments |\n|---|---|\n{per('category')}"
        + f"\n| Status | Packages |\n|---|---|\n{count('status')}\n| Kind | Packages |\n|---|---|\n{count('category')}\nOutside replications: **{sum(r['outside_replications'] for r in rows)}**\n\n**What a status needs:** LOCALLY TESTED: commands to repeat. REPRODUCIBLE: raw results and commands in the package. INDEPENDENTLY VERIFIED: a report by someone outside, on this package. EXTERNALLY REPLICATED: a repeat by someone outside. NOT ESTABLISHED and FAILED are results too.\n")

if __name__ == "__main__":
    if sys.argv[1] == "--seal": seal(Path(sys.argv[2])); sys.exit()
    root = Path(sys.argv[1]); E, bad = check_all(root)
    for n, b in bad.items(): print("FAIL" if b else "OK  ", n, *(f"\n       {x}" for x in b))
    failed = any(bad.values()) or not bad
    if "--write" in sys.argv and not failed: write(root, E)
    print(f"{len(bad)} packages, {sum(map(bool, bad.values()))} refused"); sys.exit(bool(failed))
