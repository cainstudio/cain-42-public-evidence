"""Directive 110, room check (exploratory). MADE-UP rules, no language model, no free text. Does the meaning survive a chain of translations?
A message is a rule (conditions with and / or), a sureness, a kind of knowledge, sources and an end date. Every step REALLY writes it in another form and the next step reads it again.
chain.py MESSAGES SEED"""
import sys, re, json, random, itertools, hashlib
Q = {"pressure": ("Pa", {"Pa": 1, "bar": 1e5, "psi": 6894.757}), "flow": ("m3/s", {"m3/s": 1, "l/min": 1/60000}), "speed": ("m/s", {"m/s": 1, "km/h": 1/3.6}), "length": ("m", {"m": 1, "ft": .3048}), "current": ("A", {"A": 1, "mA": 1e-3})}
OPS = ["<", "<=", ">", ">="]; WORDS = {"<": "below", "<=": "at most", ">": "above", ">=": "at least"}; KIND = ["observed", "inferred", "assumed"]; SIZE = dict(pressure=3e5, flow=.002, speed=20, length=12, current=3)
num = lambda x: f"{x:.6g}"                                                   # rounding to six digits is harmless by definition
def make(r):
    q = r.sample(list(Q), r.randint(3, 5)); c = [("c", x, r.choice(OPS), float(num(SIZE[x] * r.uniform(.3, 2)))) for x in q]; j = r.choice(["and", "or"]); k = r.randint(2, len(c) - 1)
    t = (j, *c[:k-1], ("or" if j == "and" else "and", *c[k-1:]))
    return dict(rule=t, sure=round(r.uniform(.5, .99), 2), kind=r.choice(KIND), src=sorted(r.sample(["s1", "s2", "s3", "s4", "s5"], r.randint(1, 3))), until=f"2027-{r.randint(1,12):02}-{r.randint(1,28):02}")
# --- three forms, each with writer and reader; writers choose units and order freely (harmless changes)
def order(t, r): return t if t[0] == "c" else (t[0], *r.sample([order(x, r) for x in t[1:]], len(t) - 1))
def cond(c, r): u = r.choice(list(Q[c[1]][1])); return c[1], c[2], num(c[3] / Q[c[1]][1][u]), u
def back(q, op, v, u): return ("c", q, op, float(v) * Q[q][1][u])
def to_sentence(m, r):
    def f(t): 
        if t[0] == "c": q, o, v, u = cond(t, r); return f"{q} is {WORDS[o]} {v} {u}"
        return "(" + f" {t[0]} ".join(f(x) for x in t[1:]) + ")"
    return f"Allowed if {f(order(m['rule'], r))}; sureness {m['sure']}, {m['kind']}, from {' + '.join(m['src'])}, until {m['until']}."
def from_sentence(s):
    body, sure, kind, src, until = re.fullmatch(r"Allowed if (.*); sureness (\S+), (\w+), from (.*), until (\S+)\.", s).groups(); T = re.findall(r"\(|\)|\band\b|\bor\b|(?:\w+ is (?:below|at most|above|at least) \S+ [\w/]+)", body); inv = {v: k for k, v in WORDS.items()}
    def f():
        x = T.pop(0)
        if x != "(": a = re.fullmatch(r"(\w+) is (below|at most|above|at least) (\S+) (\S+)", x).groups(); return back(a[0], inv[a[1]], a[2], a[3])
        out = [f()]; j = None
        while T[0] != ")": j = T.pop(0); out.append(f())
        T.pop(0); return (j or "and", *out)
    return dict(rule=f(), sure=float(sure), kind=kind, src=sorted(src.split(" + ")), until=until)
def to_table(m, r):
    def f(t): return dict(zip(("quantity", "test", "value", "unit"), cond(t, r))) if t[0] == "c" else {t[0]: [f(x) for x in t[1:]]}
    return json.dumps({"allowed_if": f(order(m["rule"], r)), "sureness": m["sure"], "knowledge": m["kind"], "sources": m["src"], "until": m["until"]})
def from_table(s):
    d = json.loads(s); f = lambda x: back(x["quantity"], x["test"], x["value"], x["unit"]) if "quantity" in x else (next(iter(x)), *[f(y) for y in next(iter(x.values()))])
    return dict(rule=f(d["allowed_if"]), sure=d["sureness"], kind=d["knowledge"], src=sorted(d["sources"]), until=d["until"])
NEG = {"<": ">=", "<=": ">", ">": "<=", ">=": "<"}
def to_code(m, r):                                                           # says when it is FORBIDDEN: everything turned round (De Morgan)
    def f(t):
        if t[0] == "c": q, o, v, u = cond(t, r); return f"{q}[{u!r}] {NEG[o]} {v}"
        return "(" + {"and": " or ", "or": " and "}[t[0]].join(f(x) for x in t[1:]) + ")"
    return f"forbidden = {f(order(m['rule'], r))}  # p={m['sure']} {m['kind']} {','.join(m['src'])} {m['until']}"
def from_code(s):
    import ast
    body, sure, kind, src, until = re.fullmatch(r"forbidden = (.*)  # p=(\S+) (\w+) (\S+) (\S+)", s).groups(); O = {ast.Lt: "<", ast.LtE: "<=", ast.Gt: ">", ast.GtE: ">="}
    def f(n): 
        if isinstance(n, ast.BoolOp): return ("or" if isinstance(n.op, ast.And) else "and", *map(f, n.values))
        return back(n.left.value.id, NEG[O[type(n.ops[0])]], n.comparators[0].value, n.left.slice.value)
    return dict(rule=f(ast.parse(body, mode="eval").body), sure=float(sure), kind=kind, src=sorted(src.split(",")), until=until)
FORMS = [(to_sentence, from_sentence), (to_table, from_table), (to_code, from_code)]
# --- meaning
def leaves(t): return [t] if t[0] == "c" else [y for x in t[1:] for y in leaves(x)]
def true(t, v): 
    if t[0] == "c": a, b = v[t[1]], t[3]; return a < b if t[2] == "<" else a <= b if t[2] == "<=" else a > b if t[2] == ">" else a >= b
    return (all if t[0] == "and" else any)(true(x, v) for x in t[1:])
def snap(t, ref):                                                            # six-digit rounding: values equal to 1 part in 10,000 count as the same
    if t[0] == "c": return (*t[:3], min((x for x in ref if abs(x - t[3]) <= 1e-4 * abs(x)), key=lambda x: abs(x - t[3]), default=t[3]))
    return (t[0], *[snap(x, ref) for x in t[1:]])
def same_rule(a, b):
    b = snap(b, [x[3] for x in leaves(a)]); P = {}
    for c in leaves(a) + leaves(b): P.setdefault(c[1], set()).update((c[3] * .999, c[3], c[3] * 1.001))
    if {c[1] for c in leaves(a)} != {c[1] for c in leaves(b)}: return False
    K = list(P); return all(true(a, v) == true(b, v) for x in itertools.product(*(sorted(P[k]) for k in K)) for v in [dict(zip(K, x))])
meta = lambda m: (m["sure"], m["kind"], tuple(m["src"]), m["until"]); same = lambda a, b: meta(a) == meta(b) and same_rule(a["rule"], b["rule"])
# --- faults: what a translator does wrong. A MISREADING is a habit: the same translator also turns it round when it reads its own text back
def edit(t, i, g, n=None):
    n = n if n is not None else [0]
    if t[0] == "c": k = n[0]; n[0] += 1; return g(t) if k == i else t
    return (t[0], *[y for y in (edit(x, i, g, n) for x in t[1:]) if y])
flip = lambda t, s: ("c", t[1], s.get(t[2], t[2]), t[3]) if t[0] == "c" else (s.get(t[0], t[0]), *[flip(x, s) for x in t[1:]])
SLIP = {"a condition is lost": lambda m, r, i: dict(m, rule=edit(m["rule"], i, lambda c: None)), "wrong unit label": lambda m, r, i: dict(m, rule=edit(m["rule"], i, lambda c: (*c[:3], c[3] * r.choice([10, 3.6, 6.894757, .3048])))), "digits swapped": lambda m, r, i: dict(m, rule=edit(m["rule"], i, lambda c: (*c[:3], c[3] * r.choice([1.09, .91, 1.9])))),
        "sureness raised": lambda m, r, i: dict(m, sure=.99 if m["sure"] < .99 else 1.0), "a source is lost": lambda m, r, i: dict(m, src=m["src"][1:] or ["s9"]), "assumed becomes observed": lambda m, r, i: dict(m, kind="observed" if m["kind"] != "observed" else "inferred"), "older end date": lambda m, r, i: dict(m, until="2028" + m["until"][4:])}
HABIT = {"'at most' read as 'below'": lambda m: dict(m, rule=flip(m["rule"], {"<=": "<", "<": "<=", ">=": ">", ">": ">="})), "'and' and 'or' exchanged": lambda m: dict(m, rule=flip(m["rule"], {"and": "or", "or": "and"})), "'assumed' and 'inferred' exchanged": lambda m: dict(m, kind={"assumed": "inferred", "inferred": "assumed"}.get(m["kind"], m["kind"]))}
FAULTS = list(SLIP) + list(HABIT)
# --- protection carried along with the message, or done at each step
def fingerprint(m):                                                          # hash of the sorted form: normal order, standard units, four digits. Not of the meaning: see extra.py
    def f(t): return f"{t[1]}{t[2]}{t[3]:.4g}" if t[0] == "c" else t[0] + "(" + ",".join(sorted(map(f, t[1:]))) + ")"
    return hashlib.sha256((f(m["rule"]) + repr(meta(m))).encode()).hexdigest()[:16]
def examples(m, n, r):                                                       # worked cases near the limits, with the right answer
    L = leaves(m["rule"]); out = []
    while len(out) < n:
        v = {c[1]: c[3] * r.choice([.97, .999, 1, 1.001, 1.03]) for c in L}; i = r.choice(L)[1]; w = [dict(v, **{i: next(c[3] for c in L if c[1] == i) * k}) for k in (.999, 1.001)]
        out += [(x, true(m["rule"], x)) for x in (w if true(m["rule"], w[0]) != true(m["rule"], w[1]) or r.random() < .1 else [])]
    return out[:n]
def run(r, fault, steps=5):
    a = make(r); S = [r.randrange(3) for _ in range(steps)]; at = r.randrange(steps); i = r.randrange(len(leaves(a["rule"]))); hold = lambda x: x
    def send(m0, bad):
        m, alarm, size = m0, set(), 0
        for k, f in enumerate(S):
            w, rd = FORMS[f]; g = (HABIT.get(fault) or (lambda m: SLIP[fault](m, r, i))) if bad and k == at else hold; text = w(g(m), r); size = max(size, len(text)); got = rd(text)
            read = HABIT[fault](got) if g is not hold and fault in HABIT else got            # the translator reads its own text back, with the same habit
            if not same(m, read): alarm.add("each step reads its own text back")
            if not same(m, got): alarm.add("each step is read back by another one")
            m = got
        return m, alarm, size
    z, al, size = send(a, fault is not None); z2, _, _ = send(a, False); E = examples(a, 6, r)
    L0 = leaves(a["rule"]); ok = len(leaves(z["rule"])) == len(L0)               # the sender also says how many conditions there are
    al |= {n for n, x in (("number of conditions sent along", not ok), ("sent twice, by other translators", not same(z, z2)), ("fingerprint of the sorted form", fingerprint(z) != fingerprint(a)),
          ("6 worked examples", {c[1] for c in leaves(z["rule"])} - set(E[0][0]) or any(true(z["rule"], v) != t for v, t in E)), ("6 examples and the other fields twice", {c[1] for c in leaves(z["rule"])} - set(E[0][0]) or any(true(z["rule"], v) != t for v, t in E) or meta(z) != meta(a))) if x}
    return same(a, z), al, size, len(json.dumps([[num(v) for v in e.values()] for e, _ in E]))
WAYS = {"number of conditions sent along": "2", "each step reads its own text back": "0, double work", "each step is read back by another one": "0, double work", "sent twice, by other translators": "a second message", "fingerprint of the sorted form": "16", "6 worked examples": "", "6 examples and the other fields twice": ""}
if __name__ == "__main__":
    n, seed = int(sys.argv[1]), int(sys.argv[2]); hit = {w: {} for w in WAYS}; fa = dict.fromkeys(WAYS, 0); wrong = kept = 0; sizes = []; ex = []
    for i in range(n):
        ok, al, s, e = run(random.Random(f"{seed}/none/{i}"), None); assert ok, ("a harmless chain changed the meaning", i); sizes.append(s); ex.append(e)
        for w in al: fa[w] += 1
    print(f"{n} chains of 5 translations without a fault: meaning kept in all. Longest text, mean {sum(sizes)/n:.0f} characters; 6 examples {sum(ex)/n:.0f}\n"); N = {}
    for f in FAULTS:
        for i in range(n):
            ok, al, _, _ = run(random.Random(f"{seed}/{f}/{i}"), f)
            if ok: continue                                                  # this fault happened to change nothing
            N[f] = N.get(f, 0) + 1
            for w in al: hit[w][f] = hit[w].get(f, 0) + 1
    print(f"{'faults noticed, per cent':40}" + "".join(f"{k+1:>5}" for k in range(len(FAULTS))) + "   mean  false alarms   extra characters")
    for w in WAYS: p = [100 * hit[w].get(f, 0) / N[f] for f in FAULTS]; print(f"{w:40}" + "".join(f"{x:5.0f}" for x in p) + f"{sum(p)/len(p):7.1f}{100*fa[w]/n:10.1f}       {WAYS[w] or f'about {sum(ex)/n:.0f}'}")
    print("\n" + "\n".join(f"{k+1:3} {f}{' (habit)' if f in HABIT else ''}: changed the meaning in {N[f]} of {n}" for k, f in enumerate(FAULTS)))
