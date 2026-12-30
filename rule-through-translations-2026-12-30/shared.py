"""What if a wrong habit is SHARED? Every party (sender, final reader, helpers) has the habit with chance p, independently. The final reader then acts on what it understands. shared.py MESSAGES SEED"""
import sys, random
from chain import *
def one(r, habit, p):
    H = HABIT[habit]; own = lambda bad, m: H(m) if bad else m; a = make(r); S, Z, X, Y = (r.random() < p for _ in range(4))      # sender, final reader, second reader, helper who reads back
    # the sender holds meaning a and writes a form; with the habit it writes the words that ITS reading turns into a
    words = own(S, a); got = own(Z, words); wrong = not same(a, got); fp = fingerprint(a)                                           # sender's fingerprint is of what the sender means
    second = own(X, words); E = examples(a, 6, r); judged = any(true(got["rule"], v) != t for v, t in E)
    return wrong, {"fingerprint of what the sender means": fingerprint(got) != fp, "sent once more, read by another": not same(got, second), "written text read back by a helper": not same(a, own(Y, words)), "fingerprint of the written text by strict grammar": fingerprint(got) != fingerprint(words), "6 worked examples": judged}
if __name__ == "__main__":
    n, seed = int(sys.argv[1]), sys.argv[2]
    for p in (.1, .3, .5, .9):
        W = 0; miss = {}; fa = {}; agree = 0; N = 0
        for h in HABIT:
            for i in range(n):
                w, al = one(random.Random(f"{seed}/{h}/{p}/{i}"), h, p); N += 1; W += w
                for k, v in al.items(): miss[k] = miss.get(k, 0) + (w and not v); fa[k] = fa.get(k, 0) + (v and not w)
        print(f"habit in {p*100:.0f}% of the parties: receiver understands something else in {100*W/N:.0f}%. Of these unnoticed / false alarms among the rest: " + "; ".join(f"{k} {100*miss[k]/max(W,1):.0f}% / {100*fa[k]/max(N-W,1):.0f}%" for k in miss))
