"""count2.py FOLDER : Q1 and Q2 of cycle2/PLAN.md"""
import json, sys; from pathlib import Path
R = [json.loads(l) for l in open(sys.argv[1] + "/exam.jsonl")]; sys.argv = ["x", sys.argv[1]]
src = open(Path(__file__).resolve().parents[1] / "experiment/count.py").read().split("W = {")[0]; exec(src)
D = {(r["world"][0], r["arm"], r["generation"]): r for r in R}; W = sorted({w for w, _, _ in D})
def show(n, d, a=0.025): m, lo, hi, p, s = iv(d, a); print(f"{n:42} {m:+6.2f} ({lo:+.2f} to {hi:+.2f}) p {p:.2g} sd {s:.1f} n {len(d)}")
for n, b in (("R1 fixed - wiped", "wiped"), ("R2 fixed - long", "long"), ("R3 fixed - moresearch", "moresearch")): show(n, [D[w, "fixed", 5]["solved"] - D[w, b, 5]["solved"] for w in W], .05 / 3)
for b in ("fixed", "wiped", "long", "moresearch"): print(b, round(sum(D[w, b, 5]["solved"] for w in W) / len(W), 1), "learning Mops", round(sum(D[w, b, 5]["ops_total"] for w in W) / len(W) / 1e6, 1))
print("frozen", round(sum(D[w, "frozen", 0]["solved"] for w in W) / len(W), 1), "| fixed per generation", [round(sum(D[w, "fixed", g]["solved"] for w in W) / len(W), 1) for g in range(1, 6)])
