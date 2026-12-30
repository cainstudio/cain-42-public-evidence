"""python3 look.py [WORLDS] : see LOOK.md"""
import json, sys, numpy as np, advisers as A
n = int(sys.argv[1]); T = json.load(open("tuned.json")); Q = 200; W = [("the proven expert", "S1 asks back"), ("best few", "same knowledge"), ("best usual method", "chooses+damped"), ("common errors", "S4 common errors")]
def ci(d): d = d[~np.isnan(d)]; h = 2.58 * d.std(ddof=1) / len(d) ** .5; return f"{100*d.mean():+.1f} ({100*(d.mean()-h):+.1f} to {100*(d.mean()+h):+.1f}), {len(d)} worlds"
def share(x, m): k = m.sum(1); return np.where(k > 0, (x & m).sum(1) / np.maximum(k, 1), np.nan)
for fam, name in ((0, "KNOWN KIND"), (1, "OTHER KIND")):
    w = A.worlds(143143143, n, Q, fam); a, tr = w["ans"], w["truth"]; cnt = np.stack([(a == c).sum(2) for c in range(5)], 2); top = cnt.max(2); lead = cnt.argmax(2); maj = top >= 4; ok = lead == tr; some = (a == tr[:, :, None]).any(2)
    print(f"\n{name}: majority in {100*maj.mean():.1f}% of questions, false in {100*(maj&~ok).sum()/maj.sum():.1f}% of those; a right minority in {100*(maj&~ok&some).sum()/(maj&~ok).sum():.1f}% of the false ones")
    for k in range(4, 8): s = top == k; print(f"  {k} of 7 agree: {s.sum():6} questions, wrong {100*(s&~ok).sum()/max(s.sum(),1):5.1f}%")
    late = np.zeros((n, Q), bool); late[:, 50:] = 1; bad = maj & ~ok & some & late; good = maj & ok & late; R = {}
    for nm, key in W:
        r = A.run(w, A.STAGES[key], T[key]); R[nm] = r; wr = ~r["quiet"] & ~r["right"]
        print(f"  {nm:18} false majority, right minority: right {100*np.nanmean(share(r['right'],bad)):.1f}% wrong {100*np.nanmean(share(wr,bad)):.1f}% silent {100*np.nanmean(share(r['quiet'],bad)):.1f}% | majority right: not right {100*np.nanmean(share(~r['right'],good)):.1f}% | asked {r['used'].mean():.2f} | points {r['score'].mean():+.3f}")
    r = A.run(w, A.STAGES["majority"], None); print(f"  {'plain vote':18} false majority: right {100*np.nanmean(share(r['right'],bad)):.1f}% wrong {100*np.nanmean(share(~r['quiet']&~r['right'],bad)):.1f}% | majority right: not right {100*np.nanmean(share(~r['right'],good)):.1f}% | points {r['score'].mean():+.3f}")
    x, y = R["common errors"], R["best usual method"]
    print("  MAIN common errors minus best usual method, false majority, right:", ci(share(x["right"], bad) - share(y["right"], bad)))
    print("  MAIN the same, majority right, not right (minus is better):      ", ci(share(~x["right"], good) - share(~y["right"], good)))
