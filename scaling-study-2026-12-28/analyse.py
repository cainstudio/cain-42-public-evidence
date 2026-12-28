"""python3 analyse.py OUT      The planned analysis. The unit is the task: both home worlds are averaged first."""
import json, statistics as st, sys
from pathlib import Path
import numpy as np
from scipy import stats
o = Path(sys.argv[1]); R = [json.loads(l) for l in open(o / "rows.jsonl")]
C = {(x["world"], x["task"]): x for x in R if x["part"] == "compute"}; W = sorted({k[0] for k in C}); T = sorted({k[1] for k in C}); L = [y["level"] for y in C[W[0], T[0]]["levels"]]; U = L[2]
at = lambda x, l: next(y for y in x["levels"] if y["level"] == l)
own = lambda w, t, l: at(C[w, t], l)["hidden"]
far = lambda w, t, l: st.mean(at(C[w, t], l)["foreign"].values())
base = lambda w, t: st.mean(C[w, t]["best_fit_foreign"].values())
streams = {(x["world"], x["task"], x["stream"]): x for x in R if x["part"] == "split"} | {(w, t, 0): C[w, t] for w in W for t in T}
def split(w, t, k):          # k separate searches with 8U/k candidates each; the best one ON TRAINING DATA is taken
    return min((at(streams[w, t, s], 8 * U // k) for s in range(k)), key=lambda y: y["train"])["hidden"]
exam = {(x["world"], x["task"], x["instances"]): x["levels"][0]["hidden"] for x in R if x["part"] == "exam"} | {(w, t, 4): own(w, t, 4 * U) for w in W for t in T}
def say(f, worlds=None):
    d = np.array([100 * st.mean(f(w, t) for w in (worlds or W)) for t in T]); g = np.random.default_rng(1); b = d[g.integers(0, len(d), (10000, len(d)))].mean(1)
    return {"mean": round(d.mean(), 4), "low": round(np.quantile(b, .025), 4), "high": round(np.quantile(b, .975), 4), "median": round(float(np.median(d)), 4), "better": int((d > 0).sum()), "worse": int((d < 0).sum()), "p": float(stats.wilcoxon(d).pvalue) if d.any() else 1.0}
main = {"P1 more compute, home world (16 against 1)": lambda w, t: own(w, t, U) - own(w, t, 16 * U),
        "P2 a doubling brings less later (1 to 4, minus 4 to 16)": lambda w, t: ((own(w, t, U) - own(w, t, 4 * U)) - (own(w, t, 4 * U) - own(w, t, 16 * U))) / 2,
        "P3 transfer: result of 16 against best fit, foreign worlds": lambda w, t: base(w, t) - far(w, t, 16 * U),
        "P4 more compute, foreign worlds (16 against 1)": lambda w, t: far(w, t, U) - far(w, t, 16 * U),
        "P5 eight separate searches against one, equal compute": lambda w, t: split(w, t, 1) - split(w, t, 8),
        "P6 four times as careful an exam, equal compute": lambda w, t: exam[w, t, 4] - exam[w, t, 16]}
M = {k: say(f) for k, f in main.items()}; worst = 0.0
for i, (k, c) in enumerate(sorted(M.items(), key=lambda kv: kv[1]["p"])):
    worst = max(worst, min(1.0, c["p"] * (len(M) - i))); c["p_holm"] = worst
    c["verdict"] = "NOT SHOWN" if worst >= .05 else "MIXED" if c["mean"] * c["median"] <= 0 else "YES" if c["mean"] > 0 else "NO, THE OPPOSITE"
X = {"curve": {}, "worlds": {}, "foreign by world, 16 against best fit": {}, "splits against one search": {}, "exam size against 4 instances": {}}
for i, l in enumerate(L):
    c = X["curve"][str(l)] = {"home waste %": round(100 * st.mean(own(w, t, l) for w in W for t in T), 3), "home waste on training data %": round(100 * st.mean(at(C[w, t], l)["train"] for w in W for t in T), 3), "foreign waste %": round(100 * st.mean(far(w, t, l) for w in W for t in T), 3), "foreign waste, median %": round(100 * st.median(far(w, t, l) for w in W for t in T), 3), "kinds kept": round(st.mean(at(C[w, t], l)["cells"] for w in W for t in T), 1), "changes from start to winner": round(st.mean(at(C[w, t], l)["generation"] for w in W for t in T), 1)}
    if i:
        p = L[i - 1]; pairs = [(w, t) for w in W for t in T if at(C[w, t], l)["program"] != at(C[w, t], p)["program"]]; c["gain of this doubling, home"] = say(lambda w, t: own(w, t, p) - own(w, t, l)); c["gain of this doubling, foreign"] = say(lambda w, t: far(w, t, p) - far(w, t, l))
        c["winner replaced"], c["of these worse at home on new tasks"], c["better at home but worse in foreign worlds"] = len(pairs), sum(own(*k, l) > own(*k, p) for k in pairs), sum(own(*k, l) < own(*k, p) and far(*k, l) > far(*k, p) for k in pairs)
X["collapses: winners at least 20 points worse than best fit"] = {str(l): {"in any foreign world": sum(any(v - C[w, t]["best_fit_foreign"][n] > .2 for n, v in at(C[w, t], l)["foreign"].items()) for w in W for t in T), "of": len(W) * len(T)} for l in L}
for w in W: X["worlds"][w] = {k: say(f, [w]) for k, f in main.items()} | {"best fit home waste %": round(100 * st.mean(C[w, t]["best_fit"] for t in T), 3)}
for n in C[W[0], T[0]]["best_fit_foreign"]:
    X["foreign by world, 16 against best fit"][n] = {"from " + w: say(lambda a, t: C[a, t]["best_fit_foreign"][n] - at(C[a, t], 16 * U)["foreign"][n], [w]) for w in W}
for k in (2, 4, 8): X["splits against one search"][str(k)] = say(lambda w, t: split(w, t, 1) - split(w, t, k))
for k in (1, 16, 64): X["exam size against 4 instances"][str(k)] = say(lambda w, t: exam[w, t, 4] - exam[w, t, k])
I = {}
for x in R:
    if x["part"] == "improver": I.setdefault(x["improver"], {})[x["task"]] = x
late = {l: [round(100 * st.mean(own("weibull", t, l) - at(x, l)["hidden"] for t, x in q.items()), 3) for q in I.values()] for l in L[:-1]} if I else {}
X["improved improvers against the first one, by compute (weibull)"] = {str(l): {"per improver": d, "mean": round(st.mean(d), 3)} for l, d in late.items()}
X["cpu seconds"] = {p: round(sum(x["cpu_seconds"] for x in R if x["part"] == p)) for p in ("compute", "split", "exam", "improver")}
(o / "analysis.json").write_text(json.dumps({"tasks": len(T), "main": M, "secondary_no_correction": X}, indent=1))
for k, c in M.items(): print(f"{k}: mean {c['mean']:+.3f} [{c['low']:+.3f}, {c['high']:+.3f}], median {c['median']:+.3f}, {c['better']}:{c['worse']}, Holm p={c['p_holm']:.3g} {c['verdict']}")
print(json.dumps(X, indent=1))
