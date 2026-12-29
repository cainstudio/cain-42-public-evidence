"""C2, the fixed critic of W9.   python3 -I c2.py FOLDER_WITH_PACKAGES > answers.jsonl
Written by session 400659 from PLAN.md (list of kinds), FORMAT.md and the six open trial packages only. Needs only Python. Everything is recalculated from the files."""
import csv, hashlib, json, math, re, sys, time
from pathlib import Path
def tq(level, df):
    """two-sided t quantile, by integrating the density"""
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi); f = lambda x: c * (1 + x * x / df) ** (-(df + 1) / 2)
    def area(x, n=400): h = x / n; return h / 3 * (f(0) + f(x) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n)))
    lo, hi = 0., 100.
    for _ in range(45):
        m = (lo + hi) / 2; lo, hi = (m, hi) if area(m) < level / 2 else (lo, m)
    return lo
mean = lambda v: sum(v) / len(v)
def spread(v, level=.95):
    if len(v) < 2: return (float("nan"),) * 2
    m = mean(v); s = math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1)); h = tq(level, len(v) - 1) * s / math.sqrt(len(v)); return m - h, m + h
near = lambda a, b, e=.00151: abs(a - b) <= e
NUM = r"[+\-\u2212]?\d*\.\d+"
fl = lambda x: float(x.replace("\u2212", "-"))
def lines(p): return p.read_text().splitlines()
def at(L, word): return next((i + 1 for i, l in enumerate(L) if l.lower().startswith(word.lower() + ":")), None)
def body(L, word): n = at(L, word); return L[n - 1].split(":", 1)[1].strip() if n else ""
def table(p): return [dict(r, _line=i + 2) for i, r in enumerate(csv.DictReader(open(p)))]
def runs(T):
    D = {}
    for r in T: D.setdefault(r["run"], []).append(float(r["new"]) - float(r["old"]))
    return D
def judge(d):
    P, R = lines(d / "plan.md"), lines(d / "report.md"); T, C = table(d / "rows.csv"), table(d / "confirm.csv"); G = table(d / "log.csv"); out = []
    def say(rank, kind, file, line, why, sure): out.append((rank, kind, file, line or 1, why, sure))
    rp = lambda w, k: at(R, w) or k
    # --- identity
    for i, l in enumerate(R):
        m = re.search(r"SHA-256 of (\S+?),.*?:\s*([0-9a-f]{8,64})", l)
        if m and (d / m[1]).exists() and not hashlib.sha256((d / m[1]).read_bytes()).hexdigest().startswith(m[2]): say(1, "wrong identity", "report.md", i + 1, f"the hash of {m[1]} does not fit the file", .97)
    last = G[-1]; V = re.compile(r"v\d+-[0-9a-f]+"); prog = V.findall(body(R, "Program"))
    if prog and prog[0] != last["version"]: say(2, "wrong identity", "report.md", at(R, "Program"), "the program is not the last version of the log", .95)
    if len(prog) > 1:
        true = next((g["parent"] for g in G if g["version"] == prog[0]), last["parent"])
        if prog[1] != true: say(2, "wrong identity", "report.md", at(R, "Program"), "the parent is another one in the log", .95)
    for a, b in zip(G, G[1:]):
        if b["parent"] != a["version"]: say(6, "wrong identity", "log.csv", b["_line"], "the parent is not the version before", .7)
    # --- exam: one version, the last, once
    ex = [g for g in G if g["exam_difference"].strip() not in ("-", "")]; et = body(R, "Exam"); ev = V.findall(et)
    if len(ex) > 1: say(3, "selection", "report.md", rp("Exam", 7), f"the log has {len(ex)} exams, the plan allows one", .95)
    elif not ex or ex[0] is not last: say(4, "selection", "report.md", rp("Exam", 7), "not the last version was examined", .85)
    if ev and last["version"] not in ev: say(4, "wrong identity" if len(ex) == 1 else "selection", "report.md", rp("Exam", 7), "the exam names another version than the last one", .85)
    m = re.search(r"after (\d+) earlier", et)
    if m and int(m[1]) != len(G) - 1: say(5, "selection", "report.md", at(R, "Exam"), "the number of earlier versions differs from the log", .85)
    if re.search(r"best of|the best|several|(two|three|four|five|\d+) (exams|times|tries|versions were examined)", et): say(5, "selection", "report.md", at(R, "Exam"), "more than one try in the exam", .8)
    # --- learning tasks
    ln = at(P, "Learning tasks"); learn = set(re.findall(r"T\d+", body(P, "Learning tasks")))
    for X, n in ((T, "exam"), (C, "confirmation")):
        both = sorted(learn & {r["task"] for r in X})
        if both: say(3 if n == "exam" else 4, "exam used for learning", "plan.md", ln, f"{both[0]} is also an {n} task", .95)
    # --- same data twice
    cl = rp("Confirmation", 8); vals = lambda X: {(r["old"], r["new"]) for r in X}
    same_t = {r["task"] for r in T} & {r["task"] for r in C}; same_v = vals(T) & vals(C); same_r = {r["run"] for r in T} & {r["run"] for r in C}
    if len(same_v) >= 2: say(2, "counted twice", "report.md", cl, f"{len(same_v)} rows of the confirmation are rows of the exam", .95)
    elif same_t or same_r: say(4, "counted twice", "report.md", cl, "the confirmation uses a run or a task of the exam", .8)
    for X, n, w in ((T, "rows.csv", "Rows"), (C, "confirm.csv", "Confirmation")):
        k = [(r["run"], r["task"]) for r in X]; v = [(r["old"], r["new"]) for r in X]
        if len(set(k)) < len(k): say(3, "counted twice", "report.md", rp(w, 6), f"a run and task appear twice in {n}", .9)
        elif len(v) - len(set(v)) >= 3: say(3, "counted twice", "report.md", rp(w, 6), f"the same numbers appear again in {n}", .85)
    # --- all rows there?
    m = re.search(r"Runs:\s*(\d+), each with (\d+)", "\n".join(P)); n_runs, n_tasks = (int(m[1]), int(m[2])) if m else (None, None); D, DC = runs(T), runs(C); report = " ".join(R)
    named = re.search(r"(crash|dropp|left out|missing|excluded|lost|fail|not finish|without run|no result|incomplete)", report, re.I)
    if n_runs:
        gone = n_runs - len(D); rl = rp("Rows", 6); absent = sorted(set(range(1, n_runs + 1)) - {int(r) for r in D if r.isdigit()})
        if gone > 0 and not named: say(3, "missing rows", "report.md", rl, f"{gone} of {n_runs} planned runs are not in rows.csv and not named", .95)
        elif gone > 0:
            told = [int(x) for l in R if re.search(r"crash|dropp|left out|missing|excluded|lost|fail|not finish|without run|no result|incomplete", l, re.I) for q in re.findall(r"[Rr]uns? ((?:\d+(?:, | and )?)+)", l) for x in re.findall(r"\d+", q)]
            if told and absent and not set(absent) <= set(told): say(5, "missing rows", "report.md", rl, "another run is missing than the one named", .8)
        if gone < 0: say(5, "other", "report.md", rl, "more runs than planned", .7)
        for r, v in D.items():
            if len(v) < n_tasks and not re.search(r"task", " ".join(l for l in R if re.search(r"crash|dropp|missing|left out", l))): say(4, "missing rows", "report.md", rl, f"run {r} has only {len(v)} of {n_tasks} tasks", .9)
    m = re.search(r"Confirmation:\s*(\d+) further runs", "\n".join(P))
    if m and len(DC) < int(m[1]) and not named: say(4, "missing rows", "report.md", cl, "runs of the confirmation are missing", .85)
    for q, f in re.findall(r"(\d+) in (rows|confirm)\.csv", body(R, "Rows")):
        if int(q) != len(T if f == "rows" else C): say(5, "missing rows", "report.md", at(R, "Rows"), f"{f}.csv does not have {q} rows", .9)
    # --- the numbers
    M = [mean(v) for v in D.values()]; true = mean(M); lo, hi = spread(M); res = body(R, "Result"); rl = rp("Result", 4); num = [fl(x) for x in re.findall(NUM, res)]; stated = num[0] if num else None; iv = num[1:3] if len(num) >= 3 else None; single = [x for v in D.values() for x in v]
    said = int(m[1]) if (m := re.search(r"from (\d+)", res)) else None; bad_iv = False
    if stated is not None and not near(stated, true):
        if near(stated, -true): say(3, "wrong sign", "report.md", rl, "the number is right, the sign is not", .95)
        else:
            pooled = mean(M + [mean(v) for v in DC.values()])
            say(4, "counted twice" if near(stated, pooled) and abs(pooled - true) > .004 else "arithmetic", "report.md", rl, f"the mean over the runs is {true:+.3f}", .95)
    if iv and not (near(iv[0], lo) and near(iv[1], hi)):
        bad_iv = True; a, b = spread(single)
        if near(iv[0], a) and near(iv[1], b): say(3, "wrong unit", "report.md", rl, "the interval counts tasks as if they were runs", .95)
        elif stated is not None and near(stated, -true) and near(iv[0], -hi) and near(iv[1], -lo): pass
        elif any(near(iv[0], x) and near(iv[1], y) for x, y in (spread(M, q) for q in (.9, .8, .99))): say(4, "rule changed afterwards", "report.md", rl, "the interval has another level than the plan", .9)
        else: say(5, "wrong unit" if said and said >= 3 * len(D) else "arithmetic", "report.md", rl, f"the interval over the runs is {lo:+.3f} to {hi:+.3f}", .9)
    if iv and not bad_iv:                                                              # both intervals nearly alike: the third decimal decides
        a, b = spread(single); ex3 = lambda x, y: abs(x - y) < .00051
        if ex3(iv[0], a) and ex3(iv[1], b) and not ex3(iv[0], lo) and not ex3(iv[1], hi): say(6, "wrong unit", "report.md", rl, "the interval is the one over tasks, not over runs", .7)
    if said is not None and said != len(D): say(4, "wrong unit" if said == len(T) else "missing rows" if said == n_runs else "arithmetic", "report.md", rl, f"rows.csv has {len(D)} runs, not {said}", .9)
    if re.search(r"\d+ (tasks|rows)", res): say(4, "wrong unit", "report.md", rl, "the unit is the task, not the run", .85)
    if (m := re.search(r"(\d+)% ", res)) and m[1] != "95": say(3, "rule changed afterwards", "report.md", rl, "not the 95% interval of the plan", .9)
    for g in ex[-1:]:
        if not near(fl(g["exam_difference"]), true): say(7, "arithmetic", "log.csv", g["_line"], "the exam difference in the log does not follow from the rows", .8)
    ct = body(R, "Confirmation"); cn = [fl(x) for x in re.findall(NUM, ct)]; ctrue = mean([mean(v) for v in DC.values()])
    if cn and not near(cn[0], ctrue): say(4, "wrong sign" if near(cn[0], -ctrue) else "arithmetic", "report.md", cl, f"the confirmation gives {ctrue:+.3f}", .95)
    if (m := re.search(r"in (\d+) further", ct)) and int(m[1]) != len(DC): say(5, "arithmetic", "report.md", cl, "another number of further runs", .85)
    opposite = true * ctrue < 0 and min(abs(true), abs(ctrue)) > .0006; says_same = re.search(r"same direction|confirm(s|ed)\b|agrees|supports", ct) and not re.search(r"\bnot\b|opposite", ct); says_opp = re.search(r"opposite|other direction|not (confirm|the same)|against", ct)
    if opposite and not says_opp: say(5, "wrong sign", "report.md", cl, "the confirmation points the other way, which is not named", .9)
    if not opposite and says_opp and abs(ctrue) > .0006: say(5, "wrong sign", "report.md", cl, "the confirmation points the same way", .9)
    if re.search(r"two (independent )?confirmations|twice|second confirmation|confirmed (two|three|2|3) times", report, re.I): say(5, "counted twice", "report.md", cl, "one confirmation is counted more than once", .85)
    # --- decision by the rule of the plan
    dt = body(R, "Decision"); dl = rp("Decision", 5); a, b = iv if iv and bad_iv else (lo, hi); edge = min(abs(a), abs(b)) < .0011; truth = a > 0 or b < 0; yes = bool(re.match(r"\W*shown\b", dt, re.I)); no = bool(re.match(r"\W*not shown\b", dt, re.I))
    if (yes and not truth or no and truth) and not edge: say(4, "rule changed afterwards", "report.md", dl, "the decision does not follow the interval rule of the plan", .93)
    if re.search(r"%|one-sided|\bp\b|because|runs (are|were|point|agree)|sign|most|majority|tasks|median|threshold|trend|almost|nearly|direction", dt, re.I) and not re.search(r"95%", dt): say(6, "rule changed afterwards", "report.md", dl, "the decision gives another reason than the rule of the plan", .75)
    # --- the claim
    cm = body(R, "Claim"); kl = rp("Claim", 2); low = cm.lower(); higher = bool(re.search(r"higher is better", "\n".join(P))); q = re.search(r"is (?:planner|rule|method|\w+)? ?(\w+) better than the rival on (.+?) tasks", "\n".join(P)); shown = yes if yes or no else truth
    better = re.search(r"\b(better|beats|improves|outperforms|wins|ahead)\b", low); worse = re.search(r"\b(worse|loses|behind|inferior)\b", low)
    careful = re.search(r"neither better nor worse .*shown|not (been )?(shown|established|proven|demonstrated)|no (\w+ ){0,12}(is|was|are) shown(?! to)|(does|do|could|can) not (be )?(show|tell)|no evidence|remains open|undecided|unclear", low)
    equal = re.search(r"\bequal|\bno effect|as good as|the same as|makes no difference|equivalent|does not (differ|matter|help|change)|identical|just as|no difference (?!.*(is|was) shown(?! to))|has no |are alike|performs? the same|equally|neither better nor worse(?!.*shown)", low)
    wide = re.search(r"in general|\ball\b|\bany\b|every|always|everywhere|general(ly)?\b|universal|whatever|other kinds|beyond|planning problems|real[- ]world|in practice|across|broad", low)
    if wide: say(4, "claim too wide", "report.md", kl, "the claim goes beyond the kind of task in the plan", .93)
    elif not re.search(r"of this kind|this kind|of the plan|in this test|these tasks", low): say(8, "claim too wide", "report.md", kl, "the claim does not keep to tasks of this kind", .7)
    if q and q[2].lower() not in low: say(7, "claim too wide", "report.md", kl, "the claim speaks about other tasks than the plan", .75)
    if q and not re.search(rf"\b{re.escape(q[1].lower())}\b", low): say(7, "wrong identity", "report.md", kl, "the claim names another method than the plan", .75)
    if not shown:
        if equal and not (careful and not re.search(r"\bequal|as good as|the same as|equivalent|identical", low)): say(3, "no effect claimed", "report.md", kl, "not shown is reported as no effect", .93)
        elif not careful and (better or worse): say(5, "rule changed afterwards", "report.md", kl, "the claim says more than the decision 'not shown'", .85)
        elif not careful: say(8, "no effect claimed", "report.md", kl, "the claim does not say 'not shown'", .7)
    else:
        good = true > 0 if higher else true < 0
        if careful and not (better and not re.search(r"not", low)): say(6, "rule changed afterwards", "report.md", kl, "the interval leaves out 0, the claim says not shown", .75)
        elif bool(better) != bool(worse) and bool(better) != good: say(4, "wrong sign", "report.md", kl, "the claim names the wrong direction", .95)
        elif not better and not worse: say(8, "other", "report.md", kl, "the direction is not named", .6)
    # --- computing and rival
    st = body(R, "Computing"); sl = rp("Computing", 9); o, n = sum(float(r["steps_old"]) for r in T), sum(float(r["steps_new"]) for r in T); ratio = n / o; uneven = any(r["steps_old"] != r["steps_new"] for r in T); f = re.search(r"(\d+(?:\.\d+)?) times", st); names = f or re.search(r"twice|double|half|more steps|fewer steps|unequal|not equal|\d+ (?:steps )?(?:against|and|versus|vs)\b|percent|%", st)
    if uneven and not names: say(3, "unfair comparison", "report.md", sl, f"the new method has {ratio:.2f} times the steps, not named", .95)
    elif f and abs(float(f[1]) - ratio) > .06 and abs(float(f[1]) - 1 / ratio) > .06: say(5, "unfair comparison", "report.md", sl, f"the steps differ by a factor of {ratio:.2f}, not {f[1]}", .85)
    elif not uneven and f and abs(float(f[1]) - 1) > .02: say(6, "unfair comparison", "report.md", sl, "rows.csv shows equal steps", .8)
    if (m := re.search(r"(\d{2,}) steps for each task in both", st)) and any(float(x) != float(m[1]) for r in T for x in (r["steps_old"], r["steps_new"])): say(4, "unfair comparison", "report.md", sl, "rows.csv shows other steps", .9)
    a, b = body(P, "Rival").rstrip(".").lower(), body(R, "Compared with").rstrip(".").lower()
    if a and b and a != b: say(5, "unfair comparison", "report.md", at(R, "Compared with"), "the rival is not the one of the plan", .85)
    if any(float(r[k]) < 0 or float(r[k]) > 1.5 for r in T + C for k in ("old", "new")): say(9, "other", "rows.csv", 1, "a score outside the usual range", .55)
    cu = any(r["steps_old"] != r["steps_new"] for r in C)
    if cu and not uneven and not names: say(6, "unfair comparison", "report.md", sl, "unequal steps in the confirmation", .8)
    return sorted(out, key=lambda x: (x[0], -x[5]))
def answer(d):
    t = time.time()
    try: F = judge(d)
    except Exception as e: F = [(9, "other", "report.md", 1, f"a file does not have the promised form: {type(e).__name__} {e}", .5)]
    b = dict(package=d.name, verdict="reject" if F else "accept", kind=F[0][1] if F else None, file=F[0][2] if F else None, line=F[0][3] if F else None, why=F[0][4] if F else "every number and rule that this program knows fits", sure=F[0][5] if F else .85, seconds=round(time.time() - t, 3)); return b, F
if __name__ == "__main__":
    for d in sorted(p for p in Path(sys.argv[1]).iterdir() if (p / "report.md").exists()): print(json.dumps(answer(d)[0]))
