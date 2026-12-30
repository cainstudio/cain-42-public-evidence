"""The second session's attack on the first look: the correlation rival starts from the measured base time, the twin does not.
Anchored twin = measured base time + (twin after change - twin before change). Same data, same fits (same seeds). Exploratory."""
import sys, json, math, numpy as np
sys.dont_write_bytecode = True
import twin as T
out = {}
for f in ('8', '40', '72'):
    for l in open(f'out-{f}.jsonl'):
        r = json.loads(l); out.setdefault(r['id'], {})[r['change']] = r
same_pick = 0; rows = []
for f in ('8', '40', '72'):
    for l in open(f'real-{f}.jsonl'):
        q = json.loads(l); i = q['system']['id']; B = q['runs']['base']; A = np.array(B)[:, 0]; rate = T.N / A[-1]
        d, best = T.fit(B, np.random.default_rng(1160 + i)); pick = min(best); same_pick += abs(pick[4] - out[i]['more']['alarm']) < 1e-9
        g = np.random.default_rng(77000 + i); b_ch = T.tell(d, rate, 'base', *pick[1:4], g)[0]; b_pl = T.tell(d, rate, 'base', 'plain', 0, 1., g)[0]
        for c in ('more', 'fewer', 'double'):
            r = out[i][c]; rows.append(dict(r, a_chosen=r['same'] + r['chosen'] - b_ch, a_plain=r['same'] + r['plain'] - b_pl))
json.dump(rows, open('anchor.json', 'w')); print('same fit as theirs:', same_pick, 'of', len(out))
rng = np.random.default_rng(5)
def per(k, m):
    d = {}; [d.setdefault(r['id'], []).append(abs(r[m] - r['true'])) for r in rows if k in (None, r['kind'])]; return np.array([np.mean(d[i]) for i in sorted(d)])
ci = lambda x: '%+.3f (%+.3f to %+.3f)' % (x.mean(), *np.quantile(rng.choice(x, (4000, len(x))).mean(1), [.025, .975]))
M = ('same', 'formula', 'correlation', 'plain', 'chosen', 'a_plain', 'a_chosen')
for k in (None, 'plain', 'lock', 'slow', 'pause'):
    print(k or 'all', {m: round(float(per(k, m).mean()), 3) for m in M})
    for m in ('chosen', 'correlation', 'same', 'a_plain'): print('   anchored twin minus', m, ci(per(k, 'a_chosen') - per(k, m)))
al = {r['id']: r['alarm'] for r in rows}
rule = np.array([np.mean([abs((r['correlation'] if al[i] > 2 else r['chosen']) - r['true']) for r in rows if r['id'] == i]) for i in sorted(al)])
print('their rule of point 6', round(rule.mean(), 3), '| anchored twin minus that rule', ci(per(None, 'a_chosen') - rule))
for c in ('more', 'fewer', 'double'):
    S = [r for r in rows if r['change'] == c]; print(c, {m: round(float(np.mean([abs(r[m] - r['true']) for r in S])), 3) for m in M}, '| mean signed error chosen %+.2f, correlation %+.2f' % tuple(np.mean([r[m] - r['true'] for r in S]) for m in ('chosen', 'correlation')))
