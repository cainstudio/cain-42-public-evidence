"""CAIN-42 D229-R27/R28: five generations of a program writer that learns from its own programs.

An engine is built from (settings, experience). Experience = programs the system itself wrote for practice tasks and that passed the marked examples.
Each generation: (1) solve practice tasks with the current engine, keep what passed; (2) propose changed settings, try them on practice tasks with
experience from the OTHER half only; (3) the best one is adopted only if it does better on validation tasks that were never used for proposing.
Generation g opens one more group of settings. Tests of hidden tasks are not read here.
    python3 -B improver.py lineage I OUT.json      one lineage with its rivals, engines saved
"""
import collections, copy, json, math, random, sys, time
from lib import run, load, lst, HERE

BUDGET, CHILDREN, GENS = 100_000, 12, 5
OPS = {}
for l in open(HERE / "writer.c"):
    for part in l.split('{"')[1:]:
        if l.startswith(' {"'): n = part.split('"')[0]; f = part.split(","); OPS[n] = (int(f[1]), f[2], [x.strip("{}; ") for x in part[part.index("{") + 1:part.index("}")].split(",")])
LADDER = {"back": [0, 1, 2, 3], "split": [0, 1], "mine": [0, 1, 2, 3, 4, 6], "alpha": [0, .1, .3, 1, 3], "scale": [.5, .75, 1, 1.5, 2], "n_own": [0, 4, 8, 16, 32], "own_size": [2, 3, 4],
          "votes": [1, 2, 4, 8, 16], "extra": [.25, .5, 1, 2, 4], "lam": [0, .25, .5, .75, .9], "port": [0, .3, .5, .7]}
GROUPS = {1: ["back", "split", "mine"], 2: ["alpha", "scale", "n_own", "own_size"], 3: ["votes", "extra"], 4: ["lam"], 5: ["port"]}
START = {"back": 0, "split": 0, "mine": 0, "alpha": 0, "scale": 1, "n_own": 0, "own_size": 3, "votes": 1, "extra": 1, "lam": 0, "port": 0}
HANDSET = {"back": 2, "split": 1, "mine": 2, "alpha": 1, "scale": 1, "n_own": 8, "own_size": 3, "votes": 8, "extra": 1, "lam": .5, "port": .7}   # what the programmer (Claude) would choose without any search

# ---- programs as trees
def tree(tokens, own=None):
    def go():
        t = tokens.pop(0)
        if own and t in own: args = [go() for _ in range(own[t]["nargs"])]; return fill(own[t]["body"], args)
        return (t, *[go() for _ in range(OPS[t][0])]) if t in OPS else (t,)
    tokens = list(tokens); return go()
def fill(b, args): return args[int(b[0][1:])] if b[0][0] == "$" else (b[0], *[fill(c, args) for c in b[1:]])
def text(t): return " ".join([t[0], *[text(c) for c in t[1:]]])
def size(t): return 1 + sum(map(size, t[1:]))
def nodes(t): yield t; yield from (n for c in t[1:] for n in nodes(c))
def kind(t): return OPS[t[0]][1] if t[0] in OPS else "L" if t[0] == "xs" else "I"

def fragments(t, most):
    """All pieces of 2 to `most` building blocks with t on top; cut-off parts become arguments, equal parts the same argument."""
    def go(n, left):                                                # yields (piece with ('?', subtree) leaves, blocks used)
        if n[0] not in OPS or left < 1: yield ("?", n), 0; return
        yield ("?", n), 0
        combos = [((n[0],), 1)]
        for c in n[1:]: combos = [((*p, q), u + w) for p, u in combos for q, w in go(c, left - u) if u + w <= left]
        yield from combos
    seen = set()
    for p, u in go(t, most):
        if u < 2: continue
        args, types = [], []
        def close(q):
            if q[0] == "?":
                if q[1][0].isdigit(): return (q[1][0],)
                if q[1] not in args: args.append(q[1]); types.append(kind(q[1]))
                return (f"${args.index(q[1])}",)
            return (q[0], *[close(c) for c in q[1:]])
        b = close(p)
        if 1 <= len(args) <= 3 and b not in seen: seen.add(b); yield b, tuple(types), u

def feature(t):
    ex = t["train"]; same = all(len(a) == len(b) for a, b in ex); shorter = all(len(b) <= len(a) for a, b in ex); longer = all(len(b) >= len(a) for a, b in ex); single = all(len(b) == 1 for _, b in ex); inside = all(set(b) <= set(a) for a, b in ex)
    if all(b == ex[0][1] for _, b in ex): return 1
    if single: return 2 if inside else 3
    if same: return 4 if inside else 5
    if shorter: return 6 if inside else 7
    return 8 if longer else 7

# ---- engine = settings + experience
CONST = [str(c) for c in range(100)]
def random_pieces(n, most, info):
    r = random.Random(f"pieces/{n}/{most}"); out = []
    def grow(k, d):
        if k == "L" and (d <= 0 or r.random() < .3): return ("xs",)
        if k == "I" and (d <= 0 or r.random() < .4): return (str(r.randint(0, 9)),)
        o = r.choice([x for x in OPS if OPS[x][1] == k]); return (o, *[grow(q, d - 1) for q in OPS[o][2]])
    while len(out) < n:
        found = list(fragments(grow("L", 3), most))
        if found: b, ty, u = r.choice(found); info[b] = (ty, u); out += [b] * (b not in out)
    return out
def build(s, exp, feats):
    """Returns the engine file text and its own functions."""
    out = [f"back {s['back']}", f"split {s['split']}", f"mine {s['mine']}", f"votes {s['votes']}", f"extra {s['extra']}"]; own = {}
    progs = {i: p for i, p in exp.items()}
    if s["n_own"] and progs:
        where, info = collections.defaultdict(set), {}
        for i, p in progs.items():
            for n in nodes(p):
                if n[0] in OPS:
                    for b, ty, u in fragments(n, s["own_size"]): where[b].add(i); info[b] = (ty, u)
        ranked = sorted((b for b in where if len(where[b]) >= 2), key=lambda b: (-(len(where[b]) - 1) * info[b][1], text(b)))
        uses = [len(where[b]) for b in ranked[:s["n_own"]]]
        if s.get("random_own"): ranked = random_pieces(len(uses), s["own_size"], info)                  # control of the exam: as many functions, not chosen from experience
        for b, use in zip(ranked, uses): own[f"f{len(own)}"] = {"body": b, "nargs": len(info[b][0]), "types": "".join(info[b][0]) + ">" + OPS[b[0]][1], "uses": use}
        out += [f"own {n} {o['types']} {text(o['body'])}" for n, o in own.items()]
    if s["alpha"] and progs:
        words = [*OPS, "xs", *CONST]; weight = {w: (.1 if w.isdigit() and int(w) > 10 else 1) for w in words}; total = sum(weight.values())
        def shares(ids, base=None):
            c = collections.Counter(n[0] for i in ids for n in nodes(progs[i])); n = sum(c.values()); a = s["alpha"] * (total if base is None else 20)
            return {w: (c[w] + a * (weight[w] / total if base is None else base[w])) / (n + a) for w in words}, n
        g, n = shares(progs); price = lambda p: max(1, min(14, round(-math.log2(p) * s["scale"])))
        out += [f"price 0 {w} {price(p)}" for w, p in g.items()] + [f"price 0 {k} {price((o['uses'] + s['alpha']) / (n + s['alpha'] * total))}" for k, o in own.items()]
        if s["lam"]:
            for f in range(1, 9):
                ids = [i for i in progs if feats[i] == f]
                if not ids: continue
                h, _ = shares(ids, g); out += [f"price {f} {w} {price((1 - s['lam']) * g[w] + s['lam'] * h[w])}" for w in words if w != "xs"]
    return "\n".join(out) + "\n", own

PLAIN = {**START, "back": 1}
def solve(s, exp, feats, tasks, budget):
    """Result per task. With a split budget, a plain second engine gets the rest of the steps when the first one finds nothing."""
    eng, own = build(s, exp, feats); share = s["port"] or 1; r = run(eng, tasks, int(budget * share))
    for x in r.values(): x["tree"] = tree(x["program"].split(), own) if x["program"] else None
    rest = [t for t in tasks if not r[t["id"]]["program"]] if s["port"] else []
    if rest:
        q = run(build({**PLAIN, "back": s["back"], "split": s["split"]}, {}, feats)[0], rest, budget - int(budget * share))
        for i, x in q.items(): x["tree"] = tree(x["program"].split()) if x["program"] else None; x["steps"] += r[i]["steps"]; r[i] = x
    return r
def grade(x, budget): return (.8 + .2 * (1 - math.log(max(2, x["steps"])) / math.log(budget))) if x["correct"] else 0.0

class Ledger:
    def __init__(self): self.steps = 0
    def solve(self, *a): r = solve(*a); self.steps += sum(x["steps"] for x in r.values()); return r

def learn(exp, r):
    for i, x in r.items():
        if x["correct"] and (i not in exp or size(x["tree"]) < size(exp[i])): exp[i] = x["tree"]

RULES = {"even": lambda c: 1.0, "credit": lambda c: ((c[1] + 1) / (c[0] + 2)) ** 2, "untried": lambda c: 1 / (1 + c[0])}     # how likely a setting is picked, from (times tried, times helped)
def propose(s, open_, r, credit, rule, newest=()):
    kid = dict(s)
    for _ in range(r.choice((1, 2, 2, 3))):
        k = r.choice(newest) if newest and r.random() < .5 else r.choices(open_, [RULES[rule](credit[x]) for x in open_])[0]; kid[k] = r.choice([v for v in LADDER[k] if v != kid[k]])
    return kid

def improve(s, exp, feats, practice, validation, open_, r, credit, rule, led, children=CHILDREN, newest=(), stop=None):
    """One improvement step. Returns (settings, adopted, log)."""
    half = [practice[::2], practice[1::2]]; ids = [{t["id"] for t in h} for h in half]; other = [{i: p for i, p in exp.items() if i in ids[1 - h]} for h in (0, 1)]
    def trial(q, part): return sum(grade(x, BUDGET) for h in (0, 1) for x in led.solve(q, other[h], feats, half[h][part::3], BUDGET).values())
    base = [trial(s, 0), None]; best, top, log = None, 0, []
    for _ in range(children):
        if stop and led.steps >= stop: break
        kid = propose(s, open_, r, credit, rule, newest)
        if kid == s: continue
        a = trial(kid, 0) - base[0]; full = a
        if a > -.5:                                                  # clearly worse on the first third: no more work on it
            if base[1] is None: base[1] = trial(s, 1) + trial(s, 2)
            full = a + trial(kid, 1) + trial(kid, 2) - base[1]
        for k in LADDER:
            if kid[k] != s[k]: credit[k][0] += 1; credit[k][1] += full > 0 and a > -.5
        log.append({"kid": {k: kid[k] for k in kid if kid[k] != s[k]}, "gain": round(full, 3), "full": a > -.5})
        if a > -.5 and full > top: best, top = kid, full
    if best is None: return s, False, log
    old, new = led.solve(s, exp, feats, validation, BUDGET), led.solve(best, exp, feats, validation, BUDGET)
    d = sum(grade(new[i], BUDGET) - grade(old[i], BUDGET) for i in new); c = sum(new[i]["correct"] - old[i]["correct"] for i in new); ok = d > 0 and c >= 0
    log.append({"exam": round(d, 3), "correct": c, "adopted": ok}); return (best, True, log) if ok else (s, False, log)

REUSE = {**START, "alpha": 1, "n_own": 8}                          # nothing but reuse of earlier programs
def fixed_reuse(s, total, practice, feats, rounds=GENS):
    """The simple rival: settings never change, no proposals; it only solves practice tasks and reuses what passed. All steps go into practice."""
    led, exp = Ledger(), {}
    for k in range(rounds):
        b = max(BUDGET, int((total - led.steps) / (rounds - k) / len(practice))); learn(exp, led.solve(s, exp, feats, practice, b))
    return {"settings": s, "exp": exp, "steps": led.steps}

def fresh(): return {k: [0, 0] for k in LADDER}
def lineage(i, name="main"):
    r = random.Random(f"{name}/{i}"); dev = load(HERE.parent / "data/development.jsonl"); dev = sorted(dev, key=lambda t: t["id"]); r.shuffle(dev); validation, practice = dev[:35], dev[35:]; feats = {t["id"]: feature(t) for t in dev}; led = Ledger(); t0 = time.time()
    s, exp, credit, rule, states, logs = dict(START), {}, fresh(), "even", [], []; states.append({"settings": s, "exp": {}})
    for g in range(1, GENS + 1):
        open_ = [k for q in range(1, g + 1) for k in GROUPS[q]]; learn(exp, led.solve(s, exp, feats, practice, BUDGET)); before = led.steps
        if g == GENS:                                                # the improver examines its own way of proposing: same start, same number of tries, each rule
            gains = {}
            for q in RULES:
                best = quality = 0
                for start in (0, 1):                                 # from two starts: with room (G0 settings and G1 experience) and with little room (G1 settings)
                    _, _, lg = improve(states[start]["settings"], states[1]["exp"], feats, practice, validation, open_[:-1], random.Random(f"{name}/{i}/rule/{start}"), copy.deepcopy(credit), q, led, children=6); tries = [x for x in lg if "gain" in x]
                    best += max([x["gain"] for x in tries if x["full"]] + [0]); quality += sum(max(-3, x["gain"] if x["full"] else 3 * x["gain"]) for x in tries) / max(1, len(tries))
                gains[q] = [round(best, 3), round(quality, 3)]       # best change found; with equal best, the rule with fewer bad tries
            rule = max(gains, key=lambda q: (*gains[q], q == rule)); logs.append({"generation": g, "rule trial": gains, "chosen": rule})
        s, ok, lg = improve(s, exp, feats, practice, validation, open_, r, credit, rule, led, newest=GROUPS[g]); logs.append({"generation": g, "adopted": ok, "log": lg, "steps": led.steps - before, "experience": len(exp), "seconds": round(time.time() - t0)})
        states.append({"settings": s, "exp": dict(exp)})
    # rival: one long run with the same total number of steps, everything open from the start, no generations
    total = led.steps; L = Ledger(); rr = random.Random(f"{name}/{i}/long"); ls, le, lc = dict(START), {}, fresh(); learn(le, L.solve(ls, le, feats, practice, 3 * BUDGET)); every = list(LADDER); n = 0
    while L.steps < total * .97: ls, ok, _ = improve(ls, le, feats, practice, validation, every, rr, lc, "even", L, stop=total); n += ok; learn(le, L.solve(ls, le, feats, practice, BUDGET))
    simple = {"hand": fixed_reuse(HANDSET, total, practice, feats), "plain": fixed_reuse(REUSE, total, practice, feats)}
    # transplant: the same start (G0 settings, experience of generation 1), one step by the improver as it was at the start and as it is after generation 5
    made = {}
    for label, c, q in (("fresh improver", fresh(), "even"), ("improver of G5", credit, rule)):
        made[label] = [improve(states[1]["settings"], states[1]["exp"], feats, practice, validation, every, random.Random(f"{name}/{i}/t{k}"), copy.deepcopy(c), q, Ledger(), children=6)[0] for k in range(3)]
    return {"lineage": i, "states": states, "logs": logs, "credit": credit, "rule": rule, "long": {"settings": ls, "exp": le, "adopted": n, "steps": L.steps}, "steps": total, "simple": simple, "made": made, "made_exp": states[1]["exp"], "feats": feats, "seconds": round(time.time() - t0)}

if __name__ == "__main__":
    i = int(sys.argv[2]); x = lineage(i, sys.argv[4] if len(sys.argv) > 4 else "main"); json.dump(x, open(sys.argv[3], "w"))
    print(i, x["seconds"], "s", "adopted", [l["adopted"] for l in x["logs"] if "adopted" in l], "experience", [len(q["exp"]) for q in x["states"]], "rule", x["rule"], x["states"][-1]["settings"], "long", x["long"]["settings"], x["long"]["adopted"], round(x["steps"] / 1e6), "M steps", flush=True)
