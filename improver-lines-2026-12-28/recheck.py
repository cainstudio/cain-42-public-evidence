"""python3 recheck.py results [N]     A second program, written apart from analyse.py: decisions, intervals, and N scores calculated again (default 48)."""
import json, math, random, sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from lines import IMPROVER, drift, one, sha
T11 = 2.2009851600829                       # two-sided 95 % point of Student's t with 11 degrees of freedom


def main():
    o = Path(sys.argv[1]); n = int(sys.argv[2]) if len(sys.argv) > 2 else 48; bad = 0
    rows = [json.loads(x) for x in (o / "rows.jsonl").open()]; lines = [json.loads((o / f"line_{i:02}.json").read_text())["generations"] for i in range(12)]
    for i, line in enumerate(lines):        # the rule of the plan: adopted only if t > 1.67; the next generation starts from the adopted one
        now = IMPROVER
        for g in line:
            d = g["confirm_differences"]; m = sum(d) / len(d) if d else 0; v = sum((x - m) ** 2 for x in d) / (len(d) - 1) if d else 0
            ok = v > 0 and m / math.sqrt(v / len(d)) > 1.67
            wrong = g["parent"] != now or (g["decision"] == "ADOPTED") != ok or len(g["proposals"]) != 16 or (d and len(d) != 40)
            now = g["proposed"] if ok else now; bad += wrong or g["incumbent"] != now
    print("decisions checked:", sum(map(len, lines)), "wrong:", bad)
    score = defaultdict(dict)
    for r in rows: score[r["world"], r["name"], r["line"]][r["task"]] = r["hidden"]
    assert len(rows) == 12 * 30 * 2 * 6 and all(len(s) == 30 for s in score.values())
    for w, new, old in (("weibull", "generation 3", "start"), ("weibull", "generation 3", "random changes"), ("weibull", "generation 3", "generation 1"), ("uniform", "generation 3", "start")):
        d = [100 * sum(score[w, old, i][t] - score[w, new, i][t] for t in range(30)) / 30 for i in range(12)]; m = sum(d) / 12; h = T11 * math.sqrt(sum((x - m) ** 2 for x in d) / 11 / 12)
        print(f"{w}: {new} against {old}: {m:+.3f} [{m - h:+.3f}, {m + h:+.3f}]")
    def setting(r):
        L = lines[r["line"]]
        return IMPROVER if r["name"].startswith("start") else drift(r["line"], r["task"], sum(g["decision"] == "ADOPTED" for g in L)) if r["name"] == "random changes" else L[int(r["name"][-1]) - 1]["incumbent"]
    some = random.Random(7).sample(rows, n); jobs = [(r["world"], r["seed"], setting(r), r["budget"]) for r in some]
    if any(sha(j[2]) != r["improver"] for j, r in zip(jobs, some)): bad += 1; print("settings differ from the record")
    with ProcessPoolExecutor(4) as pool: again = list(pool.map(one, jobs))
    different = sum(a["hidden"] != r["hidden"] or a["head"] != r["head"] for a, r in zip(again, some)); print("scores calculated again:", n, "different:", different)
    sys.exit(bool(bad or different))


if __name__ == "__main__": main()
