"""Counted after the exam, not planned: how often did a chain improve? An improvement = adopted, and a higher score than its parent on the exam worlds (known kind).  python3 -I steps.py [--write]"""
import collections, gzip, sys
from pathlib import Path
H = Path(__file__).resolve().parent; S = collections.defaultdict(dict); A = {}
for l in gzip.decompress((H / "rows.txt.gz").read_bytes()).decode().splitlines():
    a = l.split(); S[a[2], int(a[1])][int(a[3])] = float(a[4]); A[a[2], int(a[1]), int(a[3])] = int(a[7])
out = []
for w in ("generations", "selfimproving", "notinherited"):
    n = []; r = []
    for (x, i), s in sorted(S.items()):
        if x != w: continue
        up = [bool(A[x, i, k]) and s[k] > s[k - 1] for k in range(1, 6)]; c = b = 0
        for u in up: c = c + 1 if u else 0; b = max(b, c)
        n.append(sum(up)); r.append(b)
    f = lambda v: ", ".join(f"{k}: {collections.Counter(v)[k]}" for k in range(6))
    out.append(f"{w:14} chains {len(n)} | improvements {f(n)} | longest run {f(r)}")
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H / "steps.txt").write_text(t)
elif (H / "steps.txt").read_text() != t: sys.exit("differs from steps.txt")
