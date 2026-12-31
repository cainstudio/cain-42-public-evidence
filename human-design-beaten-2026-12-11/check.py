"""Compares the hashes and counts every number of the page again from the raw runs. Python 3 only."""
import csv, hashlib, statistics as st
from pathlib import Path
H = Path(__file__).resolve().parent
for l in (H / "SHA256SUMS").read_text().splitlines() if (H / "SHA256SUMS").exists() else []:
    h, f = l.split(None, 1); f = f.lstrip("*./ ")
    if hashlib.sha256((H / f).read_bytes()).hexdigest() != h: raise SystemExit("changed file: " + f)


def load(name):
    out = {}
    for r in csv.DictReader(open(H / name)): out.setdefault(r["version"], {})[r["seed"]] = {k: float(v) for k, v in r.items() if k not in ("version", "seed", "set")}
    return out


def compare(R, a, b, key, t):
    d = [R[a][s][key] - R[b][s][key] for s in sorted(R[b])]; m = st.fmean(d); e = t * st.stdev(d) / len(d) ** .5
    return f"{m:+.4f} (95% interval {m - e:+.4f} to {m + e:+.4f}), better in {sum(x > 1e-9 for x in d)}, worse in {sum(x < -1e-9 for x in d)} of {len(d)} runs"


R = load("runs.csv"); mean = lambda a, k: st.fmean(r[k] for r in R[a].values()); C, U = "CAIN-42 Stream V2", "human design"
assert len(R) == 11 and all(set(x) == set(R[U]) and len(x) == 30 for x in R.values())
print("version: share solved, share solved of an unfamiliar kind, mean operations")
for a in sorted(R, key=lambda a: -mean(a, "solved")): print(f"{a}: {mean(a, 'solved'):.4f}, {mean(a, 'solved_unfamiliar_kind'):.4f}, {mean(a, 'operations'):.0f}")
print("false positives in all runs:", int(sum(r["false_positives"] for x in R.values() for r in x.values())))
print("Stream V2 against the human design, solved:", compare(R, C, U, "solved", 2.0452))
print("Stream V2 against the human design, unfamiliar kind:", compare(R, C, U, "solved_unfamiliar_kind", 2.0452))
print("Stream V2 against the human design with 4 times the budget, solved:", compare(R, C, U + ", 4 times the budget", "solved", 2.0452))
print("Stream V2 against Stream V2 without new building blocks, solved:", compare(R, C, "Stream V2 without new building blocks", "solved", 2.0452))
print(f"operations of Stream V2 as a share of the human design: {mean(C, 'operations') / mean(U, 'operations'):.4f}")
Q = load("self-improving-runs.csv"); S = "improver that also improves its improving"
print("\nself-improving versions, another test, 20 seeds")
for a in Q: print(f"{a}: {st.fmean(r['solved'] for r in Q[a].values()):.4f} solved, {st.fmean(r['operations'] for r in Q[a].values()):.0f} operations")
print("self-improving version against the human design, solved:", compare(Q, S, U, "solved", 2.0930))
print("self-improving version against the fixed way of improving, solved:", compare(Q, S, "improver with a fixed way of improving", "solved", 2.0930))

print("\nrepeat of 31 December 2026 with the same engine")
A = list(csv.DictReader(open(H / "repeat-2026-12-31.csv"))); same = [r for r in A if r["set"] == "december examples"]
print("runs with the December examples that gave exactly the December result:", sum(all(abs(float(r[k]) - R[r["version"]][r["seed"]][k]) < 1e-9 for k in ("solved", "solved_unfamiliar_kind", "operations", "false_positives")) for r in same), "of", len(same))
F = {}
for r in A:
    if r["set"] == "new examples": F.setdefault(r["version"], {})[r["seed"]] = {k: float(v) for k, v in r.items() if k not in ("version", "seed", "set")}
assert not set(F[U]) & set(R[U]) and set(F[C]) == set(F[U])
for a in (C, U): print(f"new examples, {a}: {st.fmean(r['solved'] for r in F[a].values()):.4f}, {st.fmean(r['solved_unfamiliar_kind'] for r in F[a].values()):.4f}, {st.fmean(r['operations'] for r in F[a].values()):.0f}")
print("new examples, solved:", compare(F, C, U, "solved", 2.0452))
print("new examples, unfamiliar kind:", compare(F, C, U, "solved_unfamiliar_kind", 2.0452))
print(f"new examples, operations as a share of the human design: {sum(r['operations'] for r in F[C].values()) / sum(r['operations'] for r in F[U].values()):.4f}; false positives {int(sum(r['false_positives'] for x in F.values() for r in x.values()))}")
