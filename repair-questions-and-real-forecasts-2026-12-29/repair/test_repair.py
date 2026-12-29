import ast, os, random, signal, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import repair as K
signal.signal(signal.SIGALRM, K.alarm)
class T(unittest.TestCase):
    def test_every_edit_can_be_undone(self):
        for n in K.PILOT:
            env, f, t = K.load(n)
            for e in random.Random(1).sample(K.edits(t), 6):
                if e[1] == "not": continue
                b = K.apply(t, e); self.assertNotEqual(ast.dump(b), ast.dump(t)); self.assertIn(ast.dump(t), {ast.dump(K.apply(b, x)) for x in K.edits(b)})
    def test_original_equals_library(self):
        import importlib
        for n, m in {**K.PILOT, **K.EXAM}.items():
            env, f, t = K.load(n); g = K.build(env, t, f); mod, name = n.rsplit(".", 1); lib = getattr(importlib.import_module(mod), name); r = random.Random(2); out = set()
            for _ in range(100): x = m(r); a = K.run(g, x); self.assertEqual(a, K.run(lib, x), n); out.add(a)
            self.assertGreater(len(out), 1, n); self.assertLess(sum(o.startswith("error") for o in out), len(out), n)
    def test_endless_loop_stops(self): self.assertEqual(K.run(K.build({}, ast.parse("def f():\n while 1: pass"), "f"), ()), "too slow")
unittest.main()
