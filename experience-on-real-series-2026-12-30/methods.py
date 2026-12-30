"""Usual forecasting methods, numpy only. Each gets the past y, the season m and the horizon h, never anything later."""
import numpy as np
def seasonal(y, m):
    """factors or offsets of the season, if the series shows one (test on the correlation at lag m, as in the M4 competition)"""
    n = len(y); none = (np.zeros(m), False)
    if n < 2 * m + 1 or np.ptp(y) == 0: return none
    d = y - y.mean(); r = np.array([(d[k:] * d[:-k]).sum() for k in range(1, m+1)]) / (d @ d)
    if abs(r[-1]) < 1.645 * np.sqrt((1 + 2 * (r[:-1]**2).sum()) / n): return none
    k = np.ones(m + 1 - m % 2); 
    if m % 2 == 0: k[0] = k[-1] = .5
    c = np.convolve(y, k / m, "valid"); o = (n - len(c)) // 2; mid = y[o:o+len(c)]; mul = (y > 0).all() and (c > 0).all(); q = mid / c if mul else mid - c; pos = (np.arange(len(c)) + o) % m
    f = np.array([np.median(q[pos == i]) if (pos == i).any() else (1. if mul else 0.) for i in range(m)]); return (f / f.mean() if mul else f - f.mean()), mul
A, B, F = [g.ravel() for g in np.meshgrid([.02, .05, .1, .2, .35, .5, .7, .9, .99], [0, .03, .1, .25, .5], [.8, .9, .97, 1.], indexing="ij")]
def smooth(y, h, a, b, f, trend=True):
    """exponential smoothing for all settings at once; the setting with the least one-step error is used"""
    l = np.full(len(a), y[0]); s = np.full(len(a), (y[min(len(y)-1, 4)] - y[0]) / min(len(y)-1, 4) if trend else 0.); e = np.zeros(len(a))
    for t in range(1, len(y)):
        p = l + f * s; d = y[t] - p; e += d * d * (t > 3); l = p + a * d; s = f * s + a * b * d
    i = int(e.argmin()); return l[i] + s[i] * np.cumsum(f[i] ** np.arange(1, h+1)), a[i], l[i]
SA = np.linspace(.02, .99, 30)
def basic(y, m, h):
    n = len(y); s, mul = seasonal(y, m); past, fut = s[np.arange(n) % m], s[np.arange(n, n+h) % m]; z = y / past if mul else y - past; back = (lambda x: x * fut) if mul else (lambda x: x + fut)
    ses, a, _ = smooth(z, h, SA, SA * 0, SA * 0 + 1, False); hd, _, _ = smooth(z, h, A, B, F); t = np.arange(n); slope = ((t - t.mean()) @ (z - z.mean())) / ((t - t.mean()) @ (t - t.mean()))
    return {"last value": np.full(h, y[-1]), "last season": y[n-m:][np.arange(h) % m] if n >= m else np.full(h, y[-1]), "last value + season": back(np.full(h, z[-1])), "smoothing": back(ses), "smoothing + trend": back(hd), "Theta": back(ses + slope / 2 * (np.arange(h) + (1 - (1-a)**n) / a))}
def rows(y, L, m, use):
    W = np.lib.stride_tricks.sliding_window_view(y, L + 1)[-use:]; return W[:, :-1], W[:, -1]
def pooled(P, m, h, L, use=60, ridge=1.):
    """one linear regression on the last L values, learned from the past of ALL series of a set, used step by step"""
    X, Y = [], []
    for y in P:
        a, b = rows(y, L, m, use); c = a.mean(1, keepdims=True); d = a.std(1, keepdims=True) + 1e-9 + 1e-6 * abs(c); X.append((a - c) / d); Y.append(((b[:, None] - c) / d).ravel())
    X = np.concatenate(X); Y = np.clip(np.concatenate(Y), -8, 8); X = np.c_[X, np.ones(len(X))]; w = np.linalg.solve(X.T @ X + ridge * np.eye(L+1), X.T @ Y); out = []
    for y in P:
        v = y[-L:].copy(); r = []
        for _ in range(h): c, d = v.mean(), v.std() + 1e-9 + 1e-6 * abs(v.mean()); p = float((v - c) / d @ w[:-1] + w[-1]) * d + c; r.append(p); v = np.r_[v[1:], p]
        out.append(np.array(r))
    return out
