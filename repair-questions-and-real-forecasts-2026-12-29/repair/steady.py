"""steady.py PART PARTS | sum   the whole exam again with a limit on processor time instead of clock time, so that a busy computer cannot change a verdict"""
import glob, json, os, signal, sys
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import repair as K
if sys.argv[1] == "sum":
    L = lambda q: {(d["function"], d["bug"]): d for p in glob.glob(f"{H}/{q}-*.jsonl") for d in map(json.loads, open(p))}; a, b = L("rows"), L("steady"); print(len(a), len(b), "bugs; same edits chosen in", sum({k: v[0] for k, v in a[i]["pick"].items()} == {k: v[0] for k, v in b[i]["pick"].items()} for i in b), "; verdict different in", [i for i in b if a[i]["pick"] != b[i]["pick"]]); K.report(list(b.values()))
else:
    p, q = map(int, sys.argv[1:]); signal.signal(signal.SIGVTALRM, K.alarm); real = signal.setitimer; signal.ITIMER_REAL = signal.ITIMER_VIRTUAL
    with open(f"{H}/steady-{p}.jsonl", "w") as o: print(K.work([(n, m, k) for k in range(12) for n, m in K.EXAM.items()][p::q], o))
