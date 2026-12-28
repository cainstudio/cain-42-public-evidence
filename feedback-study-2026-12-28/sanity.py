"""python3 sanity.py OUT [N]: a second, plain packer without the C code repeats N home and foreign scores."""
import json, math, random, sys
import scale, search as S
def val(p, item, room, cap):
    v = lambda q: val(q, item, room, cap); k = p[0]
    if k == "c": return p[1]
    if k in ("item", "room", "left", "cap"): return {"item": item, "room": room, "left": room - item, "cap": cap}[k]
    a = v(p[1])
    if k in ("abs", "sq", "sqrt", "exp"): return {"abs": abs(a), "sq": a * a if abs(a) < 1e154 else math.inf, "sqrt": math.sqrt(abs(a)), "exp": math.exp(max(-30, min(30, a)))}[k]
    b = v(p[2])
    if k == "/": return a / (1e-9 if abs(b) < 1e-9 else b)
    return {"+": a + b, "-": a - b, "*": a * b, "max": max(a, b), "min": min(a, b), "<": float(a < b)}[k]
def clean(x): return -1e300 if x != x else max(-1e300, min(1e300, x))
def pack(p, inst, cap):
    total, memo = 0, {}
    def f(i, r):
        if (i, r) not in memo: memo[i, r] = clean(val(p, float(i), float(r), float(cap)))
        return memo[i, r]
    for x in inst:
        rooms = {}
        for i in map(int, x):
            c = sorted([r for r, n in rooms.items() if n and r >= i] + [cap]); r = max(c, key=lambda r: (f(i, r), -r))
            if r == cap: total += 1
            else: rooms[r] -= 1
            if r > i: rooms[r - i] = rooms.get(r - i, 0) + 1
    return total
if __name__ == "__main__":
    R = [json.loads(l) for l in open(sys.argv[1] + "/rows.jsonl")]; R = [x for x in R if x["part"] == "compute"]; g = random.Random(1); bad = n = 0
    for x in g.sample(R, min(int(sys.argv[2]) if len(sys.argv) > 2 else 6, len(R))):
        y = x["levels"][-1]; seed = scale.BASE + x["task"]; M = {"home": S.hidden(x["world"], seed)} | {k: scale.Foreign(k, S.HOLD + seed) for k in scale.FOREIGN}
        for k, m in M.items():
            got = pack(y["program"], m.inst, m.cap) / m.low - 1; want = y["hidden"] if k == "home" else y["foreign"][k]; n += 1; bad += abs(got - want) > 1e-12
            print(x["world"], x["task"], k, "best fit", round(100 * m(S.FIXED["best fit"])[0], 2), "winner", round(100 * want, 2), "again", round(100 * got, 2))
    print("scores repeated", n, "different", bad)
