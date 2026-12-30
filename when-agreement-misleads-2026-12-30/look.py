"""Makes the 2,000 worlds again and writes one line per world to worlds.csv. Needs numpy: python3 look.py > look.txt   (see QUESTIONS.md)"""
import sys, json, gzip; from pathlib import Path; HERE = Path(__file__).resolve().parent; P = HERE.parent / "advisers-with-common-errors-2026-12-29"; sys.path.insert(0, str(P)); import numpy as np, advisers as A
T = json.load(open(P / "tuned.json")); WAYS = ("S4 common errors", "same knowledge", "S1 asks back"); SEEDS = (469504658, 264007877); pub = {}
for s in SEEDS:
    for l in gzip.open(P / f"rows-{s}.txt.gz", "rt"): f, n, i, v = l.split("|")[:4]; pub[s, int(f), n, int(i)] = float(v)
def show(x): x = x[~np.isnan(x)]; e = 1.96 * x.std(ddof=1) / len(x) ** .5; return f"{100*x.mean():5.1f}% ({100*(x.mean()-e):.1f} to {100*(x.mean()+e):.1f}), {len(x)} worlds"
def share(hit, cond): c = cond.sum(1); return np.where(c > 0, (hit & cond).sum(1) / np.maximum(c, 1), np.nan)
ROWS = []
for fam in (0, 1):
    Z = {k: [] for k in ("cnt", "alone", "ok", "any", "copied")}; R = {w: [] for w in WAYS}; diff = 0
    for s in SEEDS:
        keep = {}; full = np.full
        def spy(shape, val, *a, **k):          # worlds() makes the table of copiers with np.full((n, 7), -1): keep a hold of it
            z = full(shape, val, *a, **k)
            if shape == (500, 7) and val == -1: keep["cop"] = z
            return z
        np.full = spy; w = A.worlds(s, 500, 200, fam); np.full = full; cop = keep["cop"]; assert ((cop >= 0).sum(1) == 2 + fam).all()
        a, t = w["ans"], w["truth"]; n = np.stack([(a == c).sum(2) for c in range(5)], 2); top = n.argmax(2); m = n.max(2)
        same = a == top[:, :, None]; fam_of = (cop >= 0) | np.array([[k in set(row[row >= 0]) for k in range(7)] for row in cop])
        Z["cnt"].append(m); Z["alone"].append((n == m[:, :, None]).sum(2) == 1); Z["ok"].append(top == t); Z["any"].append((a == t[:, :, None]).any(2)); Z["copied"].append((same & fam_of[:, None, :]).sum(2) >= 2)
        for k in WAYS: r = A.run(w, A.STAGES[k], T[k]); R[k].append(r["right"]); diff = max(diff, max(abs(r["score"][i].mean() - pub[s, fam, k + " tuned", i]) for i in range(500)))
    Z = {k: np.concatenate(v) for k, v in Z.items()}; R = {k: np.concatenate(v) for k, v in R.items()}; al, ok, c = Z["alone"], Z["ok"], Z["cnt"]; every = np.ones_like(ok)
    print(f"\n{'KNOWN' if fam == 0 else 'OTHER'} KIND, {len(ok)} worlds, {ok.size} questions; largest difference to the published scores {diff:.1e}")
    print("1. largest group alone, right how often"); [print(f"   {k} of 7 agree ({100*((c==k)&al).mean():4.1f}% of the questions): {show(share(ok, (c == k) & al))}") for k in range(1, 8) if ((c == k) & al).any()]; print(f"   tie: {100*(~al).mean():.1f}% of the questions")
    print("2. groups of the same size"); [print(f"   {k} agree, {'with' if q else 'without'} copies: {show(share(ok, (c == k) & al & (Z['copied'] == q)))}") for k in (3, 4) for q in (True, False)]
    print(f"3. at least 4 agree and are wrong: {show(share((c >= 4) & al & ~ok, every))} of all questions; of those with at least 4: {show(share(~ok, (c >= 4) & al))}")
    W = al & ~ok; G = al & ok; print(f"4. largest group alone and wrong ({100*W.mean():.1f}% of the questions): somebody else was right in {show(share(Z['any'], W))}"); [print(f"   {k}: right there {show(share(R[k], W))}") for k in WAYS]
    print(f"5. largest group alone and right ({100*G.mean():.1f}% of the questions)"); [print(f"   {k}: not right there {show(share(~R[k], G))}") for k in WAYS]
    C4 = (c == 4) & al; pairs = [(ok, (c == k) & al) for k in range(3, 8)] + [(ok, C4 & (Z["copied"] == q)) for q in (True, False)] + [(W & (c >= 4), every), (Z["any"], W)] + [(R[k], W) for k in WAYS] + [(~R[k], G) for k in WAYS]
    for i in range(len(ok)): ROWS.append([fam, i] + [int(v) for h, m in pairs for v in ((h[i] & m[i]).sum(), m[i].sum())])
names = [f"{k}_agree" for k in range(3, 8)] + ["4_with_copies", "4_without_copies", "at_least_4_wrong", "largest_wrong_somebody_right"] + [f"largest_wrong_{w}_right" for w in ("common_errors", "best_few", "one_expert")] + [f"largest_right_{w}_not" for w in ("common_errors", "best_few", "one_expert")]
(HERE / "worlds.csv").write_text("\n".join([",".join(["kind", "world"] + [f"{n}_{x}" for n in names for x in ("count", "of")])] + [",".join(map(str, r)) for r in ROWS]) + "\n")
