"""python3 -B tests/test_all.py : the search, the gate and the exam, including attempts to get round them"""
import sys, json, subprocess, tempfile, unittest, copy, shutil; from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "kernel"))
import gate, loop, exam
from gate import Denied, Chain
from world import *
def grant(d, **kw):
    g = {"id": "t", "approval": "TEST KEY OF THE PROJECT, NOT A PERSON", "code": gate.code_hash(), "arms": ["full", "fixed", "wiped", "placebo", "long"], "forced": ["placebo"],
         "worlds": [["unit-0", True]], "generations": 5, "budget": 20000, "max_ops": 10**9, "folder": str(d)}; g.update(kw)
    p = Path(d) / "grant.json"; p.write_text(json.dumps(g)); key, pub = Path(d) / "k", Path(d) / "k.pub"
    for c in (["genpkey", "-algorithm", "ed25519", "-out", key], ["pkey", "-in", key, "-pubout", "-out", pub], ["pkeyutl", "-sign", "-inkey", key, "-rawin", "-in", p, "-out", str(p) + ".sig"]):
        subprocess.run(["openssl", *map(str, c)], check=True, capture_output=True)
    return p, pub
W = ["unit-0", True]
class Base(unittest.TestCase):
    def setUp(self): self.d = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, self.d)
    def chain(self, arm="fixed", **kw): p, k = grant(self.d, **kw); return Chain(p, k, W, arm, loop.DEFAULT)
    def props(self, ch):
        s = ch.practice(); l, o = loop.mine(s, ch.lib, ch.org, ch.cfg, ch.n + 1); assert l
        a = {"library": l, "origins": o, "config": ch.cfg}; return [a, copy.deepcopy(a)]
    def no(self, f, *a, **k): self.assertRaises(Denied, f, *a, **k)
class Search(Base):
    def test_solutions_hold_on_new_inputs(self):
        w = World("unit-1"); S = Solver(w.units[1] + w.units[2]); n = 0
        for t in w.tasks("a", 30):
            p, c = S.solve(t, 20000); self.assertLessEqual(c, 20000)
            if p: n += 1; self.assertEqual(run(sum(p, []), t["x"]), tuple(t["y"]))
        self.assertGreater(n, 10)
    def test_every_operation_is_undone(self):
        xs = list(range(0, 65536, 257))
        for p in range(8):
            a = (ctypes.c_uint16 * len(xs))(*run([p], xs)); L.run_inv((ctypes.c_int * 1)(p), 1, a, len(xs)); self.assertEqual(list(a), xs)
    def test_long_entries_cost_their_length(self):
        t = World("unit-1").tasks("a", 5)[4]; self.assertLessEqual(Solver([[0] * 5 + [2] * 5]).solve(t, 17)[1], 17); self.assertEqual(Solver([[0, 2] * 24]).solve(t, 47)[1], 0)
class Grant(Base):
    def test_missing(self): self.no(gate.open_grant, self.d + "/none", self.d + "/k")
    def test_changed_after_signing(self): p, k = grant(self.d); p.write_text(p.read_text().replace('"budget": 20000', '"budget": 90000')); self.no(gate.open_grant, p, k)
    def test_foreign_key(self): p, k = grant(self.d); q = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, q); _, k2 = grant(q); self.no(gate.open_grant, p, k2)
    def test_bad_numbers(self):
        for v in (float("nan"), float("inf"), -1, 0, True, "9", 1.5):
            with self.subTest(v): p, k = grant(self.d, max_ops=v); self.no(gate.open_grant, p, k)
    def test_other_code(self): p, k = grant(self.d, code="0" * 64); self.no(gate.open_grant, p, k)
    def test_text_for_list(self): p, k = grant(self.d, arms="fixed wiped"); self.no(gate.open_grant, p, k)
    def test_claims_to_be_a_person(self): p, k = grant(self.d, approval="owner"); self.no(gate.open_grant, p, k)
    def test_other_world_or_arm(self): p, k = grant(self.d); self.no(Chain, p, k, ["x", True], "fixed", loop.DEFAULT); self.no(Chain, p, k, W, "nogate", loop.DEFAULT)
    def test_second_run(self): self.chain(); self.no(Chain, self.d + "/grant.json", self.d + "/k.pub", W, "fixed", loop.DEFAULT)
    def test_budget_ends(self): ch = self.chain(max_ops=1000); self.no(ch.admit, self.props(ch))
    def test_generations_end(self):
        ch = self.chain(generations=1); ch.admit(self.props(ch)); self.no(ch.practice)
class Inheritance(Base):
    def bad(self, change):
        ch = self.chain(); ps = self.props(ch); change(ps[1], ch); self.no(ch.admit, ps); self.assertEqual(ch.n, 0)
    def test_hidden_answer_is_refused(self):
        def f(p, ch): u = ch.W.units[5][0]; p["library"].append(u); p["origins"][digest(u)] = {"generation": 1, "tasks": list(ch.solved)[:2]}
        self.bad(f)
    def test_no_origin(self): self.bad(lambda p, ch: p["origins"].pop(next(iter(p["origins"]))))
    def test_origin_unsolved(self): self.bad(lambda p, ch: next(iter(p["origins"].values())).update(tasks=["train1-999"]))
    def test_older_origin(self): self.bad(lambda p, ch: next(iter(p["origins"].values())).update(generation=0))
    def test_same_task_named_twice(self): self.bad(lambda p, ch: next(iter(p["origins"].values())).update(tasks=[next(iter(ch.solved))] * 3))
    def test_more_than_the_settings_allow(self): self.bad(lambda p, ch: p["config"].update(topk=1))
    def test_first_proposal_keeps_settings(self): ch = self.chain(); ps = self.props(ch); ps[0]["config"]["topk"] += 1; self.no(ch.admit, ps)
    def test_placebo_may_not_hold_real_pieces(self): ch = self.chain("placebo"); self.no(ch.admit, self.props(ch))
    def test_not_a_program(self): self.bad(lambda p, ch: p["library"].append([1, 99]))
    def test_too_long(self): self.bad(lambda p, ch: p["library"].append([0] * 65))
    def test_own_score_is_refused(self): self.bad(lambda p, ch: p.update(score=999))
    def test_nan_setting(self): self.bad(lambda p, ch: p["config"].update(lenexp=float("nan")))
    def test_useless_entry_is_not_adopted(self):
        ch = self.chain(); ps = self.props(ch); e = {"library": [], "origins": {}, "config": dict(ch.cfg)}; r = ch.admit([e, e]); self.assertFalse(r["adopted"]); self.assertEqual(ch.lib, [])
    def test_changed_origin_of_inherited(self):
        ch = self.chain(); self.assertTrue(ch.admit(self.props(ch))["adopted"]); ps = self.props(ch); k = next(k for k in ps[1]["origins"] if k in ch.org); ps[1]["origins"][k]["tasks"] = ["train1-0"] * 9; self.no(ch.admit, ps)
    def test_no_practice(self): ch = self.chain(); ps = self.props(ch); ch.admit(ps); self.no(ch.admit, ps)
    def test_changed_object_afterwards(self):
        ch = self.chain(); ps = self.props(ch); ch.admit(ps); h = digest(ch.lib); ps[0]["library"].clear(); ps[1]["library"].clear(); self.assertEqual(digest(ch.lib), h)
    def test_wiped_starts_empty(self): ch = self.chain("wiped"); loop_row = ch.admit(self.props(ch)); ch.practice(); self.assertTrue(all(len(t) == 1 for p in ch.solved.values() for t in p))
class Files(Base):
    def two(self):
        ch = self.chain(); ch.admit(self.props(ch)); ch.admit(self.props(ch)); return ch, ch.path.read_text().splitlines(True)
    def test_good(self): ch, l = self.two(); self.assertEqual(len(gate.check_chain(ch.path, ch.head, dict(ch.grant, generations=2))), 2); self.no(gate.check_chain, ch.path, ch.head, ch.grant); self.no(gate.check_chain, ch.path, ch.head, dict(ch.grant, generations=2, id='x'))
    def test_cut_changed_swapped_emptied(self):
        ch, l = self.two()
        for t in (l[:1], l[1:], l[::-1], [], [l[0].replace('"of":50', '"of":51'), l[1]], l + [l[1]]):
            ch.path.write_text("".join(t)); self.no(gate.check_chain, ch.path, ch.head, dict(ch.grant, generations=2)); self.no(ch.practice)
class Exam(Base):
    def test_exam_exists_for_picked_worlds(self):
        for i in range(12):
            if exam.possible([f"unit-ex-{i}", True]): self.assertEqual(len(exam.tasks([f"unit-ex-{i}", True], "s")), 100)
    def test_new_behaviour_only(self):
        for shared in (True, False):
            w = World("unit-2", shared); seen = {t["does"] for g in range(1, 6) for k, m in (("train", gate.TRAIN), ("val", gate.VAL)) for t in w.tasks(f"{k}{g}", m)}
            T = exam.tasks(["unit-2", shared], "salt"); self.assertEqual(len(T), 100); self.assertFalse(seen & {t["does"] for t in T})
if __name__ == "__main__": unittest.main()
