import sys, random, time; sys.path.insert(0, "../compact"); import compact as K
KIND = ("triangle", "two humps", "tiny", "third")
def stream(kind, seed):
    f = K.away(random.Random(f"lifelong {kind} {seed}"), kind); return [[f() for _ in range(250)] for _ in range(20)]
def ex(S):
    least = -(-sum(map(sum, S)) // 100); o = []
    for k in range(4):
        N = K.BIN(); o.append(100 * (sum(K.C.pack(N, K.ROW(*b), 250, k) for b in S) / least - 1))
    return o
t = time.time()
for k in range(4):
    E = [ex(stream(k, s)) for s in range(60)]; print(KIND[k], "mean excess per rule", [round(sum(e[j] for e in E) / 60, 2) for j in range(4)], "best counts", [sum(min(range(4), key=e.__getitem__) == j for e in E) for j in range(4)], "best of four", round(sum(map(min, E)) / 60, 2))
print(round(time.time() - t, 1))
