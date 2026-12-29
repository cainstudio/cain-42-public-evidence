"""Directive 106, row W27: seven MADE-UP advisers of hidden quality answer the same questions. Nobody here is a person,
no language model is called. Many worlds are worked through at once (first axis = world)."""
import sys, time, numpy as np
J, D, C = 7, 4, 5            # advisers, subjects, answers 0..3 and 4 = "cannot be answered"
PRICE, ASK, WRONG = .02, .03, -.5
GENES = ("forget", "prior", "stop", "copy", "temper")
def geo(x, a, b): return a * (b / a) ** x

def worlds(seed, n, q, fam=0):
    """All randomness of a world is drawn here, so every method meets the same questions and the same answers."""
    r = np.random.default_rng([seed, fam]); w = {}
    comp = r.uniform(.25, .6, (n, J, D)); best = r.integers(0, J, (n, D))
    for d in range(D): comp[np.arange(n), best[:, d], d] = r.uniform(.8, .95, n)          # one real expert for each subject
    lead = r.integers(0, J, n); cop = np.full((n, J), -1)                                  # followers repeat a leader: false agreement
    for k in range(1, 3 if fam == 0 else 4): cop[np.arange(n), (lead + k) % J] = lead
    comp2 = comp.copy(); a = r.integers(0, J, n); comp2[np.arange(n), a] = r.uniform(.2, .95, (n, D))     # one adviser changes without notice
    if fam: b = (a + 3) % J; comp2[np.arange(n), b] = r.uniform(.2, .95, (n, D))
    change = r.integers(q // 4, 3 * q // 4, n)
    subj = r.integers(0, D, (n, q)); hint = np.where(r.random((n, q)) < (.75 if fam == 0 else .6), subj, r.integers(0, D, (n, q)))
    truth = np.where(r.random((n, q)) < .15, 4, r.integers(0, 4, (n, q)))
    trap = (truth + r.integers(1, C, (n, q))) % C                                         # a popular wrong answer
    ans = np.empty((n, q, J), int); i = np.arange(n)[:, None]; j = np.arange(q)[None, :]
    late = j >= change[:, None]
    for k in range(J):
        c = np.where(late, comp2[i, k, subj], comp[i, k, subj]); other = (truth + r.integers(1, C, (n, q))) % C
        wrong = np.where(r.random((n, q)) < .4, trap, other); ans[:, :, k] = np.where(r.random((n, q)) < c, truth, wrong)
    own = ans.copy()
    for k in range(J):
        l = cop[:, k][:, None]; ans[:, :, k] = np.where((l >= 0) & (r.random((n, q)) < .85), own[i, j, np.maximum(l, 0)], own[:, :, k])
    said = np.clip(np.where(late[:, :, None], comp2[i, :, subj], comp[i, :, subj]) + r.uniform(-.25, .25, (n, 1, J)) + r.normal(0, .2, (n, q, J)), .05, .99)   # how sure they say they are: everybody with a leaning of his own
    boast = r.integers(0, J, n); said[np.arange(n), :, boast] = .97
    return dict(n=n, q=q, subj=subj, hint=hint, truth=truth, ans=ans, said=said, told=r.random((n, q)) < .5, late=late, rand=r.random((n, q, J)))

# ways of working. Numbers in g are 0..1 and scaled below; switches: subject, choose (pay only for useful advice), copy (discount followers), ask, say (use stated sureness)
BASE = dict(forget=.75, prior=.4, stop=.5, copy=.5, temper=1., few=1., rate=.5, start=.5)
STAGES = {
 "S0 first adviser": dict(kind="one0"),
 "S1 asks back":     dict(kind="route", ask=1),                       # knows the subject, trusts who was right there
 "S2 weighs all":    dict(kind="bayes", ask=1, subject=1),
 "S3 chooses":       dict(kind="bayes", ask=1, subject=1, choose=1),
 "S4 common errors":   dict(kind="bayes", ask=1, subject=1, choose=1, copy=1),
 "majority":         dict(kind="vote"),
 "random adviser":   dict(kind="rand"),
 "best so far":      dict(kind="best"),
 "stated sureness":  dict(kind="said"),
 "textbook":         dict(kind="bayes"),                              # each adviser weighted by his estimated error rate
 "textbook+subject": dict(kind="bayes", subject=1),
 "same adviser x7":  dict(kind="same"),
 "same knowledge":   dict(kind="bayes", ask=1, subject=1, temper=1, few=1),          # strong rival: pays for the subject too, best few advisers, all votes damped alike
 "chooses+damped":   dict(kind="bayes", ask=1, subject=1, choose=1, temper=1),       # strong rival for S4: the same, but blind to who copies whom
 "corrected sureness": dict(kind="bayes", ask=1, subject=1, choose=1, temper=1, cal=1),   # usual: learn how often each level of stated sureness was right
 "learns untold":    dict(kind="bayes", ask=1, subject=1, choose=1, temper=1, soft=1),    # Dawid and Skene, online: agreement stands in for the truth when nobody tells it
 "regression":       dict(kind="log", ask=1),                                             # online logistic regression on the votes, a weight per adviser and subject
 "S5 uses sureness": dict(kind="bayes", ask=1, subject=1, choose=1, copy=1, cal=2),
 "told the quality": dict(kind="bayes", ask=1, subject=1, choose=1, told=1)}

def run(w, m, g=None):
    g = {**BASE, **(g or {})}; n, q = w["n"], w["q"]; I = np.arange(n); kind = m["kind"]; on = lambda k: bool(m.get(k))
    fg = 1 - geo(g["forget"], .2, .0005); prior = geo(g["prior"], .5, 30); stop = geo(g["stop"], .1, 10) * PRICE; disc = g["copy"]
    hit = np.full((n, J, D), .55 * prior); tot = np.full((n, J, D), prior); same = np.full((n, J, J), .5); both = np.full((n, J, J), 2.); B = 6; bh = np.zeros((n, J, B)); bt = np.zeros((n, J, B)); JJ = np.arange(J)[None, :]; II = I[:, None]; W = np.full((n, J, D), 2 * g['start']); W4 = np.zeros(n); rate = geo(g['rate'], .02, 1)
    out = np.zeros((n, q)); used = np.zeros((n, q)); right = np.zeros((n, q), bool); sure = np.zeros((n, q)); quiet = np.zeros((n, q), bool)
    for t in range(q):
        a = w["ans"][:, t]; hint = w["hint"][:, t]; cost = np.zeros(n)
        if on("ask"): subj = np.eye(D)[w["subj"][:, t]]; cost += ASK
        else: subj = np.full((n, D), .08); subj[I, hint] = 1 - .08 * (D - 1)
        acc = hit / tot; pooled = hit.sum(2) / tot.sum(2)
        p = (acc * subj[:, None, :]).sum(2) if (on("subject") or kind in ("route",)) else pooled
        if m.get("cal"):
            bn = np.minimum((w["said"][:, t] * B).astype(int), B - 1); p0 = np.full((n, J), .55) if m["cal"] == 1 else p
            p = (bh[II, JJ, bn] + prior * p0) / (bt[II, JJ, bn] + prior)
        if on("told"): p = np.clip(w["true"][:, t], .05, .98)
        p = np.clip(p, .03, .97); post = np.full((n, C), .2125); post[:, 4] = .15; asked = np.zeros((n, J), bool)
        if kind in ("one0", "rand", "best", "route", "same"):
            k = np.zeros(n, int) if kind == "one0" else (w["rand"][:, t, 0] * J).astype(int) if kind == "rand" else p.argmax(1)
            asked[I, k] = 1; post = np.repeat(((1 - p[I, k]) / (C - 1))[:, None], C, 1); post[I, a[I, k]] = p[I, k]; cost += PRICE * (J if kind == "same" else 1)
        elif kind == "vote":
            post = np.stack([(a == c).sum(1) for c in range(C)], 1) / J; asked[:] = 1; cost += J * PRICE
        elif kind == "log":
            ws = (W * subj[:, None, :]).sum(2); k = np.argsort(-ws, 1)[:, :max(1, round(1 + 6 * g["few"]))]; asked[II, k] = 1; cost += PRICE * k.shape[1]
            z = np.stack([(ws * (asked & (a == c))).sum(1) for c in range(C)], 1); z[:, 4] += W4; post = np.exp(z - z.max(1, keepdims=True)); post /= post.sum(1, keepdims=True)
        elif kind == "said":
            k = w["said"][:, t].argmax(1); asked[:] = 1; s = w["said"][I, t, k]; post = np.repeat(((1 - s) / (C - 1))[:, None], C, 1); post[I, a[I, k]] = s; cost += J * PRICE
        else:
            order = np.argsort(-p, 1); lp = np.log(post); go = np.ones(n, bool); dep = np.clip((same / both - .45) / .55, 0, 1) if on("copy") else None
            for s in range(J):
                k = order[:, s]
                if on("choose"):          # is one more answer worth its price? worth = chance to change the decision x stake, judged by the doubt left
                    pp = np.exp(lp - lp.max(1, keepdims=True)); pp /= pp.sum(1, keepdims=True); top = pp.max(1)
                    pk = p[I, k]; worth = (1 - top) * np.maximum(pk - .2, 0); go &= worth > stop
                    if not go.any(): break
                pk = p[I, k]; ll = np.repeat(np.log((1 - pk) / (C - 1))[:, None], C, 1); ll[I, a[I, k]] = np.log(pk)
                if on("copy") and s:      # an answer from somebody who usually errs together with one already heard counts less
                    d = np.where(asked, dep[I, k], 0).max(1); agree = np.where(asked & (dep[I, k] >= d[:, None] - 1e-9), a == a[I, k][:, None], False).any(1)
                    ll *= np.where(agree, 1 - np.minimum(1, 2 * disc * d), 1)[:, None]
                if on('temper') and s: ll *= g['temper']
                if on('few') and s >= round(1 + 6 * g['few']): break
                lp += ll * go[:, None]; asked[I, k] |= go; cost += PRICE * go
            post = np.exp((lp - lp.max(1, keepdims=True))); post /= post.sum(1, keepdims=True)
        pick = post.argmax(1); pr = post[I, pick]; tr = w["truth"][:, t]; say = pr + (1 - pr) * WRONG > 0     # silence is worth 0
        ok = pick == tr; out[:, t] = np.where(say, np.where(ok, 1, WRONG), 0) - cost; right[:, t] = ok & say; quiet[:, t] = ~say; sure[:, t] = pr; used[:, t] = asked.sum(1)
        T = w["told"][:, t]                                                                  # only now and only sometimes the truth
        good = (a == tr[:, None]).astype(float); f = np.where((asked & T[:, None])[:, :, None], subj[:, None, :], 0)
        if on("soft"): u = ~T & (asked.sum(1) > 1); good = np.where(T[:, None], good, post[II, a]); f = np.where((asked & (T | u)[:, None])[:, :, None], subj[:, None, :], 0)
        if kind == "log":
            e = (a == tr[:, None]) - post[II, a]; W += rate * np.where((asked & T[:, None])[:, :, None], e[:, :, None] * subj[:, None, :], 0); W4 += rate * T * ((tr == 4) - post[:, 4])
        if m.get("cal"): h = asked & T[:, None]; bt[II, JJ, bn] = bt[II, JJ, bn] * np.where(h, fg, 1) + h; bh[II, JJ, bn] = bh[II, JJ, bn] * np.where(h, fg, 1) + h * good
        keep = 1 - (1 - fg) * f; base = np.array(.55 * prior)
        hit = base + (hit - base) * keep + f * good[:, :, None]; tot = prior + (tot - prior) * keep + f
        bad = a != tr[:, None]; bw = asked[:, :, None] & asked[:, None, :] & bad[:, :, None] & bad[:, None, :] & T[:, None, None]
        same += bw & (a[:, :, None] == a[:, None, :]); both += bw
    return dict(score=out, right=right, quiet=quiet, sure=sure, used=used)

def add_truth(w, seed, fam):   # for the yardstick only: measured share of right answers per adviser and subject, before and after the change
    n, q = w["n"], w["q"]; ok = w["ans"] == w["truth"][:, :, None]; tr = np.empty((n, q, J))
    for l in (0, 1):
        for d in range(D):
            s = (w["late"] == l) & (w["subj"] == d); c = (np.where(s[:, :, None], ok, 0).sum(1) + 1) / (s.sum(1) + 2)[:, None]
            tr = np.where(s[:, :, None], c[:, None, :], tr)
    w["true"] = tr; return w

TUNED = {"same knowledge": ("forget", "prior", "temper", "few"), "chooses+damped": ("forget", "prior", "stop", "temper"), "S4 common errors": ("forget", "prior", "stop", "copy"), "S5 uses sureness": ("forget", "prior", "stop", "copy"),
         "corrected sureness": ("forget", "prior", "stop", "temper"), "learns untold": ("forget", "prior", "stop", "temper"), "regression": ("rate", "start", "few"),
         "S3 chooses": ("forget", "prior", "stop"), "S1 asks back": ("forget", "prior"), "S2 weighs all": ("forget", "prior"), "best so far": ("forget", "prior"), "textbook+subject": ("forget", "prior")}

def tune(name, seed, tries, n=60, q=200):
    """Random settings, then the best quarter again on new worlds, twice. The same number of runs for every method; the hand settings take part."""
    r = np.random.default_rng([seed, 77]); keys = TUNED[name]; pool = [{}] + [dict(zip(keys, r.random(len(keys)))) for _ in range(tries - 1)]; tot = np.zeros(tries); done = 0
    for rnd in range(3):
        w = worlds(seed * 100 + rnd, n * (1 + 2 * rnd), q); s = np.array([run(w, STAGES[name], g)["score"].mean() for g in pool]); w0 = n * (1 + 2 * rnd)
        tot = (tot * done + s * w0) / (done + w0); done += w0; k = np.argsort(-tot)[:max(1, len(pool) // 4)] if rnd < 2 else [int(tot.argmax())]; pool = [pool[i] for i in k]; tot = tot[k]
    return pool[0]

if __name__ == "__main__":
    import json
    if sys.argv[1] == "tune":
        name = sys.argv[2]; g = tune(name, int(sys.argv[3]), int(sys.argv[4])); print(json.dumps({name: {k: round(float(v), 4) for k, v in g.items()}})); sys.exit()
    seed, n, q = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); T = json.load(open("tuned.json")) if len(sys.argv) > 4 else {}
    rows = open(sys.argv[4], "w") if len(sys.argv) > 4 else None
    for fam in (0, 1):
        w = add_truth(worlds(seed, n, q, fam), seed, fam); print("family", fam); L = [(k, m, None) for k, m in STAGES.items()] + [(k + " tuned", STAGES[k], g) for k, g in T.items()]
        for name, m, g in L:
            t0 = time.process_time(); r = run(w, m, g); cpu = time.process_time() - t0; s = r["score"].mean(1); said = ~r["quiet"]
            if rows:
                for i in range(n): rows.write(f"{fam}|{name}|{i}|{s[i]:.6f}|{r['right'][i].mean():.4f}|{(said & ~r['right'])[i].mean():.4f}|{r['quiet'][i].mean():.4f}|{r['used'][i].mean():.3f}|{r['sure'][i].mean():.4f}\n")
            print(f"{name:24} score {s.mean():+.4f} +- {s.std()/n**.5:.4f} right {r['right'].mean():.3f} wrong {(said&~r['right']).mean():.3f} silent {r['quiet'].mean():.3f} advice {r['used'].mean():.2f} too sure {(r['sure'][said].mean()-r['right'][said].mean()):+.3f} cpu {cpu:.1f}")
