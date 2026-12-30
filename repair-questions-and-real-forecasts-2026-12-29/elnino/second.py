"""second count: own integration of the printed equations, own errors; 3 months ahead described; by phase"""
import io, sys
SHOWN, sys.stdout = sys.stdout, io.StringIO()        # keep the output, to compare it at the end
import json, math, os, re, statistics as st
H = os.path.dirname(os.path.abspath(__file__)); R = [json.loads(l) for l in open(H + "/rows.jsonl")]; eq = json.load(open(H + "/model.json"))["equations"][0]
T = {}; W = {}
for l in open(H + "/nino.txt"):
    if l[0] in "12": T[int(l[:4]), int(l[4:8])] = float(l.split()[-1])
for l in open(H + "/wwv.txt"):
    if re.match(r"\d{6} ", l): W[int(l[:4]), int(l[4:6])] = float(l.split()[2]) / 1e14
code = [compile(re.sub(r"(\d)\*?([TW])", r"\1*\2", x.split("=")[1]).strip(), "eq", "eval") for x in eq.split(";")]
def rhs(s): g = {"T": s[0], "W": s[1]}; return [eval(c, g) for c in code]
add = lambda y, m, k: (y + (m - 1 + k) // 12, (m - 1 + k) % 12 + 1); worst = 0; bad = 0
for x in R:
    y, m = divmod(x["start"], 100); s = [T[y, m], W[y, m]]; bad += T[add(y, m, x["lead"])] != x["truth"]
    for _ in range(x["lead"] * 50): a = rhs(s); b = rhs([u + v / 100 for u, v in zip(s, a)]); s = [u + v / 50 for u, v in zip(s, b)]
    worst = max(worst, abs(s[0] - x["found"]))
print(len(R), "forecasts; truth different", bad, "; largest difference of a forecast made again from the rounded equations", round(worst, 3), "degrees")
for k in (3, 6, 9):
    Q = [x for x in R if x["lead"] == k]; E = lambda x, a: abs(x[a] - x["truth"]); B = {}
    for a in ("fades away", "similar past", "straight line"):
        B = {}; [B.setdefault(x["start"] // 200, []).append(E(x, "found") - E(x, a)) for x in Q]; n = sum(map(len, B.values())); m = sum(map(sum, B.values())) / n; g = len(B); se = math.sqrt(sum((sum(v) - m * len(v)) ** 2 for v in B.values()) * g / (g - 1)) / n; print(f"  {k} months, found - {a}: {m:+.3f} ({m - 2.63 * se:+.3f} to {m + 2.63 * se:+.3f}), blocks {g}, better in {sum(sum(v) < 0 for v in B.values())}")
TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "second.txt").read_text(): sys.exit("the output differs from second.txt")
