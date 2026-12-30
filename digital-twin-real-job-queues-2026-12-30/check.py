"""Recalculates every number of the page from the raw times of the real runs and the stored forecasts. Python 3 only.  python3 -I check.py [--write]
Error = |log(foretold / real mean time)|, averaged over the three changes of a system; 95% t intervals over systems."""
import csv, gzip, json, math, sys
from pathlib import Path
from statistics import fmean, stdev
H = Path(__file__).resolve().parent; out = []; say = out.append; T = {96: 1.985, 72: 1.994, 24: 2.069}
R = list(csv.DictReader(open(H / "forecasts.csv"))); S = {q["system"]["id"]: q for i in (8, 40, 72) for q in map(json.loads, gzip.open(H / f"real-{i}.jsonl.gz", "rt"))}
mean = lambda run: math.log(fmean(j[2] - j[0] for j in run))                 # a job: arrived, started, ended, workers busy
for r in R:
    q = S[int(r["id"])]; assert q["system"]["kind"] == r["kind"] and abs(mean(q["runs"][r["change"]]) - float(r["true"])) < 1e-4 and abs(mean(q["runs"]["base"]) - float(r["same"])) < 1e-4, "a real time differs"
say(f"{len(S)} systems, {len(R)} changes, {sum(len(v) for q in S.values() for v in q['runs'].values())} real jobs; real mean times agree with the raw times")
NAME = dict(same="nothing changes", formula="textbook queue formula", correlation="correlation only", plain="simplest twin", chosen="twin that chooses", a_plain="simplest twin, from the measured time", a_chosen="twin that chooses, from the measured time")
KIND = ("plain", "lock", "slow", "pause"); ids = lambda k: sorted({int(r["id"]) for r in R if k in (None, r["kind"])}); by = {}
for r in R: by.setdefault(int(r["id"]), []).append(r)
err = lambda i, m: fmean(abs(float(r[m]) - float(r["true"])) for r in by[i])
def ci(v): h = T[len(v)] * stdev(v) / len(v) ** .5; return f"{fmean(v):+.3f} ({fmean(v) - h:+.3f} to {fmean(v) + h:+.3f})"
say("\nerror" + " " * 41 + "all" + "".join(f"{k:>8}" for k in KIND))
for m, n in NAME.items(): say(f"{n:42}{fmean(err(i, m) for i in ids(None)):7.3f}" + "".join(f"{fmean(err(i, m) for i in ids(k)):8.3f}" for k in KIND))
diff = lambda a, b, k=None: ci([err(i, a) - err(i, b) for i in ids(k)])
say("\ndifference, minus is better for the first")
for a, b, k in (("chosen", "same", None), ("chosen", "correlation", None), ("chosen", "plain", None), ("a_plain", "same", None), ("a_plain", "correlation", None), ("a_chosen", "a_plain", None), *(("a_chosen", "a_plain", k) for k in KIND), ("a_plain", "same", "pause"), ("chosen", "same", "pause")): say(f"{NAME[a]} minus {NAME[b]}, {k or 'all'}: {diff(a, b, k)}")
one = {i: by[i][0] for i in by}; say("\nalarm above 2: " + ", ".join(f"{k} {sum(float(one[i]['alarm']) > 2 for i in ids(k))} of {len(ids(k))}" for k in KIND))
known = [i for i in by if one[i]["kind"] != "pause"]; bad = [i for i in known if err(i, "chosen") > .5]; good = [i for i in known if i not in bad]; al = lambda i: float(one[i]["alarm"])
say(f"known kinds: alarm against errors above .5, area {fmean((al(a) > al(b)) + (al(a) == al(b)) / 2 for a in bad for b in good):.2f} (chance .50)")
say(f"right structure chosen in {sum(one[i]['choice'] == one[i]['kind'] for i in known)} of {len(known)}")
say(f"known kinds: simulator told the truth {fmean(fmean(abs(float(r['told']) - float(r['true'])) for r in by[i]) for i in known):.3f}, twin that chooses {fmean(err(i, 'chosen') for i in known):.3f}")
say(f"twin that chooses: real value inside its 95% range in {100 * fmean(abs(float(r['chosen']) - float(r['true'])) < 1.96 * float(r['chosen_sd']) for r in R):.0f}%")
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H / "check.txt").write_text(t)
elif (H / "check.txt").read_text() != t: sys.exit("differs from check.txt")
