"""Runs the exam once. run_exam.py RECORD -> rows/RECORD.csv and rows/RECORD.json. run_exam.py join -> rows.csv + ROWS.sha256. Only with the release file (newsets.go) and never twice."""
import sys, csv, json, hashlib
from pathlib import Path
sys.path.insert(0, "HOME_/d109"); import newsets as N, exam as X
H = Path(__file__).resolve().parent
def frozen(): 
    for l in (H / "FROZEN.sha256").read_text().splitlines():
        h, f = l.split()
        if hashlib.sha256(Path(f if f[0] == "/" else H / f).read_bytes()).hexdigest() != h: raise SystemExit(f"{f} differs from the frozen version")
def one(r, data, out):
    L, rep = N.load(r, data); f = N.RECORDS[r]; rep.update(starts_used=0, event_rates=None, left_later=None); R = []
    if L:
        G, rep["left_later"] = X.prep([y for _, y in L], N.SEASON[f[1]], N.AHEAD[f[1]])
        if len(G["f"]) >= N.LEAST: R, rate, rep["starts_used"] = X.judge(G); rep["event_rates"] = None if rate is None else [round(float(x), 4) for x in rate]
    with open(out / f"{r}.csv", "x", newline="") as h: csv.writer(h).writerows([f[0], r, c, w, repr(float(v))] for c, w, v in R)
    with open(out / f"{r}.json", "x") as h: json.dump(rep, h, indent=1)
    return rep
def join(out, to):
    T = "".join((out / f"{r}.csv").read_text() for r in N.RECORDS)           # stops if a record is missing
    with open(to / "rows.csv", "x") as h: h.write(T)
    with open(to / "ROWS.sha256", "x") as h: h.write(f"{hashlib.sha256(T.encode()).hexdigest()}  rows.csv\n")
if __name__ == "__main__":
    frozen(); N.go(); (H / "rows").mkdir(exist_ok=True)
    if sys.argv[1] == "join": join(H / "rows", H)
    else: print(json.dumps(one(int(sys.argv[1]), N.DATA, H / "rows")))
