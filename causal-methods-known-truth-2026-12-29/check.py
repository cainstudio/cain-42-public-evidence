"""Runs the report again from the raw rows and compares it with the stored one. truth.py itself is left as it was in the exam. python3 -I check.py"""
import subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent
r = subprocess.run([sys.executable, "-I", str(H / "truth.py"), "report"], cwd=H, capture_output=True, text=True); print(r.stdout, end="")
if r.returncode: sys.exit(r.stderr)
if r.stdout != (H / "report.txt").read_text(): sys.exit("the output differs from report.txt")
