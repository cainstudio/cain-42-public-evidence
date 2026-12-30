"""Makes all five outputs again, side by side, and compares them with the files here. Python 3 only.  python3 check.py"""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H = Path(__file__).resolve().parent; J = {"run1.txt": ["chain.py", "300", "1"], "run2.txt": ["chain.py", "150", "2"], "run3.txt": ["chain.py", "150", "3"], "shared.txt": ["shared.py", "200", "1"], "extra.txt": ["extra.py"]}
def one(k): return k, subprocess.run([sys.executable, "-B", str(H / J[k][0]), *J[k][1:]], capture_output=True, text=True, check=True).stdout == (H / k).read_text()
with ThreadPoolExecutor(3) as p: R = dict(p.map(one, J))
[print("same" if v else "DIFFERENT", k) for k, v in R.items()]; sys.exit(not all(R.values()))
