"""Recalculates the 18 steps of study E181 from its published rows. Python 3 only.
git clone https://github.com/cainstudio/cain-42-study-e181-compounding-chains
python3 -I recalculate_e181.py cain-42-study-e181-compounding-chains [--write]"""
import collections, csv, io, json, statistics as st, sys
from pathlib import Path
H = Path(__file__).resolve().parent; B = Path(sys.argv[1]) / "bundle/e181-compounding-chains-2026-11-24"; D = collections.defaultdict(list)
for l in (B / "sealed_rows.jsonl").open(): r = json.loads(l); D[r["chain"], r["generation"]].append((r["campaign"], r["child_q"] - r["parent_q"]))
A = {(c, g["generation"]): g for c, G in json.loads((B / "ANALYSIS.json").read_text())["chains"].items() for g in G}; f = io.StringIO(); w = csv.writer(f, lineterminator="\n")
w.writerow("chain,generation,tasks,gain over parent,campaign interval low,campaign interval high,change (written by people)".split(",")); wrong = 0
for (c, g), R in sorted(D.items()):
    k = collections.defaultdict(list); [k[a].append(d) for a, d in R]; m = [st.fmean(v) for v in k.values()]; mean = st.fmean(d for _, d in R); half = 1.96 * st.stdev(m) / len(m) ** .5
    wrong += abs(mean - A[c, g]["task_mean"]) > 2e-6 or not (mean - half > 0) == A[c, g]["supported"]; w.writerow([c, g, len(R), f"{mean:.6f}", f"{mean-half:.4f}", f"{mean+half:.4f}", A[c, g]["change"].replace("add:", "")])
if "--write" in sys.argv: (H / "e181_steps.csv").write_text(f.getvalue())
same = (H / "e181_steps.csv").read_text() == f.getvalue(); print(len(D), "steps, different from the study's own numbers:", wrong, "| same as e181_steps.csv:", same); sys.exit(bool(wrong or not same))
