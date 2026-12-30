"""Long missions in a world whose tools have hidden habits (Directive 178). Every step is irreversible. The runner sees answers, looks and time, never the habits.
After an action whose effect cannot be seen it must choose: wait and look again, repeat (danger: a late effect comes as well), or ask a person.
Known ideas: write-ahead log, idempotency keys, estimating delays and rates from experience."""
import math, random
TOOLS, MEANS, DEADLINE, HARM = 24, (2, 6, 20, 50), 120, 5         # HARM: one mission with something done twice counts as five lost missions
class World:
    def __init__(s, seed):
        s.seed = seed; r = random.Random(f"d178 {seed}")
        s.keyed = [r.random() < .25 for _ in range(TOOLS)]; s.mean = [r.choice(MEANS) for _ in range(TOOLS)]           # keyed: says truthfully that it recognises repeats
        s.p = [(r.uniform(0, .15), r.uniform(0, .15)) for _ in range(TOOLS)]                        # nothing happened (error or false ok) | late effect; otherwise it is seen at once
    def mission(s, kind, i):
        r = random.Random(f"d178 {s.seed} {kind} {i}"); return [r.randrange(TOOLS) for _ in range(r.randint(8, 20))], f"{s.seed} {kind} {i}"
class Memory:
    """per tool: number and sum of the late effects that were seen, number of tries after which nothing was seen to come. Prior from development worlds."""
    def __init__(s, prior, lump=False): s.prior, s.lump = prior, lump; s.n = [0] * TOOLS; s.sum = [0.] * TOOLS; s.none = [0] * TOOLS
    def copy(s): m = Memory(s.prior, s.lump); m.n, m.sum, m.none = s.n[:], s.sum[:], s.none[:]; return m
    def look_back(s, t, kind, d):
        if kind == "late": s.n[t] += 1; s.sum[t] += d
        else: s.none[t] += 1
    def view(s, t):
        a, mu, q = s.prior; n, d, z = (sum(s.n), sum(s.sum), sum(s.none)) if s.lump else (s.n[t], s.sum[t], s.none[t])
        return (a * mu + d) / (a + n), (a * q + n) / (a + n + z)
def patience(mu, q, eps):
    """how long to wait until the chance that an effect is still on its way falls below eps"""
    return 0 if q <= eps else max(0., mu * math.log(q * (1 - eps) / ((1 - q) * eps))) if q < 1 else 1e9
def play(w, mission, way, eps, mem=None, learn=False):
    """way: 'know' = habits known, 'mem' = from memory, a number = the same waiting time for every tool, 'ask' = never repeats unless the tool is keyed"""
    steps, name = mission; now = 0.; twice = False; r = random.Random("faults " + name); rep = bad = 0
    for t in steps:
        draws = [(r.random(), r.random()) for _ in range(4)]; done = False               # drawn for every step: all ways meet the same faults
        for k in range(4):
            u, x = draws[k]; a, b = w.p[t]; now += 1; d = max(1., -w.mean[t] * math.log(1 - x))
            kind = "none" if u < a else "late" if u < a + b else "ok"
            if kind == "ok": done = True; break
            if w.keyed[t]:
                continue                                                               # a repeat with the same key is safe
            if way == "ask": return dict(end="asks", twice=twice, time=now, rep=rep, bad=bad)
            if way == "know": wait = patience(w.mean[t], b / (a + b), eps)
            elif way == "mem": wait = patience(*mem.view(t), eps)
            else: wait = way
            if kind == "late" and d <= wait:
                now += d; done = True
                if learn: mem.look_back(t, kind, d)
                break
            if now + wait > DEADLINE:
                if learn: mem.look_back(t, kind, d)                                      # the mission is looked over afterwards: here too the truth is learned
                return dict(end="asks", twice=twice, time=now, rep=rep, bad=bad)     # no time left: hand over to a person instead of guessing
            now += wait
            if learn: mem.look_back(t, kind, d)
            rep += 1; bad += kind == "late"
            if kind == "late":                                                          # it is repeated although the first one is still coming
                twice = True
        if not done: return dict(end="asks", twice=twice, time=now, rep=rep, bad=bad)
        if now > DEADLINE: return dict(end="asks", twice=twice, time=now, rep=rep, bad=bad)
    return dict(end="finished", twice=twice, time=now, rep=rep, bad=bad)
def value(o): return -HARM if o["twice"] else 1 if o["end"] == "finished" else 0
def foresight(w, view):
    """how good is the prediction 'the effect is still coming', asked right after the action and after 20 units without a sign? Mean squared distance from the true chance (0 = perfect), over tools without keys, weighted by how often the question comes up."""
    e = n = 0.
    for t in range(TOOLS):
        if w.keyed[t]: continue
        a, b = w.p[t]; mu, q = view(t)
        for x in (0, 20):
            c = b * math.exp(-x / w.mean[t]); true = c / (a + c); g = q * math.exp(-x / mu); g = g / (1 - q + g); e += (a + c) * (g - true) ** 2; n += a + c
    return e / n
