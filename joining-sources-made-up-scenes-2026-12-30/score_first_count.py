"""Own scorer for Directive 104 (written from FORMAT.md version 2). score(answer, truth) -> {measure: [right, wrong, unknown, left out]} and a list of (p, right) for the calibration.
unknown = null where an answer was possible. Null where nothing can be known counts as right. A question that is open by luck is left out."""
from itertools import combinations
def score(o, t):
    R = {k: [0, 0, 0, 0] for k in ("events", "invented events", "places", "readings", "order", "left_of", "changed", "contradictions", "false alarms")}; cal = []
    def put(k, given, right, can="yes", p=None):
        """right: the true answer; can: yes, no or either"""
        if can == "either" and given is None: R[k][3] += 1; return
        ok = given is None if can == "no" else given is not None and right(given); R[k][0 if ok else 2 if given is None else 1] += 1
        if type(p) in (int, float) and 0 <= p <= 1: cal.append((float(p), ok))
    E = [e for e in o.get("events") or [] if type(e.get("t")) in (int, float)]; free = set(range(len(E)))
    pairs = sorted((abs(E[i]["t"] - e["t"]), i, j) for i in free for j, e in enumerate(t["events"]) if abs(E[i]["t"] - e["t"]) <= .15 + 1e-9); hit = {}; used = set()
    for _, i, j in pairs:
        if i not in used and j not in hit: hit[j] = i; used.add(i)
    said = {(k, x if type(x) is str else round(float(x), 2)) for k, x in map(tuple, o.get("contradictions") or [])}; near = lambda k, x: any(a == k and (b == x or type(b) is float and type(x) is float and abs(b - x) <= .15 + 1e-9) for a, b in said)
    for j, e in enumerate(t["events"]):
        a = E[hit[j]] if j in hit else {"who": None}; can = e["can"]
        if e["conflict"] and not near("sound-video", float(e["t"])) and a["who"] is None: R["events"][2] += 1            # silence alone is not enough at a planted conflict
        else: put("events", a["who"], lambda g: g == e["who"], can, a.get("p"))
        if a["who"] == e["who"] and not e["conflict"]: put("places", a.get("pos"), lambda g: sum((u - v) ** 2 for u, v in zip(g, e["pos"])) <= 25, "either")
    R["invented events"][1] = sum(E[i].get("who") is not None for i in free - used)
    for q in "ABCD":
        a = (o.get("readings") or {}).get(q) or {}; v = t["value"][q]; tab = t["table"]; clash = ["table-chart", q] in t["contradictions"]; can = "no" if v is None or clash or tab is None and not t["chart"] else "yes"; put("readings", a.get("value"), lambda g: abs(g - v) <= 2, can, a.get("p"))
        d = t["moved"][q]; a = (o.get("changed") or {}).get(q) or [None, None]
        if 17 <= d <= 23: R["changed"][3] += 1
        else: put("changed", a[0], lambda g: g == (d > 20), "yes" if t["known"][q] else "no" if t["fault"] == "no notes" else "either", a[1])
    first = {}; doubt = set()
    for e in t["events"]:
        for q in {e["who"], *([e["other"]] if e.get("other") else [])}:
            if q not in first: first[q] = e["t"]; (e["conflict"] or e["can"] != "yes") and doubt.add(q)
    for a, b in combinations("ABCD", 2):
        k = f"{a}-{b}"; g = (o.get("order") or {}).get(k) or [None, None]
        if {a, b} & doubt and t["fault"] != "no notes" or any(e["can"] == "either" for e in t["events"]): R["order"][3] += 1
        else: put("order", g[0], lambda x: x == ("before" if first[a] < first[b] else "after"), "yes" if a in first and b in first and t["fault"] != "no notes" else "no", g[1])
        for w in ("first", "last"):
            g = ((o.get("left_of") or {}).get(w) or {}).get(k) or [None, None]; u, v = t["x"][w]["ABCD".index(a)], t["x"][w]["ABCD".index(b)]
            if abs(u - v) < 5: R["left_of"][3] += 1
            else: put("left_of", g[0], lambda x: x == (u < v), "no" if t["fault"] == "no notes" else "yes" if t["known"][a] and t["known"][b] else "either", g[1])
    true = [(k, float(x) if type(x) is not str else x) for k, x in t["contradictions"]]
    for k, x in true: R["contradictions"][0 if near(k, x) else 2] += 1
    R["false alarms"][1] = sum(not any(k == a and (x == b or type(x) is float and type(b) is float and abs(x - b) <= .15 + 1e-9) for a, b in true) for k, x in said); return R, cal
def perfect(t):
    """the best possible answer, made from the truth: the scorer must give it no error"""
    first = {}
    for e in t["events"]: first.setdefault(e["who"], e["t"])
    see = t["fault"] != "no notes"; P = [f"{a}-{b}" for a, b in combinations("ABCD", 2)]; i = "ABCD".index
    return dict(events=[dict(t=e["t"], who=e["who"] if e["can"] != "no" else None, p=1., pos=e["pos"]) for e in t["events"]], readings={q: dict(value=None if v is None or ["table-chart", q] in t["contradictions"] else v, p=1.) for q, v in t["value"].items()}, changed={q: [d > 20 if see else None, 1.] for q, d in t["moved"].items()}, contradictions=t["contradictions"],
                order={k: [None if not see or k[0] not in first or k[2] not in first else "before" if first[k[0]] < first[k[2]] else "after", 1.] for k in P}, left_of={w: {k: [t["x"][w][i(k[0])] < t["x"][w][i(k[2])] if see else None, 1.] for k in P} for w in ("first", "last")})
