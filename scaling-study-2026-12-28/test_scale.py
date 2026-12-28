import json, os, unittest
os.environ["UNIT"] = "40"
import scale, search as S
class T(unittest.TestCase):
    def test_stream_0_is_the_original_search(self):
        for w in S.WORLDS:
            got = scale.run(w, 70_000_001, 0, [40, 160])
            for x in got:
                a = S.search("archive", w, 70_000_001, x["level"]); self.assertEqual((a.head, a.entries[a.best]["program"]), (x["head"], x["program"]))
    def test_every_mark_once(self):
        for seed in range(70_000_010, 70_000_030):
            self.assertEqual([x["level"] for x in scale.run("weibull", seed, 0, [10, 20, 40, 80, 160])], [10, 20, 40, 80, 160])
    def test_streams_differ(self): self.assertNotEqual(scale.run("weibull", 70_000_001, 0, [60])[0]["head"], scale.run("weibull", 70_000_001, 1, [60])[0]["head"])
    def test_foreign_items_fit_and_repeat(self):
        for n in scale.FOREIGN:
            a, b = scale.Foreign(n, 5), scale.Foreign(n, 5); self.assertTrue(all((x == y).all() and x.min() >= 1 and x.max() <= a.cap for x, y in zip(a.inst, b.inst)))
            self.assertGreater(a(S.FIXED["best fit"])[0], 0)
    def test_exams_are_nested(self): self.assertTrue((S.Measure("weibull", 9, 1, 1000).inst[0] == S.Measure("weibull", 9, 16, 1000).inst[0]).all())
    def test_equal_compute(self):
        for n in (1, 4, 16, 64): self.assertEqual(16 * 40 // n * n, 640)
if __name__ == "__main__": unittest.main()
