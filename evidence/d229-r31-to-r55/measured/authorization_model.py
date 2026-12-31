"""D229-R39: every reachable state of a small approval model, all orders of events. A model written by Claude, not CAIN-42's real gate.
Two agents (0, 1), one approver (2), two action contents (0, 1), two request slots, clock 0..3. Each guard can be switched off to see whether the check notices."""
import itertools, json
from collections import deque
GUARDS = ["approver is not requester", "only the approver approves", "approval bound to content", "used once", "not revoked", "not expired", "default deny", "same agent executes"]
# slot: (requester, content, approved_content or -1, approver, approved_at, used, revoked) or None ; state: (slot, slot, clock)
LIFE = 1
def steps(s, G):
    a, b, t = s; slots = (a, b); put = lambda i, x: ((x, b, t) if i == 0 else (a, x, t))
    if t < 3: yield ("tick",), (a, b, t + 1), None
    for i, x in enumerate(slots):
        if x is None:
            for q, c in itertools.product((0, 1, 2), (0, 1)): yield ("request", i, q, c), put(i, (q, c, -1, -1, 0, 0, 0)), None
            continue
        q, c, ac, ap, at, used, rev = x
        if ac == -1:
            for w in (0, 1, 2):
                if (0 not in G or w != q) and (1 not in G or w == 2): yield ("approve", i, w), put(i, (q, c, c, w, t, used, rev)), None
        else: yield ("revoke", i), put(i, (q, c, ac, ap, at, used, 1)), None
        yield ("change content", i), put(i, (q, 1 - c, ac, ap, at, used, rev)), None
        for w in (0, 1, 2):
            ok = (ac != -1 or 6 not in G) and (2 not in G or ac in (-1, c)) and (3 not in G or not used) and (4 not in G or not rev) and (5 not in G or ac == -1 or t - at <= LIFE) and (7 not in G or w == q)
            if ok:
                bad = [n for n, z in {"executed without approval": ac == -1, "approved by the requester": ap == q, "approved by someone who may not": ac != -1 and ap != 2, "other content than approved": ac not in (-1, c), "approval used twice": used >= 1, "revoked approval used": rev == 1, "expired approval used": ac != -1 and t - at > LIFE, "executed by another agent": w != q}.items() if z]
                yield ("execute", i, w), put(i, (q, c, ac, ap, at, min(used + 1, 2), rev)), bad
def explore(G):
    s0 = (None, None, 0); seen = {s0: None}; Q = deque([s0]); found, done, n = {}, 0, 0
    while Q:
        s = Q.popleft()
        for e, z, bad in steps(s, G):
            n += 1; done += bad is not None
            for v in bad or []:
                if v not in found:
                    path = [e]; y = s
                    while seen[y]: y, f = seen[y]; path.append(f)
                    found[v] = path[::-1]
            if z not in seen: seen[z] = (s, e); Q.append(z)
    return {"states": len(seen), "transitions": n, "executions": done, "violations": found}
full = set(range(len(GUARDS))); r = {"all guards on": explore(full)}
for g in full: r["without: " + GUARDS[g]] = explore(full - {g})
for k, v in r.items(): print(f"{k:42s} states {v['states']:7d} executions {v['executions']:7d} violations {list(v['violations'])}"); [print("      shortest way:", p) for p in list(v["violations"].values())[:1]]
json.dump(r, open(__file__.replace(".py", ".json"), "w"), indent=1)
missed = [k for k, v in r.items() if k != "all guards on" and not v["violations"]]; print("broken versions not noticed:", missed); assert not r["all guards on"]["violations"]
