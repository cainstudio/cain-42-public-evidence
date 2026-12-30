"""Second check, plain Python without numpy: reads the records again, draws its own exams (other random generator), applies the two rules and the fixed exam at the main price."""
import io, sys
SHOWN, sys.stdout = sys.stdout, io.StringIO()        # keep the output, to compare it at the end
import gzip, json, math, random, statistics as St
from collections import defaultdict
S = json.load(open("SETTINGS.json")); P = S["prior"]; c = .0003; lo, hi, start, top, z = S["price"]["0.0003"]["bound"]; nf = S["price"]["0.0003"]["fixed"][0]; assert S["price"]["0.0003"]["fixed"][1] == "belief"
Phi = lambda u: .5 * math.erfc(-u / math.sqrt(2)); rnd = random.Random("d45/second")
def worth(a, v, s, left):
    b = -1
    for k in (4, 8, 16, 32, 64, 92):
        if k <= left: sd = v / math.sqrt(v + s / k); u = a / sd; b = max(b, sd * math.exp(-u * u / 2) / math.sqrt(2 * math.pi) + a * Phi(u) - max(a, 0) - c * k)
    return b
def one(d):
    g = sum(d) / 24; x = []; r = {}
    while len(r) < 3:
        x += [rnd.choice(d) for _ in range(4)]; n = len(x); m = sum(x) / n; q = sum((y - m) ** 2 for y in x)
        t = m / math.sqrt(max(q / (n - 1) / n, 1e-12)); s = (P["nu"] * P["s2"] + q) / (P["nu"] + n - 1); w = 1 / P["tau2"] + n / s; a = (P["mu"] / P["tau2"] + n * m / s) / w
        if "voi" not in r and (n == 96 or worth(a, 1 / w, s, 96 - n) <= 0): r["voi"] = (g if a > 0 else 0) - c * n
        if n == nf: r["fixed"] = (g if a > 0 else 0) - c * n
        if "limits" not in r and n >= start and (t < lo or t > hi or n == top): r["limits"] = (g if t > hi or (t >= lo and t > z) else 0) - c * n
    return r
for folder in ("fusion1", "pilot2"):
    T = defaultdict(lambda: defaultdict(list))
    for name, D in json.load(gzip.open(f"records/{folder}.json.gz")):               # public copy: the differences themselves
        seed = [p for p in name.split("-") if p.isdigit()][0]
        for d in rnd.sample(D, min(10, len(D))):
            for _ in range(8):
                for k, v in one(d).items(): T[seed][k].append(v)
    for o in ("fixed", "limits"):
        x = [St.mean(t["voi"]) - St.mean(t[o]) for t in T.values()]; print(f"{folder}: value of information - {o}: {St.mean(x):+.4f}, standard error {St.stdev(x) / math.sqrt(len(x)):.4f}, better in {sum(v > 0 for v in x)} of {len(x)} seeds")
TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "second.txt").read_text(): sys.exit("the output differs from second.txt")
