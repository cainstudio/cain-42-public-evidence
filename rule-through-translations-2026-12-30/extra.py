"""What the first table does not show. 300 rules each, seed 1. extra.py"""
import random
from chain import *
def reword(t, r):
    """the same meaning written differently: one inner group multiplied out"""
    j, *x = t; i = next((k for k, y in enumerate(x) if y[0] != "c"), None)
    if i is None or len(x) < 2: return (j, *x, x[0])                       # say one condition twice
    rest = x[:i] + x[i+1:]; return (x[i][0], *[(j, *rest, y) for y in x[i][1:]])
def deciding(m):
    """for every condition cases just below, at and just above its limit, the others set so that this one decides, with the right answer"""
    L = leaves(m["rule"]); out = []
    for c in L:
        others = [d for d in L if d is not c]
        for bits in itertools.product((0, 1), repeat=len(others)):
            v = {d[1]: d[3] * (1.5 if (d[2][0] == ">") == bool(b) else .5) for d, b in zip(others, bits)}; T = [(dict(v, **{c[1]: c[3] * k}), true(m["rule"], dict(v, **{c[1]: c[3] * k}))) for k in (.999, 1, 1.001)]
            if T[0][1] != T[2][1]: out += T; break
    return out
def judge(m, E):
    known = {k for v, _ in E for k in v}
    if {c[1] for c in leaves(m["rule"])} - known: return True
    ref = [x for v, _ in E for x in v.values()]; R = snap(m["rule"], ref); return any(true(R, v) != t for v, t in E)
N = 300; g = [make(random.Random(f"1/extra/{i}")) for i in range(N)]
a = [dict(m, rule=reword(m["rule"], None)) for m in g]; s = [same(m, x) for m, x in zip(g, a)]
print(f"same meaning, other words: {sum(s)} of {N} mean the same; the fingerprint calls {sum(fingerprint(m) != fingerprint(x) for m, x in zip(g, a))} of them changed")
bad = tot = own = 0
for i, m in enumerate(g):
    r = random.Random(f"1/again/{i}"); f = r.choice(FAULTS); x = HABIT[f](m) if f in HABIT else SLIP[f](m, r, 0)
    if same(m, x): continue
    tot += 1; bad += fingerprint(x) != fingerprint(m); own += fingerprint(x) != fingerprint(from_table(to_table(x, r)))
print(f"a faulty translator, {tot} changed rules: the sender's fingerprint notices {bad}; one made again by the faulty translator notices {own}")
E = [deciding(m) for m in g]; fa = 0; size = sum(len(json.dumps([[num(v) for v in e.values()] for e, _ in x])) for x in E) / N
for i, m in enumerate(g):
    r = random.Random(f"1/clean/{i}"); x = m
    for _ in range(5): w, rd = FORMS[r.randrange(3)]; x = rd(w(x, r))
    fa += judge(x, E[i])
print(f"deciding cases, three for every condition, about {size:.0f} characters: false alarms after five faultless translations {fa} of {N}")
for f in ("a condition is lost", "wrong unit label", "digits swapped", "'at most' read as 'below'", "'and' and 'or' exchanged"):
    n = k = 0
    for i, m in enumerate(g):
        r = random.Random(f"1/{f}/{i}"); x = HABIT[f](m) if f in HABIT else SLIP[f](m, r, r.randrange(len(leaves(m["rule"]))))
        if same(m, x): continue
        n += 1; k += judge(x, E[i])
    print(f"  {f}: noticed {k} of {n}")
