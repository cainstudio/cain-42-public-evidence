"""conjecture.py run | lean | short (added after the run: patterns from n = 1 to 3 only)   (see PLAN.md)"""
import collections, json, os, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); LEAN = os.environ.get("LEAN", "lean")
def pattern(top=400, seen=6):
    out = []
    for m in range(2, top + 1):
        P = [[pow(n, k, m) for k in range(14)] for n in range(1, seen + 1)]
        for a in range(2, 14):
            for b in range(1, a):
                c = -P[0][a] % m                                   # n = 1 leaves exactly one c
                if c and all((p[a] + c * p[b]) % m == 0 for p in P): out.append((m, a, b, c))
    return out
def fails(s, start=7, stop=10001):
    m, a, b, c = s; return next((n for n in range(start, stop) if (pow(n, a, m) + c * pow(n, b, m)) % m), None)
def strongest(S):
    G = collections.defaultdict(list)
    for m, a, b, c in S: G[a, b].append((m, c))
    return [(m, a, b, c) for (a, b), v in sorted(G.items()) for m, c in v if not any(M > m and M % m == 0 and C % m == c for M, C in v)]
def run():
    P = pattern(); F = {s: fails(s) for s in P}; good = [s for s in P if F[s] is None]; top = strongest(good); bad = sorted((n, s) for s, n in F.items() if n)
    json.dump({"patterns": len(P), "refuted": [[*s, n] for n, s in bad], "survivors": good, "strongest": top}, open(H + "/found.json", "w"))
    h = collections.Counter(n for n, _ in bad); print(f"sentences that hold for n = 1 to 6: {len(P)}; refuted later: {len(bad)} ({100 * len(bad) / len(P):.0f}%); survived to 10,000: {len(good)}; not following from another: {len(top)}\nfirst failure at n =", dict(sorted(h.items())))
def short():
    P = pattern(400, 3); F = {s: fails(s, 4) for s in P}; bad = sorted((n, s) for s, n in F.items() if n); h = collections.Counter(n for n, _ in bad)
    R = [s for _, s in bad][-20:]; d = tempfile.mkdtemp(); open(d + "/Bad.lean", "w").write(HEAD + "".join(map(line, R))); o = subprocess.run([LEAN, d + "/Bad.lean"], capture_output=True, text=True).stdout
    print(f"hold for n = 1 to 3: {len(P)}; refuted later: {len(bad)} ({100 * len(bad) / len(P):.0f}%); first failure at n = {dict(sorted(h.items()))}\nexample: {bad[-1][1]} fails first at {bad[-1][0]}\nrefuted sentences offered to Lean: {len(R)}, refused: {len({l.split(':')[1] for l in o.splitlines() if 'error' in l})}")
HEAD = """/-- only the remainder of n matters -/
theorem lift (a b c m : Nat) (hm : 0 < m) (h : ∀ r, r < m → (r ^ a + c * r ^ b) % m = 0) (n : Nat) : (n ^ a + c * n ^ b) % m = 0 := by
  have := h (n % m) (Nat.mod_lt _ hm); simpa [Nat.add_mod, Nat.mul_mod, Nat.pow_mod] using this
"""
name = lambda s: "t_%d_%d_%d_%d" % s
line = lambda s: f"theorem {name(s)} : ∀ n : Nat, (n ^ {s[1]} + {s[3]} * n ^ {s[2]}) % {s[0]} = 0 := lift {s[1]} {s[2]} {s[3]} {s[0]} (by decide) (by decide +kernel)\n"
def lean():
    D = json.load(open(H + "/found.json")); T = [tuple(s) for s in D["strongest"]]; text = HEAD + "".join(map(line, T)) + "".join(f"#print axioms {name(s)}\n" for s in T); open(H + "/Found.lean", "w").write(text)
    r = subprocess.run([LEAN, H + "/Found.lean"], capture_output=True, text=True); o = r.stdout + r.stderr; ok = o.count("depends on axioms: [propext") + o.count("does not depend on any axioms"); print(f"Lean: exit {r.returncode}, errors {o.count('error')}, theorems with standard axioms only {ok} of {len(T)}, compiler trusted: {'ofReduceBool' in o or 'trustCompiler' in o}")
    R = [tuple(s[:4]) for s in D["refuted"]][-20:]; d = tempfile.mkdtemp(); open(d + "/Bad.lean", "w").write(HEAD + "".join(map(line, R))); o = subprocess.run([LEAN, d + "/Bad.lean"], capture_output=True, text=True).stdout; print(f"refuted sentences offered to Lean: {len(R)}, refused: {len({l.split(':')[1] for l in o.splitlines() if 'error' in l})}") if R else print("no refuted sentence to offer")
if __name__ == "__main__": {"run": run, "lean": lean, "short": short}[sys.argv[1]]()
