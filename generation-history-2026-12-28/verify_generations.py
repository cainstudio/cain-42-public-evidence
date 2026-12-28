#!/usr/bin/env python3
"""Check the generation history and count it again. Python 3.8+ only, no network, no CAIN-42 code. A few seconds.

    python3 -I verify_generations.py                 check, count, measure
    python3 -I verify_generations.py --write         write results/summary.json as well

It checks: every file against SHA256SUMS; every generation once, none missing inside a lineage, each linked to the record before it; the two
signed grants (Ed25519) and their ledgers, link by link; every generation of stage12 and stage13 against its ledger entry; the compute budget;
that a champion changes only by an adoption; and the outcome of every generation, from the held-out scores.
It cannot check: that a record's fingerprint belongs to its content (the records hold the invented programs and are not published), that the
engine really produced the scores, or a ledger rewritten as a whole: only the grant is
signed, the entries are chained to it. The key was on the machine that ran the campaign.
"""
import csv, hashlib, json, random, sys
from collections import Counter, defaultdict
from pathlib import Path

canon = lambda o: json.dumps(o, sort_keys=True, separators=(",", ":")).encode(); sha = lambda b: hashlib.sha256(b).hexdigest()
START = {"p11_greedy": "p11_bc314d238684", "p11_ucb1": "p11_cbe55ccde2e5"}   # the two fixed start programs
SIGNED = ("stage12", "stage13")
UNKEPT = {"stage12": ("phase_a|LEGACY|", 96)}                               # in the ledger, but the records of this old control were not kept
ARMS = {"stage11": 5, "stage12": 11, "stage13": 7, "stage14": 3}
SHAPE = {("stage11", "single"): (8, 8), ("stage12", "phase_a"): (12, 8), ("stage12", "phase_b"): (12, 6), ("stage13", "phase_a"): (32, 8), ("stage13", "phase_b"): (32, 8), ("stage14", "phase_b"): (32, 8)}

# --- Ed25519 (RFC 8032), checking only
p = 2**255 - 19; q = 2**252 + 27742317777372353535851937790883648493; d = -121665 * pow(121666, p - 2, p) % p; I = pow(2, (p - 1) // 4, p)
def add(P, Q):
    a = (P[1] - P[0]) * (Q[1] - Q[0]) % p; b = (P[1] + P[0]) * (Q[1] + Q[0]) % p; c = 2 * P[3] * Q[3] * d % p; e = 2 * P[2] * Q[2] % p
    return ((b - a) * (e - c) % p, (e + c) * (b + a) % p, (e - c) * (e + c) % p, (b - a) * (b + a) % p)
def mul(s, P):
    Q = (0, 1, 1, 0)
    while s:
        if s & 1: Q = add(Q, P)
        P = add(P, P); s >>= 1
    return Q
def point(b):
    y = int.from_bytes(b, "little"); sign = y >> 255; y &= (1 << 255) - 1
    if y >= p: return None
    x2 = (y * y - 1) * pow(d * y * y + 1, p - 2, p) % p; x = pow(x2, (p + 3) // 8, p)
    if (x * x - x2) % p: x = x * I % p
    if (x * x - x2) % p or (x == 0 and sign): return None
    if x & 1 != sign: x = p - x
    return (x, y, 1, x * y % p)
BASE = point((4 * pow(5, p - 2, p) % p).to_bytes(32, "little"))
def signed(key, message, sig):
    if len(key) != 32 or len(sig) != 64: return False
    A, R = point(key), point(sig[:32]); s = int.from_bytes(sig[32:], "little")
    if not A or not R or s >= q: return False
    k = int.from_bytes(hashlib.sha512(sig[:32] + key + message).digest(), "little") % q; L, M = mul(s, BASE), add(R, mul(k, A))
    return (L[0] * M[2] - M[0] * L[2]) % p == 0 and (L[1] * M[2] - M[1] * L[2]) % p == 0


def files(root, bad):
    listed = {}
    try:
        for line in (root / "SHA256SUMS").read_text().splitlines(): h, n = line.split("  ", 1); listed[n] = h
    except (OSError, ValueError): bad.append("SHA256SUMS missing or damaged"); return
    for n, h in listed.items():
        if not (root / n).is_file(): bad.append(f"listed file missing: {n}")
        elif sha((root / n).read_bytes()) != h: bad.append(f"file changed: {n}")
    for f in root.rglob("*"):
        n = f.relative_to(root).as_posix()
        if f.is_file() and "__pycache__" not in n and n != "SHA256SUMS" and n not in listed: bad.append(f"file not listed: {n}")


def table(path): return list(csv.DictReader(path.open(newline="")))


def ledger(root, name, bad):
    grant = json.loads((root / f"data/{name}_grant.json").read_text()); key = bytes.fromhex((root / f"data/{name}_public_key.hex").read_text().strip())
    if not signed(key, canon({k: v for k, v in grant.items() if k != "signature"}), bytes.fromhex(grant["signature"])): bad.append(f"{name}: signature of the grant is not valid")
    prev = "LEDGER_GENESIS:" + sha(canon(grant)); seen, runs, closed, last = {}, 0, False, 0
    for i, line in enumerate((root / f"data/{name}_ledger.jsonl").read_text().splitlines()):
        r = json.loads(line)
        if r["seq"] != i or r["prev_hash"] != prev or sha(canon({k: v for k, v in r.items() if k != "hash"})) != r["hash"]: bad.append(f"{name}: ledger broken at entry {i}"); break
        if closed: bad.append(f"{name}: entry after the end")
        if r["ts"] < last: bad.append(f"{name}: time runs backwards at entry {i}")
        prev, last = r["hash"], r["ts"]
        if r["event"] == "COMMIT_GEN":
            s = r["detail"]["slot"]
            if s in seen: bad.append(f"{name}: generation committed twice: {s}")
            if r["detail"]["checkpoint_hash"] in seen.values(): bad.append(f"{name}: record used twice in the ledger: {s}")
            seen[s] = r["detail"]["checkpoint_hash"]; runs += r["detail"]["oracle_runs"]
        if r["event"] == "RUN_CLOSED":
            closed = True
            if (r["detail"]["total_generations"], r["detail"]["total_oracle_runs"]) != (len(seen), runs): bad.append(f"{name}: totals at the end differ")
    if not closed: bad.append(f"{name}: ledger ends without its closing entry")
    if len(seen) > grant["max_generations"] or runs > grant["max_oracle_runs"]: bad.append(f"{name}: more work than granted")
    return seen


def mean_ci(x, seed=72, n=10000):
    g = random.Random(seed); m = sorted(sum(g.choices(x, k=len(x))) / len(x) for _ in range(n)); return [round(sum(x) / len(x), 4), round(m[n // 40], 4), round(m[n - n // 40 - 1], 4)]
def rate_ci(x, seed, n=10000):
    f = lambda y: sum(a for a, _ in y) / max(1, sum(b for _, b in y)); g = random.Random(seed); m = sorted(f(g.choices(x, k=len(x))) for _ in range(n)); return [round(f(x), 4), round(m[n // 40], 4), round(m[n - n // 40 - 1], 4)]


def check(root, measure=True):
    """Damaged content is a finding, not a crash."""
    try: return examine(root, measure)
    except (OSError, ValueError, KeyError, TypeError, IndexError, ZeroDivisionError) as e:
        bad = []; files(root, bad); return {"problems": bad + [f"a file cannot be read as expected: {type(e).__name__}: {str(e)[:100]}"]}


def examine(root, measure):
    bad = []; files(root, bad); rows = table(root / "data/generations.csv"); scores = {(r["campaign"], r["program"]): r for r in table(root / "data/held_out_scores.csv")}
    lines = defaultdict(list); names = set()
    for r in rows:
        n = (r["campaign"], r["phase"], r["arm"], int(r["lineage"]), int(r["generation"]))
        if n in names: bad.append(f"generation listed twice: {n}")
        names.add(n); lines[n[:4]].append(r)
    shape = defaultdict(set)
    for (c, ph, arm, rep), v in lines.items():
        shape[(c, ph, arm)].add(rep); v.sort(key=lambda r: int(r["generation"]))
        if [int(r["generation"]) for r in v] != list(range(SHAPE.get((c, ph), (0, 0))[1])): bad.append(f"generations missing: {c} {ph} {arm} {rep}")
        for a, b in zip(v, v[1:]):
            if b["previous_sha256"] != a["record_sha256"]: bad.append(f"link broken: {c} {ph} {arm} {rep} generation {b['generation']}")
        if not v[0]["previous_sha256"].startswith("GENESIS:"): bad.append(f"no beginning: {c} {ph} {arm} {rep}")
    for (c, ph, arm), reps in shape.items():
        if reps != set(range(SHAPE.get((c, ph), (0, 0))[0])): bad.append(f"lineages missing: {c} {ph} {arm}")
    if Counter(c for c, _, _ in shape) != Counter(ARMS): bad.append("an arm is missing or added")
    owner = {}
    for r in rows:                                                           # the same record in two places counts once; allowed only for the repeats in stage14
        if r["record_sha256"] in owner and r["campaign"] != "stage14": bad.append(f"one record used for two generations: {r['record_sha256'][:12]}")
        owner.setdefault(r["record_sha256"], r)
    for c in SIGNED:
        book = ledger(root, c, bad); mine = {f"{r['phase']}|{r['arm']}|rep{r['lineage']}|G{r['generation']}": r["record_sha256"] for r in rows if r["campaign"] == c}
        for s, h in mine.items():
            if book.get(s) != h: bad.append(f"{c}: not in the ledger, or with another record: {s}")
        rest = [s for s in book if s not in mine]; name, number = UNKEPT.get(c, ("-", 0))
        if len(rest) != number or not all(s.startswith(name) for s in rest): bad.append(f"{c}: {len(rest)} ledger entries without a record")
    def score(r):
        t = scores.get((r["campaign"], r["champion"])); a, b = ("T_transfer", "T_transfer_b36") if r["phase"] == "phase_b" else ("T_orig", "T_budget"); return (float(t[a]) + float(t[b])) / 2 if t else None
    outcome, L = Counter(), {}
    for k, v in lines.items():
        c, ph, arm, rep = k; prev = START["p11_ucb1" if ph == "phase_b" and rep % 2 else "p11_greedy"]; before = score({**v[0], "champion": prev}); first = before; steps = []
        for r in v:
            if r["champion"] != prev and r["adopted"] != "yes": bad.append(f"champion changed without an adoption: {k} generation {r['generation']}")
            now = score(r); prev = r["champion"]
            if c == "stage14": r["outcome"] = "adopted, no held-out score" if r["adopted"] == "yes" else "not adopted"
            elif now is None or before is None: bad.append(f"no held-out score: {k} generation {r['generation']}"); r["outcome"] = "unknown"
            else:
                r["outcome"] = "not adopted" if r["adopted"] != "yes" else "adopted, not better" if now <= before else "improved again" if any(steps) else "improved"; steps.append(now - before if r["outcome"].startswith("improved") else 0); before = now
            outcome[(c, r["role"], r["outcome"])] += 1
        if c != "stage14": L[k] = (first, before, steps)
    main = table(root / "data/main_line.csv")
    for i, r in enumerate(main):
        if int(r["generation"]) != i or (i and (int(r["parent"]) != i - 1 or r["parent_program"] != main[i - 1]["program"])): bad.append(f"main line broken at generation {i}")
        if i and (r["program"] != r["parent_program"]) != (r["program_changed"] == "yes"): bad.append(f"main line: change not stated at generation {i}")
        if i and r["test_set"] == main[i - 1]["test_set"] and r["parent_score_same_tests"] != main[i - 1]["score"]: bad.append(f"main line: parent's score differs at generation {i}")
    if len(main) != 16: bad.append("main line: 16 generations expected")
    rep = table(root / "data/repeats.csv"); again = {r["record_sha256"] for r in rep if r["same_record"] == "yes" and r["record_sha256"] in owner and owner[r["record_sha256"]]["campaign"] == r["campaign"]}
    if len(again) != len(rep): bad.append("a repeated generation gave another record")
    again |= {r["record_sha256"] for r in rows if r["campaign"] == "stage14" and owner[r["record_sha256"]]["campaign"] == "stage13"}
    tot = lambda *o: sum(n for (c, _, x), n in outcome.items() if x in o); full = lambda *o: sum(n for (c, role, x), n in outcome.items() if x in o and role == "system")
    unkept = sum(n for _, n in UNKEPT.values()); up = [i for i, r in enumerate(main) if i and float(r["score"]) > float(r["parent_score_same_tests"])]; down = [i for i, r in enumerate(main) if i and float(r["score"]) < float(r["parent_score_same_tests"])]
    out = {"problems": bad, "count": {"rows_in_the_table": len(rows), "different_generations": len(owner) + len(main) + unkept, "of_these_linked_by_fingerprint": len(owner), "of_these_main_line": len(main), "of_these_only_in_a_ledger": unkept, "repeats_not_counted": len(rows) - len(owner)},
           "evidence": {"A_linked_signed_ledger_and_held_out_score_clean_code": sum(r["campaign"] == "stage13" for r in rows), "B_one_of_these_is_missing": len(owner) + len(main) - sum(r["campaign"] == "stage13" for r in rows), "G_not_checkable": unkept},
           "outcome": {"scored": sum(len(v[2]) for v in L.values()), "improved_first_time_in_its_lineage": tot("improved"), "improved_again_after_inheriting_an_improvement": tot("improved again"), "adopted_but_not_better_on_held_out_tasks": tot("adopted, not better"), "tried_and_rejected": sum(n for (c, _, x), n in outcome.items() if x == "not adopted" and c != "stage14"), "without_held_out_score_stage14": sum(r["campaign"] == "stage14" and r["record_sha256"] in owner and owner[r["record_sha256"]] is r for r in rows)},
           "outcome_complete_system_only": {"scored": full("improved", "improved again", "adopted, not better", "not adopted"), "improved_first_time": full("improved"), "improved_again": full("improved again"), "not_better": full("adopted, not better")},
           "main_line": {"better_than_parent_on_the_same_tests": up, "worse_than_parent": down}, "lineages": {"scored": len(L), "complete_system": sum(lines[k][0]["role"] == "system" for k in L), "longest_linked_lineage": max(len(v) for v in lines.values()), "longest_main_line": len(main)}, "repeated_with_the_same_record": len(again)}
    if measure and not bad:
        out["does_it_compound"] = {}
        for c in ("stage11", "stage12", "stage13"):
            for who in ("complete system", "all arms"):
                S = [L[k][2] for k in L if k[0] == c and (who == "all arms" or lines[k][0]["role"] == "system")]; f = [next((i for i, x in enumerate(s) if x), None) for s in S]
                pre = [(i is not None, len(s) if i is None else i + 1) for s, i in zip(S, f)]; post = [(sum(map(bool, s[i + 1:])), len(s) - i - 1) if i is not None else (0, 0) for s, i in zip(S, f)]
                out["does_it_compound"][f"{c}, {who}"] = {"lineages": len(S), "chance_of_the_first_improvement_per_generation": rate_ci(pre, 1), "chance_of_another_one_afterwards": rate_ci(post, 2), "size_of_the_first": mean_ci([s[i] for s, i in zip(S, f) if i is not None]), "size_of_later_ones": mean_ci([x for s, i in zip(S, f) if i is not None for x in s[i + 1:] if x])}
        out["complete_system_minus_control_at_equal_compute"] = {}
        for c, ph, a, b in (("stage11", "single", "S11", "RAND"), ("stage12", "phase_a", "S12", "RAND12"), ("stage12", "phase_a", "S12", "S12_FROZEN"), ("stage12", "phase_b", "B_FULL", "B_NONE_FROZEN"), ("stage12", "phase_b", "B_FULL", "B_PLACEBO"), ("stage13", "phase_b", "B13_FULL", "B13_NONE_FROZEN"), ("stage13", "phase_b", "B13_FULL", "B13_NONE_ADAPT"), ("stage13", "phase_b", "B13_FULL", "B13_SCRAMBLED")):
            n = SHAPE[(c, ph)][0]; out["complete_system_minus_control_at_equal_compute"][f"{c}: {a} - {b}"] = {"pairs": n, "final_held_out_score": mean_ci([L[(c, ph, a, i)][1] - L[(c, ph, b, i)][1] for i in range(n)]), "improvements_per_lineage": mean_ci([sum(map(bool, L[(c, ph, a, i)][2])) - sum(map(bool, L[(c, ph, b, i)][2])) for i in range(n)])}
        out["mean_held_out_score_by_generation"] = {}
        for c, ph, a in sorted(shape):
            if c != "stage14": out["mean_held_out_score_by_generation"][f"{c} {ph} {a}"] = [round(sum(L[(c, ph, a, i)][0] for i in shape[(c, ph, a)]) / len(shape[(c, ph, a)]), 4)] + [round(sum(score(lines[(c, ph, a, i)][g]) for i in shape[(c, ph, a)]) / len(shape[(c, ph, a)]), 4) for g in range(SHAPE[(c, ph)][1])]
    return out


if __name__ == "__main__":
    root = Path(__file__).resolve().parent; out = check(root); print(json.dumps(out, indent=1))
    if "--write" in sys.argv[1:]: (root / "results").mkdir(exist_ok=True); (root / "results/summary.json").write_text(json.dumps(out, indent=1) + "\n")
    print("OK" if not out["problems"] else f"FAILED: {len(out['problems'])} problems"); sys.exit(bool(out["problems"]))
