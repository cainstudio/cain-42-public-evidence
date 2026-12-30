"""Room check on the OPEN half: strong usual methods, their plain mean, and what perfect choices afterwards would bring. python3 room.py SET... ; python3 room.py count"""
import sys, numpy as np
from series import SETS, load
from methods import basic, pooled
NAMES = ["last value", "last season", "last value + season", "smoothing", "smoothing + trend", "Theta", "pooled regression"]; ORIG = 5
def run(s):
    m, h = SETS[s]; D, _ = load(s); need = max(2*m, 24) + h if m == 12 else 60; k = [n for n, v in D.items() if len(v) >= need + h * (ORIG - 1)]; F = np.zeros((len(k), ORIG, len(NAMES), h)); Y = np.zeros((len(k), ORIG, h)); S = np.zeros((len(k), ORIG)); L = 15 if m == 12 else 10
    for o in range(ORIG):                       # origins 0 (oldest) to 4 (newest), one horizon apart
        cut = h * (ORIG - o); P = [D[n][:len(D[n]) - cut] for n in k]; R = pooled(P, m, h, L)
        for i, y in enumerate(P):
            b = basic(y, m, h); F[i, o] = [b[x] for x in NAMES[:-1]] + [R[i]]; e = len(D[k[i]]) - cut; Y[i, o] = D[k[i]][e:e+h]; g = m if len(y) > 2*m or m == 12 else 1; S[i, o] = abs(y[g:] - y[:-g]).mean()
    ok = (S > 1e-9).all(1); np.savez(f"raw/room_{s}.npz", F=F[ok], Y=Y[ok], S=S[ok]); print(s, "used", ok.sum(), "of", len(D), flush=True)
def count():
    g = np.random.default_rng(0); tot = {}
    print("mean scaled error (MASE), origins 2 to 4 (0 and 1 are kept for learning weights); less is better\n" + f"{'':20}" + "".join(f"{n[:13]:>14}" for n in NAMES) + f"{'plain mean':>12}{'median':>8}{'| best of set':>14}{'best per series and origin, afterwards':>40}")
    for s in SETS:
        z = np.load(f"raw/room_{s}.npz"); F, Y, S = z["F"], z["Y"], z["S"]; E = lambda f: abs(f - Y[:, 2:]).mean(-1) / S[:, 2:]
        e = np.stack([E(F[:, 2:, i]) for i in range(len(NAMES))], -1); mean = E(F[:, 2:].mean(2)); med = E(np.median(F[:, 2:], 2)); tot[s] = (e, mean, med)
        print(f"{s:20}" + "".join(f"{x:14.3f}" for x in e.mean((0, 1))) + f"{mean.mean():12.3f}{med.mean():8.3f}{e.mean((0,1)).min():14.3f}{e.min(-1).mean():40.3f}")
if __name__ == "__main__": count() if sys.argv[1] == "count" else [run(s) for s in sys.argv[1:]]
