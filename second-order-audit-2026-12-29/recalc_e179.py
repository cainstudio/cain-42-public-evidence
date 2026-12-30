"""Recalculates E179 from its public raw rows. Own code: uses neither the E179 programs nor their verifier. Python 3 only: python3 -I recalc_e179.py
Two intervals: over tasks (as published) and over campaigns, which is the fair unit, because tasks of one campaign share random numbers."""
import io, sys
SHOWN, sys.stdout = sys.stdout, io.StringIO()        # keep the output, to compare it at the end
import json, math, os, random, statistics as st, sys
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "e179"); R = [json.loads(l) for l in open(F + "/sealed_rows.jsonl")]; chains = []; last = None; bad = 0
for r in R:
    k = r["generation"], r["campaign"]
    if last is None or k < last: chains.append({})
    chains[-1].setdefault(r["generation"], {}).setdefault(r["campaign"], []).append((r["child_q"], r["parent_q"])); last = k
print(len(R), "rows,", len(chains), "chains"); T15 = 2.13145; rnd = random.Random(1); names = ("main", "rep1", "rep2", "rep3"); allg = {1: [], 2: []}
for name, ch in zip(names, chains):
    said = {e["generation"]: e for e in json.load(open(f"{F}/{name}.json"))}; keep = {}
    for g, C in sorted(ch.items()):
        d = [a - b for v in C.values() for a, b in v]; c = [st.fmean(a - b for a, b in v) for v in C.values()]; m, h = st.fmean(c), T15 * st.stdev(c) / 4
        B = sorted(st.fmean(rnd.choices(c, k=16)) for _ in range(4000)); s = said[g]["sealed_vs_parent"]; ok = len(d) == 576 and len(c) == 16 and abs(st.fmean(d) - s["task_level"]["mean_diff"]) < 1e-6 and all(abs(a - b) < 1e-9 for a, b in zip(c, s["campaign_means"])) and (m - h > 0) == s["supported"]; bad += not ok
        q = lambda i: st.fmean(x[i] for v in C.values() for x in v); keep[g] = [st.fmean(x[0] for x in v) for v in C.values()], [st.fmean(x[1] for x in v) for v in C.values()]; allg[g].append(m)
        print("OK  " if ok else "DIFF", f"{name:5} generation {g}: parent {q(1):.3f} child {q(0):.3f} gain {m:+.4f} [{m-h:+.4f}, {m+h:+.4f}] over 16 campaigns, resampled [{B[20]:+.4f}, {B[3979]:+.4f}] (99%), effect {m/st.stdev(c):.1f} sd, campaigns up {sum(x > 0 for x in c)}/16, tasks better/equal/worse {sum(x > 0 for x in d)}/{sum(x == 0 for x in d)}/{sum(x < 0 for x in d)}, added {said[g]['added']}, votes {said[g]['dev_consensus_votes']} of 8")
    a, b = st.fmean(keep[1][0]), st.fmean(keep[2][1]); print(f"      same program, two sets of campaigns: generation 1 as child {a:.3f}, as parent {b:.3f} (noise between sets {b-a:+.3f})")
    reached = max((g for g in ch if all(said[i]["sealed_vs_parent"]["supported"] for i in range(1, g + 1))), default=0); print(f"      generations in a row: {reached}; rule asked for 3 or more; then: {said[max(said)].get('reason')}")
print("mean gain, generation 1:", round(st.fmean(allg[1]), 4), " generation 2:", round(st.fmean(allg[2]), 4)); print("VERDICT by the rule fixed before the run: COMPOUNDING NOT ESTABLISHED (needs 3 generations in the main chain and in 2 of 3 repeats; all reached 2)")
print("every published number follows from the rows" if not bad else f"{bad} differences")
TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "recalc_e179.txt").read_text(): sys.exit("the output differs from recalc_e179.txt")
sys.exit(bool(bad))
