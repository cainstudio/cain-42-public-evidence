"""python3 real.py FIRST LAST : the REAL side. Worker threads really take jobs from a queue and really wait; times come from the clock. Nothing here uses twin.py.
Hidden kinds: plain | lock (part of each job needs one shared lock) | slow (jobs slow each other down) | pause (all workers stop 60 ms in every 400 ms)."""
import json, queue, random, sys, threading, time
KINDS = ("plain", "lock", "slow", "pause"); N = 300
CHANGES = dict(base=(3, 1.0), more=(3, 1.4), fewer=(2, 1.0), double=(6, 2.0))   # workers, arrival rate against base
def system(i):
    r = random.Random(f"d116|{i}"); k = KINDS[i % 4]
    return dict(id=i, kind=k, mean=.008, sigma=r.uniform(.3, .9), load=r.uniform(.45, .62), f=r.uniform(.2, .4), a=r.uniform(.1, .3))
def run(s, change):
    c, x = CHANGES[change]; r = random.Random(f"d116|{s['id']}|{change}"); rate = 3 * s["load"] / s["mean"] * x
    S = [s["mean"] * r.lognormvariate(-s["sigma"] ** 2 / 2, s["sigma"]) for _ in range(N)]; t, A = 0, []
    for _ in range(N): t += r.expovariate(rate); A.append(t)
    q, one, guard, busy, out = queue.Queue(), threading.Lock(), threading.Lock(), [0], [None] * N; t0 = time.monotonic() + .02; now = lambda: time.monotonic() - t0
    def worker():
        while (j := q.get()) is not None:
            if s["kind"] == "pause" and (w := now() % .4) < .06: time.sleep(.06 - w)
            with guard: busy[0] += 1; b = busy[0]
            a = now(); w = S[j]
            if s["kind"] == "slow": w *= 1 + s["a"] * (b - 1)
            if s["kind"] == "lock":
                time.sleep(w * (1 - s["f"]))
                with one: time.sleep(w * s["f"])
            else: time.sleep(w)
            e = now(); out[j] = (A[j], a, e, b)
            with guard: busy[0] -= 1
    W = [threading.Thread(target=worker) for _ in range(c)]; [w.start() for w in W]
    for j, a in enumerate(A):
        if (d := a - now()) > 0: time.sleep(d)
        q.put(j)
    [q.put(None) for _ in W]; [w.join() for w in W]; return [[round(v, 6) for v in o] for o in out]
if __name__ == "__main__":
    for i in range(int(sys.argv[1]), int(sys.argv[2])):
        s = system(i); print(json.dumps(dict(system=s, runs={c: run(s, c) for c in CHANGES})), flush=True)
