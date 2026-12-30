"""python3 -I check.py : both counts again from the stored equations, compared with the saved outputs; the locked files by hash"""
import hashlib, os, subprocess, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for l in open("LOCKED.sha256"):
    p = l.split()
    if len(p) == 2 and len(p[0]) == 64: assert hashlib.sha256(open(p[1], "rb").read()).hexdigest() == p[0], p[1]
for prog, out in ((["laws.py", "report"], "report.txt"), (["second.py"], "second.txt")):
    assert subprocess.run([sys.executable, "-I", "-B", *prog], capture_output=True, text=True, check=True).stdout == open(out).read(), out
print("OK: locked files unchanged, both counts equal the saved ones")
