"""For the replicator: writes chain.jsonl, the manifest and the digest fields. It never signs; signing is done with the replicator's own tool and key."""
import json
from pathlib import Path
from .checks import program_digest
from .frozen import EVENTS
from .safe import canon, sha, sha_file
ART = {"plan_published": ["PLAN.md", "plan.json"], "run_started": [], "run_finished": ["run.jsonl"], "results_written": ["results.csv"], "analysis_written": ["analysis.json"], "packaged": ["environment.json"]}
def add(d, event, utc, artifacts=None):
    """One record at the end of the chain. Meant to be called when the event happens, not afterwards for all."""
    d = Path(d); p = d / "chain.jsonl"; R = [json.loads(l) for l in p.read_text().splitlines()] if p.exists() else []
    r = dict(n=len(R) + 1, prev=R[-1]["digest"] if R else "0" * 64, event=event, replication_id=json.loads((d / "plan.json").read_text())["replication_id"], utc=utc, artifacts={n: sha_file(d / n) for n in (ART.get(event, []) if artifacts is None else artifacts)}); r["digest"] = sha(canon(r))
    with open(p, "a") as f: f.write(json.dumps(r, sort_keys=True) + "\n")
def manifest(d):
    d = Path(d); fs = [p for p in sorted(d.rglob("*")) if p.is_file() and p.relative_to(d).as_posix() not in ("SHA256SUMS", "ATTESTATION.json", "ATTESTATION.json.sig")]
    (d / "SHA256SUMS").write_text("".join(f"{sha_file(p)}  {p.relative_to(d).as_posix()}\n" for p in fs)); return sha_file(d / "SHA256SUMS")
