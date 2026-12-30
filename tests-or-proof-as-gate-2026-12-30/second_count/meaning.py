"""Second truth for test 174: each final program against the MEANING of its task (written here by hand), on all 2^32 inputs, in C made here.
From the maker only the table of constants of a task is used, because programs refer to it by number.   meaning.py ROWS OUT PART PARTS | meaning.py self"""
import json, random, subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
M = 2**32; KINDS = ["cap", "floor", "abs", "sign", "roundup", "rounddown", "satadd", "merge", "eqswap", "lowbit"]
def meaning(name):
    r = random.Random("d174-" + name); ks = [r.choice(KINDS) for _ in range(4)]; o = "uint32_t s=x;"
    for k in ks:
        c = r.choice([r.randrange(1, 256), r.randrange(256, 65536), r.randrange(65536, M)]); j = r.randrange(1, 12); d = r.randrange(M) if k in ("merge", "eqswap") else 0; m = 2**j - 1
        o += {"cap": f"s=s>{c}u?{c}u:s;", "floor": f"s=(int32_t)s<(int32_t){c}u?{c}u:s;", "abs": "s=(int32_t)s<0?0u-s:s;", "sign": "s=s==0?0u:(s>>31?0xffffffffu:1u);", "roundup": f"s=(s+{m}u)&~{m}u;", "rounddown": f"s&=~{m}u;",
              "satadd": f"s=s>0xffffffffu-{c}u?0xffffffffu:s+{c}u;", "merge": f"s=(s&{c}u)|({d}u&~{c}u);", "eqswap": f"s=s=={c}u?{d}u:s;", "lowbit": "s&=0u-s;"}[k]
    return ks, o
def code(prog, cs, v):
    f = 1 + len(cs); w = lambda i: "x" if i == 0 else f"{cs[i - 1]}u" if i < f else f"{v}_{i - f}"; o = ""
    for i, (q, a, b) in enumerate(prog):
        a, b = w(a), w(b); o += f"uint32_t {v}_{i}=" + {"add": f"{a}+{b}", "sub": f"{a}-{b}", "and": f"{a}&{b}", "or": f"{a}|{b}", "xor": f"{a}^{b}", "shl": f"{a}<<({b}%32)", "shr": f"{a}>>({b}%32)", "sar": f"(uint32_t)((int32_t){a}>>({b}%32))", "ltu": f"({a}<{b})?1u:0u", "lts": f"((int32_t){a}<(int32_t){b})?1u:0u", "eq": f"({a}=={b})?1u:0u"}[q] + ";"
    return o, w(f + len(prog) - 1) if prog else "x"
def check(name, progs, folder):
    """number of wrong inputs for each program"""
    import core
    t = core.Task(name); ks, spec = meaning(name); assert ks == t.kinds, name; body = spec; n = len(progs)
    for i, p in enumerate(progs): c, r = code(p, t.cs, f"p{i}"); body += c + f"e{i}+=s!={r};"
    f = f"{folder}/{name}"; Z = lambda s: "".join(s.replace("#", str(i)) for i in range(n))
    open(f + ".c", "w").write("#include <stdint.h>\n#include <stdio.h>\nint main(){" + Z("uint64_t b#=0;") + "for(uint32_t h=0;h<65536;h++){" + Z("uint32_t e#=0;") + "for(uint32_t l=0;l<65536;l++){uint32_t x=h*65536u+l;" + body + "}" + Z("b#+=e#;") + "}" + Z('printf("%llu ",(unsigned long long)b#);') + "}")
    subprocess.run(["gcc", "-O3", "-march=native", "-w", "-fwrapv", "-o", f, f + ".c"], check=True); out = subprocess.run([f], capture_output=True, text=True, check=True).stdout.split(); os.remove(f); os.remove(f + ".c"); return [int(x) for x in out]
if __name__ == "__main__":
    import core, tempfile, time
    tmp = tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(__file__)))
    if sys.argv[1] == "self":
        def one(i):
            n = f"selfcheck-{i}"; p = core.text(core.Task(n).p); q = [list(z) for z in p]; q[len(q) // 2][0] = "xor" if q[len(q) // 2][0] != "xor" else "add"; return check(n, [p, q], tmp)
        a = time.time(); R = list(ThreadPoolExecutor(3).map(one, range(24))); print("original programs wrong:", sum(r[0] > 0 for r in R), "of 24; damaged programs caught:", sum(r[1] > 0 for r in R), f"{time.time() - a:.0f} s")
    else:
        k, n = int(sys.argv[3]), int(sys.argv[4]); J = {}
        for l in open(sys.argv[1]):
            r = json.loads(l)
            if int(r["task"].split("-")[1]) % n == k: J.setdefault(r["task"], {}).setdefault(json.dumps(r["rows"][-1]["prog"]), []).append(r["arm"])
        def one(t): ps = list(J[t]); return [dict(task=t, arms=J[t][p], wrong=w) for p, w in zip(ps, check(t, [json.loads(p) for p in ps], tmp))]
        with open(f"{sys.argv[2]}_{k}.jsonl", "w") as o:
            for R in ThreadPoolExecutor(3).map(one, J): o.writelines(json.dumps(r) + "\n" for r in R)
    os.rmdir(tmp)
