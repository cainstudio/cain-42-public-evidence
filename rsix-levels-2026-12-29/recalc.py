"""Recalculates the RSI-X numbers from the stored scores. Python only, no network."""
import io, sys
SHOWN, sys.stdout = sys.stdout, io.StringIO()        # keep the output, to compare it at the end
import json
from pathlib import Path
H = Path(__file__).parent; L = lambda n: json.loads((H / n).read_text()); m = lambda x: sum(x) / len(x)
G = L("generational_comparison.json"); q = [m(g["per_seed"]) for g in G]; assert all(abs(a - g["mean_quality"]) < 1e-9 for a, g in zip(q, G))
print("steps G1 to G5:", " ".join(f"{b - a:+.4f}" for a, b in zip(q, q[1:])), " total", f"{q[5] - q[0]:+.4f}")
print("steps above zero:", sum(b - a > 1e-12 for a, b in zip(q, q[1:])), "of 5")
S = L("second_order.json"); d = [b - a for a, b in zip(S["g0_yields"], S["g5_yields"])]; assert abs(m(d) - S["delta_mean"]) < 1e-9
print(f"G5 policy minus G0 policy, equal compute: {m(d):+.4f}, stored 95% interval [{S['ci95_lo']:+.4f}, {S['ci95_hi']:+.4f}], better in {sum(x > 0 for x in d)} of {len(d)}")
for n in ("frozen_policy_ablation", "no_inheritance_ablation"): print(n, " ".join(f"{x['sealed_mean_quality']:.3f}" for x in L(n + ".json")))
C = L("random_search_control.json"); assert abs(m(C["per_seed_scores"]) - C["mean"]) < 1e-9; print(f"random search {C['mean']:.3f}")
T = L("transfer_results.json"); print("new split and budget, G0 to G5:", " ".join(f"{x['transfer_mean_quality']:.3f}" for x in T["g_scores"]), f"random {T['random_control_mean']:.3f}")
TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "recalc.txt").read_text(): sys.exit("the output differs from recalc.txt")
