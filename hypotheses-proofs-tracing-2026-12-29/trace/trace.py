"""trace.py pages | plant   (see PLAN.md)"""
import collections, random, re, sys
from decimal import Decimal, ROUND_HALF_UP, ROUND_HALF_EVEN
from pathlib import Path
F = Path(__file__).resolve().parent.parent; NUM = re.compile(r"(?<![\w.,/-])[+-]?\d[\d,]*(?:\.\d+)?(?![\w/]|\.\d)"); SKIP = re.compile(r"https?://\S+|`[^`]*`|\b\d{1,2} (?:to \d+ )?(?:January|December)(?: \d{4})?|\bLean \d\S+|[A-Z][a-z]+ (?:and others )?(?:19|20)\d\d|\((?:[A-Z][^()]*)?(?:19|20)\d\d[^()]*\)")
def numbers(t, page=True):
    out = []
    for m in NUM.finditer(SKIP.sub(lambda m: " " * len(m.group()), t) if page else t):
        s = m.group().lstrip("+-").rstrip(",").replace(",", "")
        if s and (not page or "." in s or int(s) >= 100): out.append((m.start(), s))
    return out
def pages(): return [p for p in sorted(F.glob("*/RESULT.md")) if list(p.parent.glob("*.txt")) and p.parent != F / "trace"]
def evidence(p): return {s for q in p.parent.glob("*.txt") for _, s in numbers(q.read_text(errors="ignore"), False)}
def index(E):
    I = collections.defaultdict(set)
    for s in E:
        d = Decimal(s); n = len(s.split(".")[1]) if "." in s else 0
        for k in range(n + 1): q = Decimal(1).scaleb(-k); I[k] |= {d.quantize(q, ROUND_HALF_UP), d.quantize(q, ROUND_HALF_EVEN)}
        for k in range(n + 1, 5): I[k].add(d)
    return I
def traced(s, I): return Decimal(s) in I[len(s.split(".")[1]) if "." in s else 0]
if __name__ == "__main__":
    P = [(p, p.read_text(), index(evidence(p))) for p in pages()]; ok = []; tot = 0
    for p, t, I in P:
        N = numbers(t); tot += len(N); good = [x for x in N if traced(x[1], I)]; ok += [(p, s, I) for _, s in good]
        if sys.argv[1] == "pages": print(f"{p.parent.name}: {len(N)} numbers, not traced {len(N) - len(good)}"); [print("     ", s, "|", " ".join(t[max(0, a - 50):a + 35].split())) for a, s in N if not traced(s, I)]
    print(f"{len(P)} pages, {tot} numbers, traced {len(ok)} ({100 * len(ok) / tot:.0f}%)")
    if sys.argv[1] == "plant":
        r = random.Random(44); K = collections.defaultdict(lambda: [0, 0])
        for _ in range(2000):
            p, s, I = r.choice(ok); i = r.choice([i for i, c in enumerate(s) if c != "."]); n = s[:i] + r.choice([c for c in "0123456789" if c != s[i]]) + s[i + 1:]; k = f"{len(s.split('.')[1]) if '.' in s else 0} decimals"
            for key in (k, "all"): K[key][0] += 1; K[key][1] += not traced(n, I)
        for k in sorted(K): print(f"planted errors, {k}: {K[k][1]} of {K[k][0]} found ({100 * K[k][1] / K[k][0]:.0f}%)")
