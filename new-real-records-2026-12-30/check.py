"""Compares the hashes of the locked files and of the raw rows of the run, and counts both tests again from the raw rows. Python 3 only, no packages.  python3 -I check.py [--write | --split FOLDER]
In the public copies the home folder of our computer is written HOME_/. Before hashing, the original text is put back.
--split writes one file per record, as shares/second_count.py needs them."""
import csv, hashlib, json, sys
from collections import defaultdict
from pathlib import Path
from statistics import fmean, stdev
H = Path(__file__).resolve().parent; out = []; say = out.append; sha = lambda b: hashlib.sha256(b).hexdigest(); T = {13: 2.1788}                       # 95%, t distribution, 13 sources
for n, l in enumerate((H / "locked_before_the_download.txt").read_text().splitlines(), 1):
    h, f = l.split(); assert sha((H / f).read_bytes().replace(b"HOME_/", b"/" + b"root/")) == h, f"{f} was changed"
say(f"{n} files as locked before the download"); REC = json.loads((H / "shares" / "records.json").read_text())
for n, l in enumerate((H / "rows_sha256.txt").read_text().splitlines()):
    h, f = l.split(); b = (H / f).read_bytes() if f.endswith(".csv") else json.dumps(REC[f[7:]], indent=0).encode(); assert sha(b) == h, f"the rows {f} were changed"
assert n == len(REC); say(f"raw rows as written by the run: warnings, and {n} records of the learned shares")
if "--split" in sys.argv:
    for k, j in REC.items(): (Path(sys.argv[-1]) / f"{k}.json").write_text(json.dumps(j, indent=0))
    sys.exit()
def ci(d): m = fmean(d); h = T[len(d)] * stdev(d) / len(d) ** .5; return m, m - h, m + h, sum(x < 0 for x in d), len(d)
S = defaultdict(lambda: defaultdict(list))
for s, _, c, w, v in csv.reader(open(H / "warnings" / "rows.csv")): S[c, w][s].append(float(v))
say("\nWARNINGS: cost of the rule minus cost of the rival, in needless warnings per case; minus is better"); go = True
for i, c in enumerate(("1", "3", "10"), 1):
    a = S[c, "bell curve of own past misses"]; R = [ci([fmean(a[s]) - fmean(S[c, b][s]) for s in sorted(a)]) for b in ("always or never", "how often before")]
    v = "SUPPORTED" if all(r[2] < 0 for r in R) else "CONTRADICTED" if any(r[1] > 0 for r in R) else "NOT SHOWN"
    say(f"D{i}, a missed event costs {c}: " + "; ".join(f"against {b} {r[0]:+.3f} ({r[1]:+.3f} to {r[2]:+.3f}), better in {r[3]} of {r[4]}" for b, r in zip(("always/never", "how often before"), R)) + f" | {v if go else 'no verdict, the claim before was not supported'}"); go = go and v == "SUPPORTED"
E = defaultdict(lambda: defaultdict(list)); B = defaultdict(lambda: defaultdict(list)); I = defaultdict(list); L = "shares from 7 old sets"; gone = []
for j in REC.values():
    s = j["report"]["source"]
    if j["report"]["out"]: gone.append(s); continue
    for k, v in j["error"].items():
        if k != L: E[k][s].append(100 * (j["error"][L] / v - 1))
    for k, v in j["bounded"].items(): B[k][s].append(v)
    I[s].append(j["in range"])
say(f"\nLEARNED SHARES: per cent more error than the rival, minus is better; sources left out for too short series: {', '.join(gone)}")
for k in E:
    d = [fmean(v) for v in E[k].values()]; r = ci(d); b = f" | second line {ci([fmean(v) for v in B[k].values()])[0]:+.4f}" if k in B else ""
    say(f"against {k}: {r[0]:+.1f} ({r[1]:+.1f} to {r[2]:+.1f}), better in {r[3]} of {r[4]}{b}")
q = {s: fmean(v) for s, v in I.items()}; say("inside the 80% range: " + ", ".join(f"{s} {v:.2f}" for s, v in q.items())); say(f"sources with 70 to 90% inside: {sum(.7 <= v <= .9 for v in q.values())} of {len(q)}")
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H / "check.txt").write_text(t)
elif (H / "check.txt").read_text() != t: sys.exit("differs from check.txt")
