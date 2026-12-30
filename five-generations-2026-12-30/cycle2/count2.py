"""count2.py FOLDER : Q1 and Q2 of cycle2/PLAN.md"""
import json, sys; from pathlib import Path
R = [json.loads(l) for l in open(sys.argv[1] + "/exam.jsonl")]; sys.argv = ["x", sys.argv[1]]
src = open(Path(__file__).resolve().parents[1] / "experiment/count.py").read().split("W = {")[0]; exec(src)
D = {(r["world"][0], r["arm"], r["generation"]): r for r in R}; W = sorted({w for w, _, _ in D})
def show(n, d, a=0.025): m, lo, hi, p, s = iv(d, a); print(f"{n:42} {m:+6.2f} ({lo:+.2f} to {hi:+.2f}) p {p:.2g} sd {s:.1f} n {len(d)}")
show("Q1 depth 1, safe - fixed", [5 * (D[w, "safe", 5]["levels"]["1"] - D[w, "fixed", 5]["levels"]["1"]) for w in W])
show("Q2 all tasks, safe - fixed", [D[w, "safe", 5]["solved"] - D[w, "fixed", 5]["solved"] for w in W])
for a in ("fixed", "safe"): print(a, "per generation", [round(sum(D[w, a, g]["solved"] for w in W) / len(W), 1) for g in range(1, 6)], "per depth at 5", [round(5 * sum(D[w, a, 5]["levels"][str(l)] for w in W) / len(W)) for l in range(1, 6)], "learning Mops", round(sum(D[w, a, 5]["ops_total"] for w in W) / len(W) / 1e6, 1), "exam Mops", round(sum(D[w, a, 5]["exam_ops"] for w in W) / len(W) / 1e6, 2))
print("frozen", round(sum(D[w, "frozen", 0]["solved"] for w in W) / len(W), 1), "depth 1:", round(5 * sum(D[w, "frozen", 0]["levels"]["1"] for w in W) / len(W)))
show("Q3 fixed - frozen", [D[w, "fixed", 5]["solved"] - D[w, "frozen", 0]["solved"] for w in W], .05)
print("five gains in a row, fixed:", sum(all(D[w, "fixed", g]["solved"] > (D[w, "fixed", g - 1] if g > 1 else D[w, "frozen", 0])["solved"] for g in range(1, 6)) for w in W), "of", len(W))
