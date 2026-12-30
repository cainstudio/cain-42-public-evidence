"""Plants one small error at a time in a copy of this repository's check_evidence.py and runs its tests: does any test notice?
Needs git and bubblewrap (bwrap): every changed program runs in a room without network where only a throwaway copy can be written.
plant.py COMMIT|here PART PARTS > planted_NAME_PART.csv        COMMIT: version from the history; here: the files in the folder above"""
import ast, copy, csv, subprocess, sys, tempfile
from pathlib import Path
R = Path(__file__).resolve().parents[1]; SWAP = {ast.Lt: ast.LtE, ast.LtE: ast.Lt, ast.Gt: ast.GtE, ast.GtE: ast.Gt, ast.Eq: ast.NotEq, ast.NotEq: ast.Eq, ast.In: ast.NotIn, ast.NotIn: ast.In, ast.Is: ast.IsNot, ast.IsNot: ast.Is}
def points(t):
    for n in ast.walk(t):
        if isinstance(n, ast.If): yield n, "rule off", lambda n: setattr(n, "test", ast.Constant(False))
        if isinstance(n, ast.BoolOp):
            yield n, "and/or exchanged", lambda n: setattr(n, "op", ast.Or() if isinstance(n.op, ast.And) else ast.And())
            for i in range(len(n.values)): yield n, f"part {i+1} dropped", lambda n, i=i: (n.values.pop(i), n.values.append(copy.deepcopy(n.values[0])) if len(n.values) == 1 else None)
        if isinstance(n, ast.Compare):
            for i, o in enumerate(n.ops):
                if type(o) in SWAP: yield n, f"{type(o).__name__} to {SWAP[type(o)].__name__}", lambda n, i=i, o=o: n.ops.__setitem__(i, SWAP[type(o)]())
        if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Add, ast.Sub)) and not any(isinstance(x, ast.JoinedStr) or isinstance(x, ast.Constant) and isinstance(x.value, str) for x in (n.left, n.right)): yield n, "plus/minus exchanged", lambda n: setattr(n, "op", ast.Sub() if isinstance(n.op, ast.Add) else ast.Add())
        if isinstance(n, ast.Constant) and isinstance(n.value, bool): yield n, "True/False exchanged", lambda n: setattr(n, "value", not n.value)
        if isinstance(n, ast.Expr) and isinstance(n.value, ast.Call) and isinstance(n.value.func, ast.Name) and n.value.func.id == "say": yield n, "alarm removed", lambda n: setattr(n, "value", ast.Constant(None))
def get(v, f): return (R / f).read_text() if v == "here" else subprocess.run(["git", "-C", str(R), "show", f"{v}:{f}"], check=True, capture_output=True, text=True).stdout
def room(program, tests):
    with tempfile.TemporaryDirectory(prefix="room") as d:
        (Path(d) / "check_evidence.py").write_text(program); (Path(d) / "test_check_evidence.py").write_text(tests); L = [x for p in ("lib", "lib64", "bin") if Path("/" + p).exists() for x in (("--symlink", f"usr/{p}", f"/{p}") if Path("/" + p).is_symlink() else ("--ro-bind", f"/{p}", f"/{p}"))]
        c = ["bwrap", "--ro-bind", "/usr", "/usr", *L, "--ro-bind", "/etc", "/etc", "--proc", "/proc", "--dev", "/dev", "--tmpfs", "/tmp", "--bind", d, "/work", "--unshare-all", "--die-with-parent", "--clearenv", "--setenv", "PATH", "/usr/bin:/bin", "--setenv", "HOME", "/tmp", "--chdir", "/work", "nice", "python3", "-B", "-m", "unittest", "-f", "test_check_evidence"]
        try: return subprocess.run(c, capture_output=True, timeout=30).returncode
        except subprocess.TimeoutExpired: return "too slow"
if __name__ == "__main__":
    v, part, parts = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); t = ast.parse(get(v, "check_evidence.py")); T = get(v, "test_check_evidence.py"); w = csv.writer(sys.stdout, lineterminator="\n")
    if room(ast.unparse(t), T) != 0: sys.exit("the tests fail on the unchanged program")
    if part == 0: w.writerow(["number", "line", "change", "place", "noticed"])
    for k in range(part, len(list(points(t))), parts):
        c = copy.deepcopy(t); n, what, do = list(points(c))[k]; line, old = n.lineno, ast.unparse(n).split("\n")[0][:90]; do(n); w.writerow([k, line, what, old, int(room(ast.unparse(ast.fix_missing_locations(c)), T) != 0)]); sys.stdout.flush()
