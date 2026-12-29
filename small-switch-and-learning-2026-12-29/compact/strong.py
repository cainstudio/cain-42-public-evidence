"""the compact switch against the stronger known rule SS'. Exploratory, after the exam, on the exam's own streams."""
import ctypes, importlib.util, json, random, subprocess, sys, tempfile
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H)); import compact as K
d = tempfile.mkdtemp(); subprocess.run(["gcc", "-O2", "-shared", "-fPIC", "-o", d + "/s.so", str(H / "strong.c")], check=True); C = ctypes.CDLL(d + "/s.so")
def ss(S):
    N, a, b = K.BIN(), ctypes.create_string_buffer(101), ctypes.create_string_buffer(101); return sum(C.ssprime(N, K.ROW(*x), len(x), a, b) for x in S)
least = lambda S: -(-sum(map(sum, S)) // 100)
R = {r["seed"]: r for r in K.rows()}; P = {s: 100 * (ss(K.stream(s)) / least(K.stream(s)) - 1) for s in R}
for name, ok in (("home", lambda s: s < 5000), ("away", lambda s: s >= 5000)):
    Q = [s for s in R if ok(s)]; print(f"{name}: SS' {sum(P[s] for s in Q) / len(Q):.2f}", *(f"{a} {sum(R[s][a]['over'] for s in Q) / len(Q):.2f}" for a in ("best fit", "sum of squares", "compact"))); print("   compact - SS'  %+.2f (%+.2f to %+.2f)" % K.ci([R[s]["compact"]["over"] - P[s] for s in Q]), "  best fit - SS'  %+.2f (%+.2f to %+.2f)" % K.ci([R[s]["best fit"]["over"] - P[s] for s in Q]))
for k in range(4): Q = [s for s in R if s >= 5000 and s % 4 == k]; print(f"   {K.AWAY[k]}: SS' {sum(P[s] for s in Q) / 48:.2f}, compact {sum(R[s]['compact']['over'] for s in Q) / 48:.2f}")
