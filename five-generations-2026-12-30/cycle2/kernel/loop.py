"""The five generations, joined.
 G1 gate.Chain.practice      tasks -> programs (Solver, world.py); run and counted by the gate
 G2 mine                     solved programs + settings -> candidate library
 G3 vary                     settings of G2 -> changed settings; what the gate measured decides which settings live on
 G4 gate.Chain.admit         measured winner -> next generation     (gate.py)
 G5 exam.py                  sealed chains -> fresh tasks; separate program, nothing flows back
Every arm gets the same tasks, the same number of measurements and the same operations limit per task; what was really spent is recorded."""
from collections import Counter
from world import behaviour, digest, rng, MAXSEQ
import gate
DEFAULT = {"maxtok": 3, "topk": 8, "cap": 24, "mincount": 2, "lenexp": 1.0}   # usual compression rule: count times length
from gate import GENS

def mine(solved, library, origins, cfg, gen):
    """solved: [(task id, tokens)]. New entries are pieces that recur; old entries are kept by use."""
    have = {behaviour(s) for s in library} | {behaviour([])} | {behaviour([p]) for p in range(8)}; use, cand = Counter(), {}
    for tid, toks in solved:
        for t in toks:
            if len(t) > 1: use[behaviour(t)] += 1
        here = {}
        for i in range(len(toks)):
            for j in range(i + 2, min(len(toks), i + cfg["maxtok"]) + 1):
                s = sum(toks[i:j], [])
                if len(s) <= MAXSEQ // 2: here.setdefault(behaviour(s), s)
        for b, s in here.items():
            if b in have: continue
            e = cand.setdefault(b, [s, []]); e[1].append(tid)
            if len(s) < len(e[0]): e[0] = s
    new = sorted((e for e in cand.values() if len(e[1]) >= cfg["mincount"]), key=lambda e: (-len(e[1]) * len(e[0]) ** cfg["lenexp"], e[0]))[:cfg["topk"]]
    old = sorted(library, key=lambda s: (-use[behaviour(s)], s))
    new = new[:cfg["cap"]]; keep = old[:cfg["cap"] - len(new)]; lib = keep + [e[0] for e in new]
    org = {digest(s): origins[digest(s)] for s in keep}
    org.update({digest(e[0]): {"generation": gen, "tasks": e[1]} for e in new})
    return lib, org

def vary(cfg, r):
    """G3: one or two settings changed."""
    c = dict(cfg)
    for k in r.sample(sorted(gate.CONFIG), r.choice((1, 2))):
        lo, hi = gate.CONFIG[k]
        c[k] = min(hi, max(lo, c[k] + r.choice((-1, 1)) * (r.choice((1, 2, 4)) if isinstance(lo, int) else r.choice((0.5, 1.0)))))
    return c

def lineage(grant, pub, world, arm, start=DEFAULT):
    """Arms (what goes from one generation to the next):
    full     library and settings of the improver          fixed   library; settings back to the start each time
    setonly  settings; library wiped                       wiped   nothing
    keepall  like fixed, but nothing is ever forgotten      long    one round with all tasks of five generations
    placebo  like fixed, but new entries are random programs of the same lengths, taken unmeasured
    nogate   like full, but the changed proposal is always taken unmeasured
    given    like fixed, but with settings that a 'full' line ended with in another world
    tuned    like fixed, but with the best settings that a search on other worlds found
    randset  like fixed, but settings drawn at random"""
    import world as wm; wm.Solver.PLAIN = 0.2 if arm == "safe" else 0.0
    ch = gate.Chain(grant, pub, world, arm, start); name = list(world); long = arm == "long"
    for n in range(1, 2 if long else GENS + 1):
        r = rng("vary", name, n)                                    # the same proposals of G3 in every arm
        lib, org = ([], {}) if arm in ("wiped", "setonly") else (ch.lib, ch.org)
        cfg = ch.cfg if arm in ("full", "setonly", "nogate") else dict(start)
        solved = ch.practice(GENS if long else 1)
        props = []
        for k in (cfg, vary(cfg, r)):
            if arm == "keepall": k = dict(k, cap=gate.CONFIG["cap"][1])
            l, o = mine(solved, lib, org, k, n)
            if arm == "placebo": l, o = disguise(l, o, lib, org, rng("placebo", name, n, k), {b for v in ch.pieces().values() for b in v})
            props.append({"library": l, "origins": o, "config": k})
        ch.admit(props)
    return ch

def disguise(l, o, lib, org, q, real):
    seen = real | {behaviour([])} | {behaviour([p]) for p in range(8)} | {behaviour(s) for s in lib}; l2, o2 = [], {}
    for s in l:
        d = digest(s)
        if d not in org:
            while True:
                s = [q.randrange(8) for _ in s]
                if behaviour(s) not in seen: break
        seen.add(behaviour(s)); l2.append(s); o2[digest(s)] = org.get(d) or o[d]
    return l2, o2
