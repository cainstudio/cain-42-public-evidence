"""python -m unittest test_archive"""
import copy, random, unittest
from archive import rebuild
from lines import vary
from search import *
class T(unittest.TestCase):
    @classmethod
    def setUpClass(c): c.a = search("archive", "weibull", 910001, 200)
    def test_rebuilt_from_entries_with_every_score_measured_again(s):
        b = rebuild(s.a.entries, Measure("weibull", 910001, 4, 1000)); s.assertEqual((b.head, b.cells), (s.a.head, s.a.cells))
    def test_same_seed_same_archive(s): s.assertEqual(search("archive", "weibull", 910001, 200).head, s.a.head)
    def test_every_changed_field_is_found(s):
        for k, v in dict(train=0.0, parent=0, program=["item"], change=["x"], decision="KEPT?", improver_sha256="0" * 64, generation=99, cell=[0, 0], behaviour=[0, 0], prev="1" * 64).items():
            e = copy.deepcopy(s.a.entries); e[150][k] = v
            with s.assertRaises(ValueError, msg=k): rebuild(e)
    def test_an_invented_score_with_a_new_chain_is_found_by_measuring(s):
        from archive import Archive
        f = Archive(s.a.tag)
        for e in s.a.entries: f.add(e["program"], e["parent"], e["change"], e["train"] * (.5 if e["n"] == 150 else 1), tuple(e["cell"]), e["behaviour"], e["improver_sha256"])
        rebuild(f.entries)                                            # the chain alone does not show it
        with s.assertRaises(ValueError): rebuild(f.entries, Measure("weibull", 910001, 4, 1000))
    def test_removed_and_swapped_entries(s):
        e = s.a.entries
        for bad in (e[:50] + e[51:], e[:50] + [e[51], e[50]] + e[52:]):
            with s.assertRaises(ValueError): rebuild(bad)
    def test_a_cut_end_shows_only_against_the_known_head(s): s.assertNotEqual(rebuild(s.a.entries[:-1]).head, s.a.head)
    def test_weak_candidates_stay_parents_and_lines_are_complete(s):
        used = {e["parent"] for e in s.a.entries if e["parent"] is not None}; s.assertTrue(any(s.a.entries[p]["train"] > s.a.entries[0]["train"] for p in used))
        l = s.a.lineage(s.a.best); s.assertEqual(l[0], 0); s.assertTrue(all(s.a.entries[b]["parent"] == a for a, b in zip(l, l[1:])))
    def test_rollback_keeps_the_past(s): b = s.a.rollback(100); s.assertEqual((len(b.entries), b.head, len(s.a.entries)), (100, s.a.entries[99]["hash"], 200))
    def test_front_and_novelty(s):
        f = [(s.a.entries[n]["train"], size(s.a.entries[n]["program"])) for n in s.a.pareto()]; s.assertTrue(all(a[0] <= b[0] and a[1] > b[1] for a, b in zip(f, f[1:])))
        s.assertGreater(s.a.novelty([5, 5]), s.a.novelty(s.a.entries[0]["behaviour"]))
    def test_equal_number_of_measurements(s):
        for arm in ("random", "greedy", "restarts", "archive"): s.assertEqual(search(arm, "uniform", 910002, 100).calls, 100, arm)
    def test_the_improver_changes_only_itself(s): s.assertEqual(set(vary(IMPROVER, random.Random(1))), set(IMPROVER))
if __name__ == "__main__": unittest.main()
