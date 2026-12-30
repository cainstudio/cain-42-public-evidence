"""The ONE loader for the new sets (SETS.md). Used unchanged by the W29 exam and by the plan of a57096.
load(record) -> ([(name, values)], report); sources() -> {source: [records]}; SEASON, AHEAD by frequency.
python3 newsets.py download works only when GO.json names the frozen plans, and only once."""
import hashlib, io, json, sys, urllib.request, zipfile
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; DATA = H / "newdata"; GO = H / "GO.json"
SEASON = dict(hourly=24, daily=7, weekly=52, monthly=12, quarterly=4, yearly=1); AHEAD = dict(hourly=24, daily=14, weekly=8, monthly=12, quarterly=8, yearly=4); BEFORE = dict(hourly=48, daily=24, weekly=60, monthly=24, quarterly=24, yearly=12)
STARTS, MOST, LAST, LEAST = 3, 200, 1000, 10
RECORDS = {5122101: ("Bitcoin", "daily"), 4656009: ("COVID deaths", "daily"), 4663809: ("COVID mobility", "daily"), 4656021: ("Car parts", "monthly"), 4654802: ("Dominick", "weekly"), 4656756: ("KDD air quality", "hourly"), 4656664: ("Kaggle Wikipedia", "weekly"),
           4656159: ("M1", "monthly"), 4656154: ("M1", "quarterly"), 4656193: ("M1", "yearly"), 4656298: ("M3", "monthly"), 4656262: ("M3", "quarterly"), 4656222: ("M3", "yearly"),
           4656548: ("M4", "daily"), 4656589: ("M4", "hourly"), 4656480: ("M4", "monthly"), 4656410: ("M4", "quarterly"), 4656522: ("M4", "weekly"), 4656379: ("M4", "yearly"),
           4656626: ("Melbourne pedestrians", "hourly"), 5122232: ("Rideshare", "hourly"), 4656151: ("Solar", "weekly"), 5129091: ("Australian weather", "daily"), 5122537: ("Vehicle trips", "daily")}
sha = lambda b: hashlib.sha256(b).hexdigest()
def sources():
    out = {}
    for r, (s, _) in RECORDS.items(): out.setdefault(s, []).append(r)
    return out
def rows(path):
    """name (all attributes except the start time) and values of every series; the frequency the file itself states"""
    z = zipfile.ZipFile(path); n = [x for x in z.namelist() if x.endswith(".tsf")]
    if len(n) != 1: raise ValueError(f"{len(n)} data files instead of one")
    at, freq, on, seen = [], None, False, {}
    for l in io.TextIOWrapper(z.open(n[0]), encoding="cp1252"):
        l = l.strip()
        if not l or l[0] == "#": continue
        if not on:
            w = l.split()
            if w[0].lower() == "@attribute": at.append((w[1], w[2]))
            if w[0].lower() == "@frequency": freq = w[1].lower()
            if w[0].lower() == "@data": on = True; yield None, freq
            continue
        p = l.split(":")
        if len(p) != len(at) + 1: raise ValueError("a line does not fit the attributes")
        name = "|".join(v for v, (a, t) in zip(p, at) if t != "date"); k = seen[name] = seen.get(name, 0) + 1; name += f"#{k}" if k > 1 else ""
        yield name, np.array([np.nan if x.strip() in ("?", "", "NaN") else float(x) for x in p[-1].split(",")])
def load(record, folder=DATA):
    source, f = RECORDS[record]; h, m = AHEAD[f], SEASON[f]; need = BEFORE[f] + STARTS * h; good = []; rep = dict(record=record, source=source, frequency=f, in_file=0, missing_value=0, too_short=0, constant_history=0, over_200=0, used=0); it = rows(folder / f"{record}.zip")
    _, says = next(it, (None, None))
    if says != f: raise ValueError(f"file says {says}, the rule says {f}")
    for n, y in it:
        rep["in_file"] += 1; y = y[-LAST:]
        if not np.isfinite(y).all(): rep["missing_value"] += 1; continue
        if len(y) < need: rep["too_short"] += 1; continue
        p = [y[:len(y) - h * k] for k in range(STARTS, 0, -1)]                # the history at each starting point
        if any(np.abs(q[m:] - q[:-m]).mean() <= 1e-9 * max(1, np.abs(q).max()) for q in p): rep["constant_history"] += 1; continue
        good.append((sha(f"w29|{record}|{n}".encode()), n, y))
    good.sort(key=lambda g: g[0]); rep["over_200"] = max(0, len(good) - MOST); good = good[:MOST]; rep["used"] = len(good); rep["out"] = len(good) < LEAST
    return [] if rep["out"] else [(n, y) for _, n, y in good], rep
def go():
    """GO.json: {"plans": {path: sha256}} with both plans, both unchanged, and this file among them"""
    g = json.loads(GO.read_text())["plans"] if GO.exists() else {}
    if len(g) < 3 or str(Path(__file__).resolve()) not in g: raise SystemExit("not allowed: GO.json must name both frozen plans and this loader")
    for p, s in g.items():
        if sha(Path(p).read_bytes()) != s: raise SystemExit(f"not allowed: {p} differs from its frozen hash")
def download():
    go(); DATA.mkdir()                                                       # fails if it exists: one download only
    out = {}
    for r in RECORDS:
        with urllib.request.urlopen(f"https://zenodo.org/api/records/{r}", timeout=60) as x: d = json.load(x)
        f = [q for q in d["files"] if q["key"].endswith(".zip")]
        if len(f) != 1 or d["metadata"]["license"]["id"] != "cc-by-4.0" or f[0]["size"] > 30_000_000: raise SystemExit(f"{r}: does not fit the rule")
        with urllib.request.urlopen(f[0]["links"]["self"], timeout=300) as x: b = x.read(31_000_000)
        (DATA / f"{r}.zip").write_bytes(b); out[r] = {"title": d["metadata"]["title"], "file": f[0]["key"], "sha256": sha(b), "md5_ok": f[0].get("checksum") == "md5:" + hashlib.md5(b).hexdigest()}
    (DATA / "FILES.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
if __name__ == "__main__" and sys.argv[1:] == ["download"]: download()
