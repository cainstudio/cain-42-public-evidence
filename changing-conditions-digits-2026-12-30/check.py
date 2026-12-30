"""Compares the hashes, unpacks the raw rows and runs the locked counting program on them. Python 3 only, no packages.  python3 -I check.py [--write]"""
import gzip, hashlib, subprocess, sys, tempfile
from pathlib import Path
H = Path(__file__).resolve().parent; out = []; say = out.append; sha = lambda b: hashlib.sha256(b).hexdigest()
CHANGED = {}    # published files that differ from the locked ones: a folder name of our computer is left out
n = 0; away = []
for l in (H / "locked_before_the_seed.txt").read_text().splitlines():
    h, f = l.split()
    if not (H / f).exists(): away.append(f); continue
    n += 1
    assert sha((H / f).read_bytes()) == CHANGED.get(f, h), f"{f} was changed"
say(f"not included: {', '.join(away)}"); say(f"{n} files as locked before the seed was drawn" + (f"; in {len(CHANGED)} of them a folder name is left out" if CHANGED else ""))
with tempfile.TemporaryDirectory() as t:
    names = []; rows = 0
    for l in (H / "rows_sha256.txt").read_text().splitlines():
        h, f = l.split(); b = gzip.decompress((H / (f + ".gz")).read_bytes()); assert sha(b) == h, f"{f} was changed"
        (Path(t) / f).write_bytes(b); names.append(str(Path(t) / f)); rows += b.count(b"\n")
    say(f"{rows} raw rows in {len(names)} files, unchanged")
    say(subprocess.run([sys.executable, "-I", str(H / "count.py"), *names], capture_output=True, text=True, check=True).stdout.rstrip())
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H / "check.txt").write_text(t)
elif (H / "check.txt").read_text() != t: sys.exit("differs from check.txt")
