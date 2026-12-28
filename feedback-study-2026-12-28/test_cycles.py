import os, unittest
os.environ["BUDGET"] = "60"
import cycles as C, search as S
from archive import sha
class T(unittest.TestCase):
    def test_without_memory_it_is_the_original_search(self):
        for w in S.WORLDS: a, b = C.search(w, 70_000_001, 150, S.IMPROVER, [])[0], S.search("archive", w, 70_000_001, 150); self.assertEqual((a.head, a.best), (b.head, b.best))
    def test_a_worse_program_is_never_verified(self): self.assertLess(C.verified("weibull", 70_000_001, S.FIXED["worst fit, old bins first"]), 0)
    def test_only_verified_programs_enter(self):
        for n in range(3):
            x = C.line((n, "programs")); ok = 0
            for y in x["rows"][:8]: self.assertEqual(y["given"], min(5, ok)); ok += y["verified_gain"] > 0
    def test_same_compute(self):
        for arm in C.ARMS:
            for y in C.line((0, arm))["rows"]: self.assertEqual(y["measured"] + (10 if arm.startswith("programs") else 0), 60)
    def test_first_cycle_is_equal_where_nothing_is_known(self):
        a, b = C.line((1, "no feedback"))["rows"][0], C.line((1, "strategy"))["rows"][0]; self.assertEqual(a["head"], b["head"])
        a, b = C.line((1, "programs"))["rows"][0], C.line((1, "programs, results ignored"))["rows"][0]; self.assertEqual(a["head"], b["head"])
    def test_advice_has_limits(self):
        v = [C.advise({"grow": [1000, 1000]})[k] for k in S.KINDS]; self.assertTrue(all(.25 <= x <= 4 for x in v)); self.assertEqual(C.advise({"grow": [9, 1]})["elite"], 0.0)
if __name__ == "__main__": unittest.main()
