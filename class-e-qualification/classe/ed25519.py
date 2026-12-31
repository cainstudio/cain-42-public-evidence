"""Ed25519 (RFC 8032) in plain Python, so that signatures can be checked offline without any package.
Verification handles public data only. sign() is for test fixtures: it is not constant-time, never use it with a real key."""
import hashlib
P = 2 ** 255 - 19; L = 2 ** 252 + 27742317777372353535851937790883648493
D = -121665 * pow(121666, P - 2, P) % P; I = pow(2, (P - 1) // 4, P)
def _x(y, sign):
    if y >= P: return None
    x2 = (y * y - 1) * pow(D * y * y + 1, P - 2, P) % P
    x = pow(x2, (P + 3) // 8, P)
    if (x * x - x2) % P: x = x * I % P
    if (x * x - x2) % P or (x == 0 and sign): return None
    return P - x if x & 1 != sign else x
def _add(p, q):
    a = (p[1] - p[0]) * (q[1] - q[0]) % P; b = (p[1] + p[0]) * (q[1] + q[0]) % P; c = 2 * p[3] * q[3] * D % P; d = 2 * p[2] * q[2] % P
    e, f, g, h = b - a, d - c, d + c, b + a
    return e * f % P, g * h % P, f * g % P, e * h % P
def _mul(s, p):
    q = (0, 1, 1, 0)
    while s:
        if s & 1: q = _add(q, p)
        p = _add(p, p); s >>= 1
    return q
_By = 4 * pow(5, P - 2, P) % P; _Bx = _x(_By, 0); B = (_Bx, _By, 1, _Bx * _By % P)
def _enc(p):
    z = pow(p[2], P - 2, P); x, y = p[0] * z % P, p[1] * z % P
    return (y | (x & 1) << 255).to_bytes(32, "little")
def _dec(b):
    y = int.from_bytes(b, "little"); s = y >> 255; y &= (1 << 255) - 1; x = _x(y, s)
    return None if x is None else (x, y, 1, x * y % P)
def _h(*b): return int.from_bytes(hashlib.sha512(b"".join(b)).digest(), "little")
def verify(pub, msg, sig):
    if len(pub) != 32 or len(sig) != 64: return False
    A, R, s = _dec(pub), _dec(sig[:32]), int.from_bytes(sig[32:], "little")
    if A is None or R is None or s >= L: return False
    if _enc(_mul(8, A)) == _enc((0, 1, 1, 0)): return False        # small-order key: would accept signatures for anything
    return _enc(_mul(s, B)) == _enc(_add(R, _mul(_h(sig[:32], pub, msg) % L, A)))
def _secret(seed):
    h = hashlib.sha512(seed).digest(); a = int.from_bytes(h[:32], "little"); return a & ((1 << 254) - 8) | 1 << 254, h[32:]
def public(seed): return _enc(_mul(_secret(seed)[0], B))
def sign(seed, msg):
    a, pre = _secret(seed); A = _enc(_mul(a, B)); r = _h(pre, msg) % L; R = _enc(_mul(r, B))
    return R + ((r + _h(R, A, msg) * a) % L).to_bytes(32, "little")
