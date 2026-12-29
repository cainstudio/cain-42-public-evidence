"""Unpacks the raw rows, checks the hashes, counts the ten tests twice. python3 -I check.py"""
import hashlib, re, subprocess, sys, tarfile, tempfile
from pathlib import Path
def near(x, y):
    """The second program reads the files in the order of the disk, so its random drawing differs between computers. Means, sizes and verdicts must be equal."""
    A, B = x.splitlines(), y.splitlines(); num = r"[+-]\d\.\d{4}"
    for a, b in zip(A, B):
        p, q = re.findall(num, a), re.findall(num, b)
        if re.sub(num, "#", a) != re.sub(num, "#", b) or p[:1] != q[:1] or any(abs(float(u) - float(v)) > .001 for u, v in zip(p, q)): return False
    return len(A) == len(B)
H = Path(__file__).resolve().parent; bad = 0
for l in (H / "FROZEN.sha256").read_text().splitlines():
    h, n = l.split("  ")
    if (H / n).is_file(): ok = hashlib.sha256((H / n).read_bytes()).hexdigest() == h; bad += not ok; print(n, "as frozen" if ok else "CHANGED")
with tempfile.TemporaryDirectory() as t:
    with tarfile.open(H / "rows.tar.xz") as f: f.extractall(t, filter="data") if hasattr(tarfile, "data_filter") else f.extractall(t)
    n = sum(sum(1 for _ in open(p)) for p in Path(t, "rows").glob("*.tsv")); print(f"{n} rows")
    P = [(o, subprocess.Popen([sys.executable, "-I", H / p, Path(t, "rows")], stdout=subprocess.PIPE, text=True)) for p, o in (("exam.py", "exam-report.txt"), ("second_count.py", "second-count.txt"))]
    for o, p in P: x = p.communicate()[0]; y = (H / o).read_text(); ok = p.returncode == 0 and (x == y or o == "second-count.txt" and near(x, y)); bad += not ok; print(o, "DIFFERENT" if not ok else "comes out the same" if o == "exam-report.txt" else "same means and verdicts, interval ends within 0.001")
print("all right" if not bad else f"{bad} problems"); sys.exit(bool(bad))
