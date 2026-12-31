"""Counts the exam. python3 -B analyse.py FOLDER_WITH_exam-*.json"""
import json, math, statistics, sys
from pathlib import Path
T = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131, 17: 2.110, 19: 2.093, 23: 2.069}
def tail(t, n):
    """Two-sided p of Student's t with n degrees of freedom, by integration."""
    c = math.exp(math.lgamma((n + 1) / 2) - math.lgamma(n / 2)) / math.sqrt(n * math.pi); a = abs(t); k = 4000; f = lambda u: c * (1 + (a + u / (1 - u)) ** 2 / n) ** (-(n + 1) / 2) / (1 - u) ** 2; h = 1 / k
    return min(1, 2 * h / 3 * sum((1 if i == 0 else 4 if i % 2 else 2) * f(i * h) for i in range(k)))
def diff(a, b):
    d = [x - y for x, y in zip(a, b)]; n = len(d); m = statistics.fmean(d); s = statistics.stdev(d) / math.sqrt(n); q = T[n - 1]
    return {"mean": m, "low": m - q * s, "high": m + q * s, "p": tail(m / s, n - 1) if s else float(m == 0), "better": sum(x > 1e-12 for x in d), "worse": sum(x < -1e-12 for x in d)}
def show(d): return f"{100 * d['mean']:+6.2f} points ({100 * d['low']:+.2f} to {100 * d['high']:+.2f}), better in {d['better']}, worse in {d['worse']}, p {d['p']:.4f}"
def main(folder):
    R = [json.loads(p.read_text()) for p in sorted(Path(folder).glob("exam-*.json"))]; sets = list(R[0]["sets"]); names = list(R[0]["sets"][sets[0]]["arms"])
    def share(r, arm, which):
        c = [x[0] for s in which for run in r["sets"][s]["arms"][arm] for x in run.values()]; return sum(c) / len(c)
    v = {(a, w): [share(r, a, sets if w == "all" else [w]) for r in R] for a in names for w in [*sets, "all"]}
    print(len(R), "lineages; tasks:", {s: len(R[0]["sets"][s]["arms"]["G0"][0]) for s in sets}); print(f"{'share correct, percent':34}", *[f"{w:>12}" for w in [*sets, "all"]], "   wrong programs handed in, all")
    for a in names: wrong = statistics.fmean(sum(x[1] and not x[0] for s in sets for run in r["sets"][s]["arms"][a] for x in run.values()) / len(r["sets"][sets[0]]["arms"][a]) for r in R); print(f"{a:34}", *[f"{100 * statistics.fmean(v[a, w]):12.1f}" for w in [*sets, "all"]], f"{wrong:10.1f}")
    prim = {b: diff(v["G5", "all"], v[b, "all"]) for b in ("G0", "G4", "one long run", "fixed reuse")}; order = sorted(prim, key=lambda b: prim[b]["p"]); low = 0; print("\nPRIMARY (all tasks, Holm over four)")
    for k, b in enumerate(order): low = max(low, min(1, (4 - k) * prim[b]["p"])); prim[b]["holm"] = low
    for b in prim: print(f"  G5 - {b:28}", show(prim[b]), f", corrected p {prim[b]['holm']:.4f}")
    print("\nEVERY GENERATION AGAINST THE ONE BEFORE"); steps = {g: diff(v[f"G{g}", "all"], v[f"G{g - 1}", "all"]) for g in range(1, 6)}
    for g, d in steps.items(): print(f"  G{g} - G{g - 1}", show(d))
    print("\nTHE IMPROVER ITSELF"); imp = diff(v["made by improver of G5", "all"], v["made by fresh improver", "all"]); print("  made by improver of G5 - made by fresh improver", show(imp)); print("\nG5 AGAINST THE OTHERS")
    rest = {a: diff(v["G5", "all"], v[a, "all"]) for a in names if a != "G5"}
    for a, d in rest.items(): print(f"  G5 - {a:32}", show(d))
    print("\nSETS APART: G5 - G0"); [print(f"  {s:12}", show(diff(v["G5", s], v["G0", s]))) for s in sets]
    b0 = b1 = n = 0; bins = {}
    for r in R:
        for s in sets:
            q = r["sets"][s]
            for i, p in q["confidence of G5"].items(): y = q["arms"]["G5"][0][i][0]; b1 += (p - y) ** 2; b0 += (q["confidence without looking"] - y) ** 2; n += 1; k = bins.setdefault(min(9, int(p * 10)), [0, 0, 0]); k[0] += 1; k[1] += p; k[2] += y
    print(f"\nCONFIDENCE: Brier score {b1 / n:.4f} against {b0 / n:.4f} for always saying the average ({n} programs)"); [print(f"  said {k[1] / k[0]:.2f}, was right {k[2] / k[0]:.2f} ({k[0]})") for _, k in sorted(bins.items())]
    json.dump({"primary": prim, "steps": steps, "improver": imp, "others": rest, "means": {f"{a}|{w}": statistics.fmean(x) for (a, w), x in v.items()}}, open(Path(folder) / "analysis.json", "w"), indent=1)
if __name__ == "__main__": print("t check", round(tail(2.262, 9), 4)); main(sys.argv[1])
