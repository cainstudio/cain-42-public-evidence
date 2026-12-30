"""alter.py REPO PART PARTS [SECONDS PACKAGE ...] > rows     see PLAN.md; a command that hits the time limit is no alarm: the change is "undecided" unless another command notices it"""
import gzip, json, random, re, shutil, subprocess, sys, tempfile, importlib.util
from pathlib import Path
R, part, parts = Path(sys.argv[1]).resolve(), int(sys.argv[2]), int(sys.argv[3]); LIMIT = float((sys.argv[4:] or [20])[0]); ONLY = sys.argv[5:]
D = Path(tempfile.mkdtemp(prefix="d121-")); W = D / "repo"; shutil.copytree(R, W, symlinks=True)
sp = importlib.util.spec_from_file_location("c", R / "check_evidence.py"); C = importlib.util.module_from_spec(sp); sys.dont_write_bytecode = True; sp.loader.exec_module(C)
NUM = re.compile(r"(?<![\w.])-?\d+(?:\.\d+)?(?:e[-+]?\d+)?(?![\w])", re.I)
LIB = [x for p in ("lib", "lib64", "bin") for x in ("--symlink", f"usr/{p}", f"/{p}")]
def run(folder, cmd):
    c = ["bwrap", "--ro-bind", "/usr", "/usr", *LIB, "--ro-bind", "/etc", "/etc", "--proc", "/proc", "--dev", "/dev", "--tmpfs", "/tmp", "--bind", str(W), "/w", "--unshare-all", "--die-with-parent", "--clearenv", "--setenv", "PATH", "/usr/bin:/bin", "--setenv", "HOME", "/tmp", "--setenv", "PYTHONDONTWRITEBYTECODE", "1", "--setenv", "OMP_NUM_THREADS", "1", "--chdir", "/w/" + folder, "nice", "-n", "15", *cmd]
    try: r = subprocess.run(c, capture_output=True, timeout=LIMIT); return r.returncode, r.stdout
    except subprocess.TimeoutExpired: return "slow", b""
def restore(n): shutil.rmtree(W / n); shutil.copytree(R / n, W / n, symlinks=True)
def commands(n, e):
    out = []
    for c in e["reproduce"]:
        for one in re.split(r"&&|;", c):
            m = re.fullmatch(r"\s*(?:cd \S+\s*)?(python3?(?:\s+-\w+)*\s+[\w./-]+\.py(?:\s+[\w./=:-]+)*)\s*", one)
            if m and "--write" not in one:
                a = m[1].split(); p = next(x for x in a if x.endswith(".py")); a[0] = "python3"
                if (R / n / p).exists(): out.append(a)
                elif (R / p).exists() and p.startswith(n): i = a.index(p); a[i] = p[len(n) + 1:]; out.append(a)
    return out
P = sorted(p.parent for p in R.rglob("evidence.json") if ".git" not in p.parts and (not ONLY or p.parent.name in ONLY))
for f in P[part::parts]:
    n = f.relative_to(R).as_posix(); e = json.loads((f / "evidence.json").read_text()); good, left = [], []
    for c in commands(n, e):
        a = run(n, c); b = run(n, c); restore(n)
        (good if a[0] == 0 and a == b else left).append((c, a) if a[0] == 0 and a == b else [" ".join(c), str(a[0]) if a == b else "output changes"])
    base = set(C.check(f)[1]); g = random.Random(f"121 {n}"); F = []
    for r in e["raw_results"]:
        q = f / r
        try: t = gzip.decompress(q.read_bytes()).decode() if r.endswith(".gz") else q.read_text()
        except (UnicodeDecodeError, OSError): continue
        L = t.split("\n"); N = [i for i, l in enumerate(L) if any(re.search("[1-9]", m[0]) for m in NUM.finditer(l))]
        if N: F.append((r, L, N))
    print(json.dumps(dict(package=n, commands=[" ".join(c) for c, _ in good], left_out=left, files=len(F))), flush=True)
    for k in range(6 if F and good else 0):
        r, L, N = g.choice(F); i = g.choice(N); m = g.choice([m for m in NUM.finditer(L[i]) if re.search("[1-9]", m[0])]); j = m.start() + re.search("[1-9]", m[0]).start(); d = g.choice([x for x in "123456789" if x != L[i][j]]); K = list(L); K[i] = L[i][:j] + d + L[i][j + 1:]; t = "\n".join(K)
        (W / n / r).write_bytes(gzip.compress(t.encode()) if r.endswith(".gz") else t.encode()); C.seal(W / n); seal = sorted(set(C.check(W / n)[1]) - base); res = [run(n, c) for c, _ in good]
        kind = "noticed" if seal or any(x[0] not in (0, "slow") for x in res) else "undecided" if any(x[0] == "slow" for x in res) else "only visible" if any(x[1] != a[1] for x, (_, a) in zip(res, good)) else "not noticed"
        print(json.dumps(dict(package=n, change=k, file=r, line=i + 1, old=m[0], new=m[0][:j - m.start()] + d + m[0][j - m.start() + 1:], result=kind, by="checker" if seal else "", codes=[x[0] for x in res])), flush=True); restore(n)
shutil.rmtree(D)
