"""Tests of the W29 exam program with made-up series. python3 test_w29.py"""
import json, sys, tempfile, time
from pathlib import Path
import numpy as np
import w29 as W, newsets as N
bad = 0; g = np.random.default_rng(2); fixed = json.loads(W.FIX.read_text())
def ok(n, c):
    global bad; print("ok  " if c else "FAIL", n, flush=True); bad += not c
for f in N.SEASON:                                                           # shortest and long series of every frequency
    m, h = N.SEASON[f], N.AHEAD[f]; n0 = N.BEFORE[f] + 3 * h; t = time.time()
    s = [(f"s{i}", 20 + 3 * np.sin(np.arange(n) * 2 * np.pi / max(m, 2)) + np.cumsum(g.standard_normal(n)) * .2) for i, n in enumerate([n0] * 5 + [400] * 5)]; e, r, *_ = W.record(s, f, fixed)
    ok(f"{f}: all 15 ways give a finite error ({time.time()-t:.1f} s for 10 series)", len(e) == 15 and np.isfinite(list(e.values())).all() and 0 <= r <= 1)
f = "monthly"; s = [(f"s{i}", 20 + g.standard_normal(100)) for i in range(10)]; h = 12; seen = []; old = W.methods.basic
def spy(y, m, k): seen.append(len(y)); return old(y, m, k)
W.methods.basic = spy; W.record(s, f, fixed); W.methods.basic = old; ok("methods get only the values before each start (64, 76, 88 of 100)", sorted(set(seen)) == [64, 76, 88])
z = [(n, np.r_[y[:88], y[88:] + 1000]) for n, y in s]; P1 = W.methods.pooled([y[:88] for _, y in s], 12, 12, 15); P2 = W.methods.pooled([y[:88] for _, y in z], 12, 12, 15); ok("other future, same forecasts", np.allclose(P1, P2))
F = np.zeros((1, 7, 2)); F[0] = np.arange(7)[:, None]; D = W.ways(F, dict(fixed, **{"shares from 7 old sets": [0, 0, 0, 0, 1, 0, 1]})); ok("mixtures by hand: mean 3, season 3.5, best equal subset (3+4+6)/3, shares (4+6)/2", D["plain mean"][0][0, 0] == 3 and abs(D["mean of the methods that know the season"][0][0, 0] - 3.5) < 1e-9 and abs(D["best equal subset on the old sets"][0][0, 0] - 13/3) < 1e-9 and D["shares from 7 old sets"][0][0, 0] == 5)
line = [(f"l{i}", 5. + i + np.arange(100) * (1 + i)) for i in range(10)]; e, *_ = W.record(line, "monthly", fixed); ok("straight lines: last value has error (mean step 6.5) / 12 of the scale = 0.5417", abs(e["last value"] - 6.5 / 12) < 1e-9); ok("straight lines: smoothing with trend is nearly exact", e["smoothing + trend"] < .02)
T = Path(tempfile.mkdtemp())
def put(i, src, a, b): (T / f"{i}.json").write_text(json.dumps({"report": {"source": src, "record": i}, "bounded": {r: (a - b) / (a + b) for r in W.RIVALS}, "largest share of one series": {W.MAIN: .1}, "error": {W.MAIN: a, **{r: b for r in W.RIVALS}}, "in range": .8}))
put(1, "M4", .9, 1.); put(2, "M4", 1.1, 1.); put(3, "X", .8, 1.); put(4, "Y", 1.1, 1.); o, i = W.count(sorted(T.glob("*.json"))); b, n, d, lo, hi, k = o[0]
ok("four records, three sources: mean of 0, -20, +10 is -3.33; interval by hand +-37.9", n == 3 and abs(d + 10/3) < 1e-9 and abs(hi - d - 4.3027 * np.std([0, -20, 10], ddof=1) / 3**.5) < .1 and k == 1); print(f"     {d:.2f} ({lo:.1f} to {hi:.1f})")
q, big = W.bounded(sorted(T.glob("*.json"))); hand = np.mean([(-.1/1.9 + .1/2.1) / 2, -.2/1.8, .1/2.1]); ok("second line by hand, sources again as unit", abs(q["Theta"][1] - hand) < 1e-9 and q["Theta"][0] == 3 and q["Theta"][4] == 2)
ok("a gain only if both lines agree", W.word(-3, -.1) == "gain in both lines" and "no gain" in W.word(-3, .1) and "no gain" in W.word(3, -.1) and "no gain" in W.word(0, 0) and "loss" in W.word(1, .1))
u = [(f"s{i}", 50 + 5*np.sin(np.arange(400)*2*np.pi/7) + np.cumsum(g.standard_normal(400))) for i in range(99)]; late = np.zeros(400); late[352] = 1; late[372:] = np.arange(28) * 100.; a = W.record(u, "daily", fixed); b = W.record(u + [("late", late)], "daily", fixed); k = W.RIVALS[0]
ok("the checker's odd series: the mean explodes, the second line hardly moves, the odd one is named", b[0][W.MAIN] > 50 * a[0][W.MAIN] and all(abs(a[2][r] - b[2][r]) < .025 for r in W.RIVALS) and b[3][W.MAIN] > .9 and a[3][W.MAIN] < .1); print(f"     mean {a[0][W.MAIN]:.2f} to {b[0][W.MAIN]:.1f}; second line {a[2][k]:+.4f} to {b[2][k]:+.4f}; largest share {a[3][W.MAIN]:.2f} to {b[3][W.MAIN]:.2f}")
x = [(f"x{i}", 20 + np.cumsum(g.standard_normal(1000)) * .2) for i in range(5)]; t = time.time(); W.record(x, "hourly", fixed); print(f"     5 long hourly series: {time.time()-t:.1f} s, so 200 take about {40*(time.time()-t)/60:.1f} min")
try: N.go(); ok("run is locked", False)
except SystemExit: ok("run is locked without frozen plans", True)
print("all passed" if not bad else "failed"); sys.exit(bool(bad))
