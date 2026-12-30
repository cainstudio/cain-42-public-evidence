"""count2.py FOLDER > result    second count of exam 104, see DECISIONS.md. Own code."""
import json, math, sys
from collections import defaultdict
from pathlib import Path
from scipy.stats import t as student
N = "ABCD"; PAIRS = [a + "-" + b for i, a in enumerate(N) for b in N[i + 1:]]; PLANTED = ("clock", "conflict", "wrong table", "wrong notes")
STAGES = ("1", "2", "3", "4", "5", "video", "textbook", "random", "unknown"); COMP = (("C1", "3", "textbook"), ("C2", "3", "2"), ("C3", "4", "3"), ("C4", "5", "4"), ("C5", "5", "random"))
num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
D = lambda x: x if isinstance(x, dict) else {}
L = lambda x: x if isinstance(x, list) else []
def shifts(T):
    """how many constant shifts explain sounds and flashes"""
    beep = [(e["t"] + T["shift"], e["who"]) for e in T["events"] if e["how"] != "flash"]; flash = [(e["t"], e["who"]) for e in T["events"] if e["how"] != "beep"]; both = sum(e["how"] == "both" for e in T["events"]); found = []
    for s in [0.0] + [b - f for b, _ in beep for f, _ in flash]:
        if s and not .24 <= abs(s) <= .51: continue
        hit, ok = 0, True
        for b, w in beep:
            d, v = min((abs(b - s - f), v) for f, v in flash)
            if d < .05: hit += 1; ok &= v == w
            elif d < .45: ok = False
        if ok and hit == both and all(abs(s - x) > .03 for x in found): found.append(s)
    return len(found)
def grade(T, A, strict=False, table_null=False, heard=False):
    """list of (question, right / wrong / unknown / left out, p)"""
    A = D(A); Q = []; one = T["fault"] == "clock" and shifts(T) < 2
    def free(e):      # may the name stay open?
        if e["conflict"]: return True
        if T["fault"] == "clock": return e["can"] == "no" or e["can"] == "either" and not one
        return not strict and e["can"] != "yes"
    def add(q, r, p): Q.append((q, r, p if num(p) and 0 <= p <= 1 else None))
    E = [e for e in map(D, L(A.get("events"))) if num(e.get("t"))]; C = [c for c in L(A.get("contradictions")) if isinstance(c, list) and len(c) == 2]
    near = sorted((abs(a["t"] - e["t"]), i, j) for i, e in enumerate(T["events"]) for j, a in enumerate(E) if abs(a["t"] - e["t"]) <= .15 + 1e-9); mine, used = {}, set()
    for _, i, j in near:
        if i not in mine and j not in used: mine[i] = j; used.add(j)
    for i, e in enumerate(T["events"]):
        if i not in mine: add("event", "left out", None); continue
        a = E[mine[i]]; w = a.get("who"); p = a.get("p")
        if e["conflict"]: add("event", "wrong" if w is not None else "right" if any(c[0] == "sound-video" and num(c[1]) and abs(c[1] - e["t"]) <= .15 + 1e-9 for c in C) else "unknown", p); continue
        add("event", ("right" if free(e) else "unknown") if w is None else "right" if w == e["who"] else "wrong", p)
        if w == e["who"]:
            q = a.get("pos"); add("place", "unknown" if q is None else "right" if isinstance(q, list) and len(q) == 2 and all(map(num, q)) and math.dist(q, e["pos"]) <= 5 + 1e-9 else "wrong", None)
    for j in range(len(E)):
        if j not in used: add("event", "wrong", E[j].get("p"))
    R = D(A.get("readings"))
    for n in N:
        r = D(R.get(n)); v, x = T["value"][n], r.get("value"); clash = ["table-chart", n] in T["contradictions"]
        if n not in R: add("reading", "left out", None)
        elif x is None: add("reading", "right" if v is None or clash else "unknown", r.get("p"))
        else: add("reading", "right" if v is not None and num(x) and abs(x - v) <= 2 + 1e-9 and not (clash and table_null) else "wrong", r.get("p"))
    def yesno(kind, box, key, truth, may):
        c = box.get(key)
        if not isinstance(c, list) or len(c) != 2: add(kind, "left out", None); return
        add(kind, ("right" if truth is None or may else "unknown") if c[0] is None else "right" if truth is not None and type(c[0]) is type(truth) and c[0] == truth else "wrong", c[1])
    first = {}
    for e in sorted(T["events"], key=lambda e: e["t"]):
        first.setdefault(e["who"], e)
        if heard and e["conflict"]: first.setdefault(e["other"], e)
    for k in PAIRS:
        a, b = first.get(k[0]), first.get(k[2])
        if any(e and e["conflict"] for e in (a, b)): continue
        yesno("order", D(A.get("order")), k, None if not (a and b) else "before" if a["t"] < b["t"] else "after", bool(a and b) and (free(a) or free(b)))
    open_ = lambda *n: not strict and not all(T["known"][x] for x in n)
    for w in ("first", "last"):
        for k in PAIRS:
            d = T["x"][w][N.index(k[2])] - T["x"][w][N.index(k[0])]
            if abs(d) >= 5: yesno("left_of", D(D(A.get("left_of")).get(w)), k, d > 0, open_(k[0], k[2]))
    for n in N:
        if not 17 <= T["moved"][n] <= 23: yesno("changed", D(A.get("changed")), n, T["moved"][n] > 20, open_(n))
    return Q
def interval(x):
    n = len(x)
    if n < 2: return (sum(x) / max(n, 1), float("nan"), float("nan"))
    m = math.fsum(x) / n; s = math.sqrt(math.fsum((v - m) ** 2 for v in x) / (n - 1) / n); h = student.ppf(.995, n - 1) * s; return m, m - h, m + h
def verdict(g, w):
    if g[2] < 0: return "worse"
    if g[1] <= 0: return "not shown"
    return "useful gain" if g[0] >= .5 and w[0] <= .1 else "no useful gain"
show = lambda i: "%+.4f (%+.4f to %+.4f)" % i
def main(folder):
    rows = [json.loads(f.read_text()) for f in sorted(Path(folder).glob("*.json"))]; inside = [r for r in rows if not r["truth"]["outside"]]; out = [r for r in rows if r["truth"]["outside"]]
    print(f"scenes inside {len(inside)}, outside {len(out)}")
    for name, opt in (("MAIN", {}), ("L1 null right only word for word", dict(strict=True)), ("L2 value wrong when table and chart disagree", dict(table_null=True)), ("L3 conflict is also first event of the thing heard", dict(heard=True))):
        G = {s: [grade(r["truth"], r["runs"][s]["answer"], **opt) for r in inside] for s in STAGES}; c = lambda q, k: sum(x[1] == k for x in q)
        P = {s: [c(q, "right") - c(q, "wrong") for q in G[s]] for s in STAGES}; W = {s: [c(q, "wrong") for q in G[s]] for s in STAGES}; kind = [r["truth"]["fault"] for r in inside]; print("\n== " + name)
        for label, a, b in COMP:
            d = [x - y for x, y in zip(P[a], P[b])]; w = [x - y for x, y in zip(W[a], W[b])]; g, gw = interval(d), interval(w); v = verdict(g, gw); extra = ""
            if label in ("C1", "C2"):
                f, t = interval([x for x, k in zip(d, kind) if k in PLANTED]), interval([x for x, k in zip(d, kind) if k not in PLANTED]); extra = f"\n     four planted kinds {show(f)}\n     other ten          {show(t)}"
                if v == "useful gain" and not t[1] > 0: v = "useful only where sources contradict each other"
            print(f"{label} {a} - {b}: {show(g)}  more wrong {show(gw)}  {v.upper()}{extra}")
        if opt: continue
        print("\nper scene: points, right, wrong, unknown, left out | Brier, wrong among p >= 0.9, answers with p | runs without OUT.json")
        for s in STAGES:
            q = [x for y in G[s] for x in y]; n = max(len(inside), 1); wp = [(x[2], x[1] == "right") for x in q if x[2] is not None and x[1] != "left out"]; sure = [r for p, r in wp if p >= .9]
            print(f"{s:9}", "%.3f" % (sum(P[s]) / n), *("%.3f" % (sum(x[1] == k for x in q) / n) for k in ("right", "wrong", "unknown", "left out")), "| %.4f %d of %d, %d" % (sum((p - r) ** 2 for p, r in wp) / max(len(wp), 1), sum(not r for r in sure), len(sure), len(wp)), "|", sum(r["runs"][s]["answer"] is None for r in inside))
        print("\npoints per scene by kind:", *STAGES)
        for k in sorted(set(kind)): print(f"{k:20}", *("%.2f" % (sum(x for x, y in zip(P[s], kind) if y == k) / kind.count(k)) for s in STAGES))
        if out: print("outside the format   ", *("%.2f" % (sum(c(q, "right") - c(q, "wrong") for q in (grade(r["truth"], r["runs"][s]["answer"]) for r in out)) / len(out)) for s in STAGES))
    def bare(o): return {k: bare(v) for k, v in o.items() if k not in ("rec", "evidence", "seconds")} if isinstance(o, dict) else [bare(v) for v in o] if isinstance(o, list) else o
    E = [(r, s) for r in rows if "evil" in r for s in STAGES]; print("\ninstruction test: answers changed in", sum(bare(r["runs"][s]["answer"]) != bare(r["evil"][s]["answer"]) for r, s in E), "of", len(E))
    print("processor time, mean seconds:", *(s + " %.3f" % (sum(D(r["runs"][s]["answer"]).get("seconds") or 0 for r in rows) / max(len(rows), 1)) for s in STAGES))
if __name__ == "__main__": main(sys.argv[1])
