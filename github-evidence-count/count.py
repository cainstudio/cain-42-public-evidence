"""Count public result files in GitHub repositories. Needs the GitHub command line tool, signed in.

    python3 count.py OWNER              all public repositories of one account, equal files counted once
    python3 count.py OWNER/REPOSITORY   one repository
"""
import json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
TYPE = re.compile(r"\.(jsonl?|csv|tsv|log|parquet|db|sqlite3?|gz|zip|sha256|txt)$", re.I)
NAME = re.compile(r"evidence|result|receipt|ledger|traj|runs?/|logs?/|output|experiment|generation|audit", re.I)

def api(*a):
    r = subprocess.run(["gh", "api", *a], capture_output=True, text=True)
    if r.returncode: raise SystemExit(f"GitHub refused {a}: {r.stderr.strip()[:200]}")
    return r.stdout

def files(repo):
    branch = json.loads(api(f"repos/{repo}"))["default_branch"]; t = json.loads(api(f"repos/{repo}/git/trees/{branch}?recursive=1"))
    if t.get("truncated"): print("listed only in part:", repo)
    return [(x["sha"], x["size"]) for x in t["tree"] if x["type"] == "blob" and TYPE.search(x["path"]) and NAME.search(x["path"])]

what = sys.argv[1]
repos = [what] if "/" in what else api("--paginate", f"users/{what}/repos?per_page=100", "--jq", ".[]|select(.fork|not)|select(.size>0)|.full_name").split()
with ThreadPoolExecutor(8) as p: found = [f for r in p.map(files, repos) for f in r]
print(f"{len(repos)} repositories, {len(found)} files, {len({s for s, _ in found})} different ones, {sum(n for _, n in found) / 1e6:.0f} MB")
