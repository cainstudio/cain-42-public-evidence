"""python3 -I -B tests/run_all.py     First all attacks and honest controls, then every test class in its own process. Writes attack_report.json and test_results.json."""
import json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H = Path(__file__).resolve().parent; py = [sys.executable, "-I", "-B"]; a = subprocess.run(py + [str(H / "attacks.py")], capture_output=True, text=True); print(a.stdout + a.stderr[-2000:], end="")
def go(c): r = subprocess.run(py + [str(H / "test_all.py"), "-v", c], capture_output=True, text=True); return c, r.returncode, re.findall(r"^(test_\w+) .*?(?:\n.*?)??\.\.\. (.*)$", r.stderr, re.M), r.stderr
with ThreadPoolExecutor(5) as p: X = list(p.map(go, re.findall(r"^class (\w+)\((?:Base|unittest)", (H / "test_all.py").read_text(), re.M)))
X = [x for x in X if x[0] != "Base"]; T = {f"{c}.{n}": r for c, _, L, _ in X for n, r in L}; want = len(re.findall(r"^    def test_", (H / "test_all.py").read_text(), re.M))
for c, code, L, e in X: print(f"{'ok    ' if not code else 'FAILED'} {c}: {len(L)}"); print(e[-3000:] if code else "", end="")
good = sum(r == "ok" for r in T.values()); skipped = [n for n, r in T.items() if r.startswith("skipped")]; done = not a.returncode and all(not c for _, c, _, _ in X) and good == want
(H / "test_results.json").write_text(json.dumps(dict(tests=want, passed=good, skipped=skipped, attacks_as_expected=not a.returncode, results=dict(sorted(T.items()))), indent=1) + "\n")
print(f"{good} of {want} tests passed, {len(skipped)} skipped; attacks as expected: {not a.returncode}"); sys.exit(not done)
