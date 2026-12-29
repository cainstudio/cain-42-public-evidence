import sys, unittest
from pathlib import Path
sys.dont_write_bytecode = True; sys.path.insert(0, str(Path(__file__).resolve().parent)); import truth as T
def world(E, U=()): w = T.World(1, "linear", "no hidden"); w.order = [0, 1, 2, 3, 4]; w.E = {k: (1., "line") for k in E}; w.U = list(U); return w
def see(w): R = T.corr([w.row() for _ in range(2000)]); return R, T.pc(R, 2000)
class Q(unittest.TestCase):
    def test_collider(t): t.assertEqual(see(world([(0, 2), (1, 2)]))[1], {(0, 2), (1, 2)})
    def test_chain_has_no_direction(t): t.assertEqual(see(world([(0, 1), (1, 2)]))[1], set())        # nobody can tell from watching
    def test_coin_chain(t): t.assertEqual(T.coin(world([(0, 1), (1, 2)]), 2000), {(0, 1), (1, 2), (0, 2)})
    def test_hidden_cause_fools_watching_not_the_coin(t):
        w = world([], [(0, 1, 1., 1.)]); t.assertTrue(T.dep(see(w)[0], 2000, 0, 1, (2, 3, 4))); t.assertEqual(T.coin(w, 2000), set())
    def test_partial(t): R, _ = see(world([(0, 1), (1, 2)])); t.assertTrue(T.dep(R, 2000, 0, 2, ())); t.assertFalse(T.dep(R, 2000, 0, 2, (1,)))
    def test_truth_is_transitive(t): t.assertEqual(world([(0, 1), (1, 2), (2, 4)]).causes(), {(0, 1), (0, 2), (0, 4), (1, 2), (1, 4), (2, 4)})
if __name__ == "__main__": unittest.main()
