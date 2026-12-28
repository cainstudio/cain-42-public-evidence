#!/usr/bin/env python3
"""Census of public RSI evidence on GitHub, version 2. Needs the GitHub command line tool, signed in, and Python 3.8+.

    python3 census.py projects.txt OUT.json [ACCOUNT ...]

projects.txt: one OWNER/REPOSITORY per line. For every project the owner's whole public account is counted too, so that accounts are compared
with accounts. File lists only: nothing is downloaded, nobody's content is judged. Accounts with more than LIMIT repositories are counted only
in their repositories about RSI; of accounts with more than TOO_MANY only the listed projects count. Both are marked. A class signal means "a file with such a name exists", never "the capability is shown"."""
import datetime, hashlib, json, os, re, subprocess, sys, threading, time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
LIMIT, TOO_MANY = 120, 1000
PER_HOUR = 4300      # GitHub allows 5,000 calls an hour; some stay free for other work
CACHE = Path(os.environ.get("CENSUS_CACHE", "cache")); LOCK = threading.Lock(); USED = []
DATA = re.compile(r"\.(jsonl?|csv|tsv|log|parquet|db|sqlite3?|gz|zip|sha256|txt)$", re.I)
NAME = re.compile(r"evidence|result|receipt|ledger|traj|runs?/|logs?/|output|experiment|generation|audit", re.I)
RSI = re.compile(r"(?<![a-z])g?rsi(?![a-z])|recursive.{0,3}self|self.{0,3}(improv|evol|modif|refer|play|rewrit)|evolv|evolution|auto.?research|meta.?(agent|improv|evol)|darwin|g(ö|oe|o)del", re.I)
CODE = re.compile(r"\.(py|ts|tsx|js|rs|go|c|cc|cpp|java|jl|rb|sh|ipynb|zig|ex|kt|swift)$", re.I)
DOC = re.compile(r"\.(md|rst|pdf|txt)$", re.I)
CLASSES = {  # number: (name, test on one path)
 1: ("architecture document", lambda p: DOC.search(p) and re.search(r"architect|design|spec", p, re.I)),
 2: ("program code", lambda p: CODE.search(p)),
 3: ("automated tests", lambda p: CODE.search(p) and re.search(r"(^|/)tests?/|(^|/)test_|_test\.|\.spec\.|\.test\.", p, re.I)),
 4: ("reproduction files", lambda p: re.search(r"reproduc|dockerfile|(^|/)uv\.lock|poetry\.lock|requirements[^/]*\.txt|environment\.ya?ml", p, re.I)),
 5: ("loop or cycle records", lambda p: DATA.search(p) and re.search(r"loop|cycle|generation|iteration", p, re.I)),
 6: ("approval records", lambda p: DATA.search(p) and re.search(r"authori[sz]|approv|permit", p, re.I)),
 7: ("held-out or verdict records", lambda p: DATA.search(p) and re.search(r"held.?out|holdout|sealed|verdict|confirm", p, re.I)),
 8: ("adoption records", lambda p: DATA.search(p) and re.search(r"adopt|promot|accepted|incumbent|champion", p, re.I)),
 9: ("lineage records", lambda p: DATA.search(p) and re.search(r"lineage|ancest|parent|archive|generation", p, re.I)),
 10: ("second-order records", lambda p: DATA.search(p) and re.search(r"second.?order|meta.?improv|improver", p, re.I)),
 11: ("benchmark records", lambda p: DATA.search(p) and re.search(r"bench|swe.?|arc.?agi|leaderboard", p, re.I)),
 12: ("checking programs", lambda p: CODE.search(p) and re.search(r"verif|replay|recheck|recomput", p, re.I)),
 13: ("replication records", lambda p: DATA.search(p) and re.search(r"replicat|independent.?repro|external.?repro", p, re.I)),
 14: ("attack tests", lambda p: CODE.search(p) and re.search(r"attack|advers|tamper|red.?team|bypass", p, re.I)),
 15: ("negative results", lambda p: re.search(r"negative|failed|failure|rejected|refuted|not.?supported|null.?result", p, re.I) and (DATA.search(p) or DOC.search(p)))}

def turn():
    """Wait until another call fits into the last 61 minutes."""
    while True:
        with LOCK:
            now = time.time(); USED[:] = [t for t in USED if t > now - 3660]
            if len(USED) < PER_HOUR: USED.append(now); return
        time.sleep(20)

def api(path, *more):
    """Every answer is kept in CACHE, so a stopped census goes on where it was. Delete the folder for a new one."""
    keep = CACHE / hashlib.sha256(" ".join([path, *more]).encode()).hexdigest()
    if keep.exists(): return keep.read_text() or None
    wait = 3
    for _ in range(12):
        turn(); r = None
        try: r = subprocess.run(["gh", "api", path, *more], capture_output=True, text=True, timeout=120)
        except subprocess.TimeoutExpired: continue
        gone = any(x in r.stderr for x in ("404", "409", "451"))
        if r.returncode == 0 or gone:
            CACHE.mkdir(exist_ok=True); part = keep.with_suffix(f".{threading.get_ident()}"); part.write_text("" if gone else r.stdout); part.replace(keep); return None if gone else r.stdout
        if "rate limit" in r.stderr: time.sleep(600)
        else: time.sleep(wait); wait *= 2
    raise SystemExit(f"GitHub refused {path}: {r.stderr.strip()[:200] if r else 'no answer'}")

def short(m): return {k: m[k] for k in ("full_name", "size", "fork", "archived", "stargazers_count", "created_at", "pushed_at", "default_branch", "description")} | {"license": (m["license"] or {}).get("spdx_id"), "topics": m.get("topics", [])}
def account(owner):
    n = json.loads(api(f"users/{owner}") or '{"public_repos": 0}')["public_repos"]
    if n > TOO_MANY and owner != "cainstudio": return n, None
    rows = [m for page in range(1, n // 100 + 2) for m in json.loads(api(f"users/{owner}/repos?per_page=100&type=owner&page={page}") or "[]")]
    return n, [short(m) for m in rows if not m["private"]]
def about(m): return bool(RSI.search(" ".join([m["full_name"].split("/")[1], m["description"] or "", *m["topics"]])))
def look(m):
    t = json.loads(api(f"repos/{m['full_name']}/git/trees/{m['default_branch']}?recursive=1") or "{}"); b = [x for x in t.get("tree", []) if x["type"] == "blob"]
    e = [x for x in b if DATA.search(x["path"]) and NAME.search(x["path"])]
    return {"files": len(b), "evidence": {x["sha"]: x.get("size", 0) for x in e}, "evidence_files": len(e), "partly_listed": bool(t.get("truncated")),
            "classes": {k: n for k, (_, f) in CLASSES.items() if (n := sum(bool(f(x["path"])) for x in b))}}

def total(names, S):
    seen = {}; [seen.update(S[n]["evidence"]) for n in names]; c = Counter(); [c.update(S[n]["classes"].keys()) for n in names]
    return {"repositories": len(names), "distinct_evidence_files": len(seen), "all_evidence_files": sum(S[n]["evidence_files"] for n in names), "distinct_mb": round(sum(seen.values()) / 1e6, 1),
            "partly_listed": sum(S[n]["partly_listed"] for n in names), "repositories_with_signal": {str(k): c[k] for k in CLASSES if c[k]}}

if __name__ == "__main__":
    listed = [l.strip() for l in open(sys.argv[1]) if l.strip()]; extra = sys.argv[3:]
    with ThreadPoolExecutor(8) as pool:
        meta = [short(json.loads(m)) for m in pool.map(lambda n: api(f"repos/{n}"), listed) if m]
        owners = sorted({m["full_name"].split("/")[0] for m in meta} | set(extra), key=str.lower); accounts = dict(zip(owners, pool.map(account, owners)))
        M = {m["full_name"]: m for m in meta}; use = {}
        for o, (n, rs) in accounts.items():
            if rs is None: rs = [m for m in M.values() if m["full_name"].split("/")[0] == o]; huge = True
            else: huge = False
            own = [m for m in rs if not m["fork"] and m["size"] > 0]; large = huge or (len(own) > LIMIT and o not in extra)
            use[o] = {"large": large, "all": [m for m in own if about(m) or not large], "rsi": own if huge else [m for m in own if about(m)], "public": n, "huge": huge}
            for m in use[o]["all"]: M[m["full_name"]] = m
        names = sorted(M); print(len(meta), "projects,", len(owners), "accounts,", len(names), "repositories to list", flush=True)
        first = sorted(names, key=lambda n: (n not in {m["full_name"] for m in meta}, not about(M[n]), n))       # the listed projects first, then repositories about RSI
        S = {}
        for i, (n, x) in enumerate(zip(first, pool.map(lambda n: look(M[n]), first)), 1):
            S[n] = x
            if i % 250 == 0: print(i, "of", len(first), flush=True)
    A = {o: {"public_repositories": u["public"], "only_rsi_counted": u["large"], "only_listed_projects_counted": u["huge"], "whole_account": None if u["large"] else total([m["full_name"] for m in u["all"]], S), "repositories_about_rsi": total([m["full_name"] for m in u["rsi"]], S)} for o, u in use.items()}
    P = {m["full_name"]: {**{k: v for k, v in m.items() if k != "full_name"}, **total([m["full_name"]], S)} for m in meta}
    R = {n: {"files": S[n]["files"], "distinct_evidence_files": len(S[n]["evidence"]), "about_rsi": about(M[n]), "classes": S[n]["classes"]} for n in names}
    json.dump({"schema": "rsi-evidence-census.v2", "retrieved": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "not_found": sorted(set(listed) - {n for n in listed if n.lower() in {m["full_name"].lower() for m in meta}}),
               "classes": {str(k): v[0] for k, v in CLASSES.items()}, "projects": P, "accounts": A, "repositories": R}, open(sys.argv[2], "w"), indent=1, sort_keys=True)
