"""Prover, engine and exhaustive truth must agree on right and on slightly changed programs."""
import core, random, tempfile
r = random.Random(5); d = tempfile.mkdtemp(); n = {"proven": 0, "refuted": 0}
for i in range(14):
    t = core.Task(f"test-{i}"); p = core.copy(t.p)
    if i % 4: j = r.randrange(p.n); p.op[j] = r.randrange(11)
    v, cx = core.prove(t, p); wrong, first = core.truth(t.name, core.text(p), d); assert v != "unknown" and (v == "proven") == (wrong == 0), (i, v, wrong); n[v] += 1
    if cx is not None:
        y = (core.C.c_uint32 * 1)(); core.L.out(core.C.byref(p), core.U([cx]), 1, t.c, t.nc, y); assert y[0] != t.out([cx])[0], "counterexample is none"
        core.L.out(core.C.byref(p), core.U([first]), 1, t.c, t.nc, y); assert y[0] != t.out([first])[0]
print("agree", n)
