"""The five machine engines. Each fills in results for its requirements; a requirement nobody filled in counts as INCOMPLETE."""
import base64, csv, functools, importlib.util, json, math, random, re, statistics as st
from datetime import datetime, timezone
from pathlib import Path
from . import ed25519
from .frozen import *
from .safe import Malformed, Unsafe, binary, canon, load_csv, load_json, load_lines, sha, sha_file
REPO = Path(__file__).resolve().parents[2]

class Case:
    """One submission: the opened copy `d`, the registry of the reviewers, and the results so far."""
    def __init__(self, d, registry): self.d, self.reg, self.res, self.x = Path(d), registry, {}, {}
    def put(self, i, result, observed, evidence=(), deviations=()):
        assert i in REQ and result in RESULTS and i not in self.res, i
        self.res[i] = dict(result=result, observed=str(observed)[:600], evidence=sorted(evidence), deviations=[str(x)[:300] for x in deviations][:20])
    def ok(self, i, good, observed, evidence=(), deviations=(), bad="FAIL"): self.put(i, "PASS" if good else bad, observed, evidence, deviations)
    def files(self): return sorted(p.relative_to(self.d).as_posix() for p in self.d.rglob("*") if p.is_file())

def when(s):
    if not isinstance(s, str) or not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", s): raise Malformed(f"time must look like 2027-01-31T12:00:00Z: {str(s)[:40]!r}")
    try: return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError: raise Malformed(f"no such time: {s}")
def at(x, *ks):
    for k in ks: x = x.get(k) if isinstance(x, dict) else None
    return x
def template():
    def walk(x, pre=()): return [y for k, v in x.items() for y in walk(v, pre + (k,))] if isinstance(x, dict) else [pre]
    return walk(json.loads((REPO / "class-e-replication-kit/ATTESTATION_TEMPLATE.json").read_text()))
def empty(v): return v is None or (isinstance(v, str) and (not v.strip() or re.search(r"\b(todo|tbd|xxx|fill in|your name|example\.com)\b", v, re.I) or "|" in v))
def norm(s): return re.sub(r"[^a-z0-9]+", " ", str(s).casefold()).strip()
def program_digest(d): return sha(canon([[p.relative_to(d).as_posix(), sha_file(p)] for p in sorted((d / "program").rglob("*")) if p.is_file()]))

# ---------------------------------------------------------------- A: intake
def intake(c):
    d, F = c.d, c.files(); miss = [f for f in FILES if f not in F]
    c.ok("A02", not miss, "all there" if not miss else "missing: " + ", ".join(miss), bad="INCOMPLETE")
    odd = [f for f in F if f not in FILES and f.split("/")[0] not in FOLDERS]; c.ok("A07", not odd, f"{len(F)} files" if not odd else "unexpected: " + ", ".join(odd[:8]))
    bins = [f for f in F if binary(d / f)]; src = [f for f in F if f.startswith("program/")]
    c.put("A08", "FAIL" if bins else "PASS" if src else "INCOMPLETE", "binary: " + ", ".join(bins[:5]) if bins else f"{len(src)} source files", src[:5])
    def take(name, f, load):
        try: c.x[name] = load(d / f); return None
        except (Malformed, OSError) as e: c.x[name] = None; return f"{f}: {e if isinstance(e, Malformed) else 'missing' if isinstance(e, FileNotFoundError) else e.strerror}"          # never the temporary path: reports must be repeatable
    bad = take("att", "ATTESTATION.json", load_json); A = c.x["att"]
    if A is None: c.put("A03", "INCOMPLETE" if "ATTESTATION.json" in miss else "FAIL", bad)
    else:
        gaps = [".".join(k) for k in template() if empty(at(A, *k))]; wrong = [k for k, v in (("schema", "cain42.class_e_attestation.v2"),) if A.get(k) != v]
        c.put("A03", "FAIL" if wrong else "INCOMPLETE" if gaps else "PASS", "wrong schema" if wrong else "empty: " + ", ".join(gaps[:12]) if gaps else "complete", ["ATTESTATION.json"])
    P1, P2 = take("plan", "plan.json", load_json), take("env", "environment.json", load_json); P, V = c.x["plan"], c.x["env"]
    need = {"plan.json": (P, ("study", "replication_id", "spec_sha256", "protocol_sha256", "params", "lines", "tests", "correction", "program_sha256", "published_utc", "differences")), "environment.json": (V, ("os", "arch", "language", "hardware", "machine_id_sha256"))}
    gaps = [f"{f}: {k}" for f, (x, ks) in need.items() if x is not None for k in ks if k not in x or x[k] is None or x[k] == ""]
    shape = [] if P is None or (isinstance(P.get("lines"), list) and all(isinstance(l, dict) and set(l) == {"line", "seed"} and isinstance(l["line"], str) and type(l["seed"]) is int for l in P["lines"])) else ["plan.json: lines must be a list of {line: text, seed: whole number}"]
    if shape: c.x["plan"] = P = None
    broken = [e for e in (P1, P2) if e and e.split(":")[0] not in miss] + shape
    c.put("A05", "FAIL" if broken else "INCOMPLETE" if gaps or P1 or P2 else "PASS", "; ".join(broken or gaps or [e for e in (P1, P2) if e]) or "complete", ["plan.json", "environment.json"])
    ids = {f"{n}": x.get("study") for n, x in (("ATTESTATION.json", A), ("plan.json", P)) if x}; wrong = [f"{k}: {v!r}" for k, v in ids.items() if v != STUDY]
    c.put("A04", "FAIL" if wrong else "PASS" if len(ids) == 2 else "INCOMPLETE", "; ".join(wrong) or f"{len(ids)} of 2 documents name {STUDY}")
    bad = [take("log", "run.jsonl", load_lines), take("chain", "chain.jsonl", load_lines), take("rows", "results.csv", rows), take("ana", "analysis.json", load_json), take("sums", "SHA256SUMS", sums)]
    real = [b for b in bad if b and b.split(":")[0] not in miss]
    if c.x["rows"] is not None and not c.x["rows"][0]: real.append("results.csv: no rows")
    c.put("A06", "FAIL" if real else "INCOMPLETE" if any(bad) else "PASS", "; ".join(real or [b for b in bad if b]) or "all readable")

def sums(p):
    S = []
    for l in p.read_bytes().decode("utf-8", "replace").splitlines():
        if not l.strip(): continue
        m = re.fullmatch(r"([0-9a-f]{64}) [ *](?:\./)?(\S.*)", l)
        if not m: raise Malformed(f"line not understood: {l[:60]!r}")
        S.append((m[2], m[1]))
    return S
def rows(p):
    H, twice, texts = {}, [], []
    for r in load_csv(p, COLUMNS):
        try: k, v = (r[0], r[1], int(r[2]), r[3]), float(r[4])
        except ValueError: raise Malformed(f"not a number: {r}")
        if not math.isfinite(v) or v < 0 or not re.fullmatch(r"\d+(\.\d+)?", r[4]): raise Malformed(f"impossible waste: {r[4][:30]!r}")
        if k in H: twice.append(k)
        H[k] = v; texts.append(len(r[4].partition(".")[2]))
    return H, twice, texts

# ---------------------------------------------------------------- C: evidence
def evidence(c):
    d, F, A = c.d, c.files(), c.x["att"]; S, body = c.x["sums"], [f for f in c.files() if f not in ("SHA256SUMS", "ATTESTATION.json", "ATTESTATION.json.sig")]
    if S is None: c.put("E01", "INCOMPLETE", "no readable manifest"); c.put("E02", "INCOMPLETE", "no readable manifest")
    else:
        wrong = [n for n, h in S if n in F and sha_file(d / n) != h]; names = [n for n, _ in S]
        c.ok("E01", not wrong and bool(S), f"{len(S)} digests" if not wrong else "changed: " + ", ".join(wrong[:8]), ["SHA256SUMS"])
        gone, extra, twice = sorted(set(names) - set(F)), sorted(set(body) - set(names)), sorted({n for n in names if names.count(n) > 1})
        c.ok("E02", not (gone or extra or twice), "same files" if not (gone or extra or twice) else f"listed but missing: {gone[:5]}; not listed: {extra[:5]}; twice: {twice[:5]}")
    try: key = base64.b64decode(str(at(A, "replicator", "public_key")), validate=True); key = key[-32:] if len(key) == 44 else key
    except ValueError: key = b""
    c.x["key"] = key.hex() if len(key) == 32 else None
    if A is None: [c.put(i, "INCOMPLETE", "no readable attestation") for i in ("E03", "E04", "E05")]
    else:
        a, b = at(A, "files", "sha256sums_sha256"), at(A, "plan", "sha256"); good = "SHA256SUMS" in F and a == sha_file(d / "SHA256SUMS"), b in [sha_file(d / n) for n in ("plan.json", "PLAN.md") if n in F]
        c.put("E03", "INCOMPLETE" if "SHA256SUMS" not in F or empty(a) or empty(b) else "PASS" if all(good) else "FAIL", f"manifest fits: {good[0]}; plan fits: {good[1]}", ["ATTESTATION.json", "SHA256SUMS", "plan.json"])
        if "ATTESTATION.json.sig" not in F or not c.x["key"]: c.put("E04", "INCOMPLETE", "signature or key missing")
        else:
            raw = (d / "ATTESTATION.json.sig").read_bytes()[:400]
            try: raw = raw if len(raw) == 64 else base64.b64decode(raw.strip(), validate=True)
            except ValueError: raw = b""
            good = ed25519.verify(key, (d / "ATTESTATION.json").read_bytes(), raw); c.ok("E04", good, "valid" if good else "not valid", ["ATTESTATION.json.sig"])
        t = next((k for k in c.reg.get("replicator_keys", []) if k.get("key") == c.x["key"]), None)
        who = t and norm(t.get("name")) == norm(at(A, "replicator", "name")); way = t and str(t.get("obtained_via", "")).strip()
        c.put("E05", "NOT_VERIFIABLE" if not t else "FAIL" if not who else "PASS" if way else "INCOMPLETE", "the only copy of this key is in the package itself" if not t else "the key is registered for somebody else" if not who else f"obtained via: {way}")
    chain, plan = c.x["chain"], c.x["plan"]
    if not chain: [c.put(i, "INCOMPLETE", "no readable chain") for i in ("E06", "E07", "E08")]
    else:
        bad, prev, ts = [], "0" * 64, []
        for n, r in enumerate(chain, 1):
            if set(r) != {"n", "prev", "event", "replication_id", "utc", "artifacts", "digest"}: bad.append(f"record {n}: wrong fields"); break
            if r["n"] != n: bad.append(f"record {n}: number {r['n']}")
            if r["prev"] != prev: bad.append(f"record {n}: does not follow the one before")
            if r["digest"] != sha(canon({k: v for k, v in r.items() if k != "digest"})): bad.append(f"record {n}: content changed")
            if plan and r["replication_id"] != plan.get("replication_id"): bad.append(f"record {n}: belongs to another replication")
            try: ts.append(when(r["utc"]))
            except Malformed as e: bad.append(f"record {n}: {e}")
            prev = r["digest"]
        if ts != sorted(ts): bad.append("times go backwards")
        c.ok("E06", not bad, f"{len(chain)} records" if not bad else "; ".join(bad[:5]), ["chain.jsonl"])
        bad, named = [], {}
        for r in chain:
            for n, h in (r.get("artifacts") if isinstance(r.get("artifacts"), dict) else {}).items(): named[n] = h
        must = {"plan_published": ["PLAN.md", "plan.json"], "results_written": ["results.csv"], "run_finished": ["run.jsonl"], "analysis_written": ["analysis.json"]}
        for e, fs in must.items():
            a = next((r.get("artifacts") for r in chain if r.get("event") == e), None)
            if a is not None: bad += [f"{e} does not name {f}" for f in fs if not isinstance(a, dict) or f not in a]
        bad += [f"{n}: " + ("not in the package" if n not in F else "other content") for n, h in sorted(named.items()) if n not in F or sha_file(d / n) != h]
        c.ok("E07", not bad, f"{len(named)} files" if not bad else "; ".join(bad[:6]))
        ev = [r.get("event") for r in chain]; order = [e for e in ev if e in EVENTS]
        c.put("E08", "PASS" if order == list(EVENTS) and ev[-1] == "packaged" else "INCOMPLETE" if any(e not in ev for e in EVENTS) else "FAIL", " > ".join(map(str, ev))[:300])
    try:
        g = lambda e: when(next(r["utc"] for r in chain if r["event"] == e)); log = c.x["log"]
        seq = [("plan.json", when(plan["published_utc"])), ("attested time stamp", when(at(A, "plan", "timestamp_utc"))), ("first line starts", min(when(r["start_utc"]) for r in log)), ("last line ends", max(when(r["end_utc"]) for r in log)), ("results written", g("results_written")), ("packaged", g("packaged")), ("signed", when(A["date_utc"]))]
        bad = [f"{a} is after {b}" for (a, x), (b, y) in zip(seq, seq[1:]) if x > y] + [f"line {r.get('line')}: ends before it starts" for r in log if when(r["end_utc"]) < when(r["start_utc"])][:3]
        for k, v in (("first_real_run_utc", seq[2][1]), ("last_run_utc", seq[3][1])):
            if when(at(A, "run", k)) != v: bad.append(f"attestation {k} differs from the log")
        if g("plan_published") > seq[2][1]: bad.append("chain: plan after the first run")
        c.ok("E09", not bad, "in order" if not bad else "; ".join(bad))
    except Malformed as e: c.put("E09", "FAIL", e)
    except (KeyError, TypeError, StopIteration, ValueError, AttributeError): c.put("E09", "INCOMPLETE", "times missing")
    seen, twice = {}, []
    for f in F:
        if (d / f).stat().st_size > 0:
            h = sha_file(d / f)
            if h in seen: twice.append((seen[h], f))
            seen.setdefault(h, f)
    hard = [x for x in twice if not all(f.startswith("program/") for f in x)]
    c.ok("E10", not hard, f"{len(twice)} copies, all inside program/" if not hard else f"same content: {hard[:4]}", deviations=twice)
    c.put("E11", "NOT_VERIFIABLE", f"named service: {at(A, 'plan', 'timestamp_service')}; a program without network cannot look it up"); c.put("E12", "NOT_VERIFIABLE", f"named place: {at(A, 'files', 'published_at')}")

# ---------------------------------------------------------------- B: independence
WORDS = set("if else for while return def class import from in not and or lambda with try except int double float char void static struct break continue switch case unsigned long const let var fn func function".split())
def shingles(text):
    text = re.sub(r'"""[\s\S]*?"""|/\*[\s\S]*?\*/|//[^\n]*|#(?!include)[^\n]*', " ", text); text = re.sub(r'"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'', " S ", text)
    t = [w if w in WORDS or not (w[0].isalnum() or w[0] == "_") else "0" if w[0].isdigit() else "n" for w in re.findall(r"[A-Za-z_]\w*|\d[\w.]*|\S", text)]
    return {s for s in (tuple(t[i:i + ANCESTRY_K]) for i in range(len(t) - ANCESTRY_K + 1)) if len(set(s)) >= ANCESTRY_KINDS}          # runs of a data table say nothing about the author
def ours():
    d = REPO / "feedback-study-2026-12-28"; return [d / n for n in ("search.py", "cycles.py", "archive.py", "scale.py", "analyse.py", "recheck.py", "pack.c")] + [REPO / "class-e-replication-kit/check_submission.py"]
@functools.lru_cache(None)
def _base(): b = {p.name: (sha_file(p), shingles(p.read_text())) for p in ours()}; return b, set().union(*(s for _, s in b.values()))
def ancestry(files):
    (base, whole), out, pool = _base(), [], set()
    for p in files:
        s = shingles(p.read_bytes()[:2 ** 21].decode("utf-8", "replace")); same = [n for n, (h, _) in base.items() if h == sha_file(p)]
        out.append((p.name, 1.0 if same else len(s & whole) / len(s) if len(s) >= 20 else 0.0, same)); pool |= s
    for n, (_, s) in base.items():          # the other way round: how much of one of our programs is in the package, however much is wrapped around it
        if len(s) >= 100: out.append((f"parts of {n}", len(s & pool) / len(s), []))
    return out
@functools.lru_cache(None)
def published():
    out = set()
    for l in (REPO / "feedback-study-2026-12-28/results/rows.jsonl").read_text().splitlines():
        r = json.loads(l); a = {"no feedback": "no_feedback", "programs": "programs", "programs, results ignored": "results_ignored", "strategy": "strategy"}[r["arm"]]
        out |= {(a, i, round(100 * y["hidden"], 6)) for i, y in enumerate(r["rows"], 1)}
    for r in csv.DictReader((REPO / "class-e-replication-kit/readiness_test_results.csv").read_text().splitlines()): out.add((r["arm"], int(r["cycle"]), round(float(r["waste_percent"]), 6)))
    return out
def independence(c):
    d, A, V = c.d, c.x["att"], c.x["env"] or {}
    if A is None: [c.put(i, "INCOMPLETE", "no readable attestation") for i in ("I01", "I02", "I03", "I04", "I08")]
    else:
        need = [("ties", k) for k in ("controlled_by_cain_or_firme_ai", "paid", "help_from_cain", "other_ties")] + [("method", "own_implementation"), ("method", "saw_cain_programs_first"), ("run", "own_machines_and_accounts")]
        gap = [".".join(k) for k in need if empty(at(A, *k))]; c.ok("I01", not gap, "all declared" if not gap else "not declared: " + ", ".join(gap), bad="INCOMPLETE")
        x, y = at(A, "ties", "controlled_by_cain_or_firme_ai"), at(A, "run", "own_machines_and_accounts")
        c.put("I02", "INCOMPLETE" if x is None or y is None else "PASS" if x is False and y is True else "FAIL", f"controlled: {x}; own machines: {y}")
        hit = [k for k in c.reg.get("ineligible_keys", []) if k.get("key") == c.x["key"]] + [k for k in c.reg.get("earlier_submitters", []) if k.get("key") == c.x["key"] and norm(k.get("name")) != norm(at(A, "replicator", "name"))]
        c.put("I03", "INCOMPLETE" if not c.x["key"] else "FAIL" if hit else "PASS", f"known as: {hit[0].get('who') or hit[0].get('name')}" if hit else "not in the register")
        said = " | ".join(norm(at(A, "replicator", k)) for k in ("name", "affiliation", "contact")); hit = [n for n in c.reg.get("team_names", []) if norm(n) and f" {norm(n)} " in f" {said} "]
        c.ok("I04", not hit, "not in the register" if not hit else "in the register: " + ", ".join(hit))
        paid, bad = at(A, "ties", "paid"), []
        if paid not in (True, False): bad.append("paid must be true or false")
        if paid is True and norm(at(A, "ties", "payer_and_amount")) in ("", "none", "no", "n a"): bad.append("paid, but not by whom and how much")
        if paid is False and norm(at(A, "ties", "payer_and_amount")) not in ("none", "no", "n a", "nobody"): bad.append("not paid, but a payer is named")
        c.ok("I08", not bad, f"paid: {paid}; help: {at(A, 'ties', 'help_from_cain')}; ties: {at(A, 'ties', 'other_ties')}" if not bad else "; ".join(bad))
    src = [p for p in sorted((d / "program").rglob("*")) if p.is_file() and not binary(p)]
    if not src: c.put("I05", "INCOMPLETE", "no program")
    else:
        a = ancestry(src); top = max(a, key=lambda x: x[1]); c.ok("I05", top[1] < ANCESTRY_LIMIT, f"highest share {top[1]:.3f} in {top[0]}, limit {ANCESTRY_LIMIT}" + (f", identical to {top[2]}" if top[2] else ""), ["program/"])
    text = [f for f in c.files() if f.startswith("logs/") or f in ("environment.json", "run.jsonl")]; hits = []
    for f in text:
        t = (d / f).read_bytes()[:2 ** 22].decode("utf-8", "replace").casefold(); hits += [f"{f}: {m}" for m in c.reg.get("team_markers", []) if m.casefold() in t]
    m = V.get("machine_id_sha256"); hits += ["machine registered as: " + str(x.get("who")) for x in c.reg.get("machines", []) if x.get("id") == m]
    c.put("I06", "FAIL" if hits else "PASS" if V else "INCOMPLETE", "; ".join(hits[:5]) or f"{len(text)} files searched")
    H = c.x["rows"]
    if not H or not H[0]: c.put("I07", "INCOMPLETE", "no rows")
    else: pub = published(); n = sum((k[1], k[2], round(v, 6)) in pub for k, v in H[0].items()) / len(H[0]); c.ok("I07", n < COPIED_LIMIT, f"share of rows also in our tables: {n:.4f}, limit {COPIED_LIMIT}")

# ---------------------------------------------------------------- D: reproducibility
def reproducibility(c):
    A, P, H, log = c.x["att"], c.x["plan"], c.x["rows"], c.x["log"]
    if P is None: [c.put(i, "INCOMPLETE", "no readable plan") for i in ("R01", "R02", "R04", "R08", "R11")]
    else:
        c.ok("R01", (P.get("spec_sha256"), P.get("protocol_sha256")) == (SPEC_SHA, PROTOCOL_SHA), "compared", ["plan.json"])
        q = P.get("params"); diff = [k for k in PARAMS if not isinstance(q, dict) or q.get(k) != PARAMS[k]]; c.ok("R02", not diff, "as frozen" if not diff else "changed: " + ", ".join(diff))
        L = {l["line"]: l["seed"] for l in P["lines"]}; seeds = list(L.values()); old = [s for s in seeds if 90_000_000 <= s < 90_010_000 or 2026123000 <= s < 2026123060]
        bad = (["the same seed or line twice"] if len(set(seeds)) < len(seeds) or len(L) < len(P["lines"]) else []) + ([f"our seeds: {old[:3]}"] if old else [])
        if log is not None: bad += [f"line {r.get('line')}: ran with seed {r.get('seed')}, planned {L.get(r.get('line'))}" for r in log if L.get(r.get("line")) != r.get("seed")][:5]
        c.put("R04", "FAIL" if bad else "INCOMPLETE" if log is None or not L else "PASS", "; ".join(bad) or f"{len(L)} seeds")
        h = program_digest(c.d) if (c.d / "program").is_dir() else None; c.put("R08", "INCOMPLETE" if h is None else "PASS" if h == P.get("program_sha256") else "FAIL", f"program folder {h}")
        a, b = norm(P.get("differences")), norm(at(A, "method", "differences_from_spec")); c.put("R11", "INCOMPLETE" if not a or not b else "PASS" if a == b else "FAIL", f"plan: {a[:120]}; attestation: {b[:120]}", deviations=[] if a in ("none", "no") else [f"declared: {P.get('differences')}"])
    x, y = at(A, "method", "own_implementation"), at(A, "method", "saw_cain_programs_first"); c.put("R07", "INCOMPLETE" if x is None or y is None else "PASS" if x is True and y is False else "FAIL", f"own: {x}; saw ours first: {y}")
    if not H or not H[0]: [c.put(i, "INCOMPLETE", "no rows") for i in ("R03", "R05", "R06")]
    else:
        H, _, dec = H; bad = [k for k in H if k[1] not in ARMS or WORLD.get(k[2]) != k[3]]; c.ok("R03", not bad, "as specified" if not bad else f"not in the specification: {bad[:3]}")
        short = sum(n < DECIMALS for n in dec); fine = short <= .02 * len(dec); c.ok("R05", fine, f"{short} of {len(dec)} values with fewer than {DECIMALS} decimals", bad="INCOMPLETE")
        G = {}
        for k, v in H.items(): G.setdefault((k[0], k[2]), []).append((k[3], v))
        full = {g: v for g, v in G.items() if len(v) == 4 and v[0][0] in LOW}; off = [g for g, v in sorted(full.items()) if not whole([y for _, y in v], v[0][0])]
        c.put("R06", "INCOMPLETE" if not full else "NOT_VERIFIABLE" if not fine else "PASS" if not off else "FAIL", f"{len(full) - len(off)} of {len(full)} groups fit" + (f", first misfit {off[0]}" if off else ""), ["results.csv"])
    if log is None or P is None: c.put("R09", "INCOMPLETE", "no readable log or plan")
    else:
        good = [r.get("line") for r in log if r.get("exit") == 0]; gone = [l["line"] for l in P["lines"] if l["line"] not in good]; mute = [r.get("line") for r in log if r.get("exit") != 0 and empty(r.get("note"))]; more = sorted({x for x in good if good.count(x) > 1})
        c.put("R09", "FAIL" if mute or more else "INCOMPLETE" if gone else "PASS", f"{len(good)} good runs, {len(log) - len(good)} failed; without a good run: {gone[:5]}; failed without a note: {mute[:5]}; more than one good run: {more[:5]}", ["run.jsonl"])
    c.put("R10", "NOT_VERIFIABLE", "the engine never starts submitted programs; needs the rerun of a reviewer")
def whole(vs, world, dec=DECIMALS):
    tol = (LOW[world] + WINDOW) * 10 ** -dec / 200 + 1e-6
    return any(all(abs(v / 100 * L - round(v / 100 * L)) < tol for v in vs) for L in range(LOW[world] - WINDOW, LOW[world] + WINDOW + 1))

# ---------------------------------------------------------------- E: statistics
def wilcoxon(d):
    """two-sided signed-rank test, normal approximation with tie correction, zeros left out"""
    d = sorted((x for x in d if x), key=abs); n = len(d); ranks, i, ties = [0.0] * n, 0, 0
    if not n: return 1.0
    while i < n:
        j = i + 1
        while j < n and abs(d[j]) == abs(d[i]): j += 1
        for k in range(i, j): ranks[k] = (i + j + 1) / 2
        ties += (j - i) ** 3 - (j - i); i = j
    T = sum(r if x > 0 else -r for r, x in zip(ranks, d)); var = n * (n + 1) * (2 * n + 1) / 6 - ties / 12        # variance of the signed sum
    return math.erfc(abs(T) / math.sqrt(2 * var)) if var > 0 else 1.0
def five(H):
    N = sorted({k[0] for k in H}); V = {(k[0], k[1], k[2]): v for k, v in H.items()}
    def m(n, a, lo, hi): return sum(V[n, a, c] for c in range(lo, hi + 1)) / (hi - lo + 1)
    D = {"F1": [m(n, "no_feedback", 2, 8) - m(n, "programs", 2, 8) for n in N], "F2": [m(n, "results_ignored", 2, 8) - m(n, "programs", 2, 8) for n in N],
         "F3": [m(n, "no_feedback", 6, 8) - m(n, "programs", 6, 8) - m(n, "no_feedback", 2, 4) + m(n, "programs", 2, 4) for n in N],
         "F4": [m(n, "no_feedback", 2, 8) - m(n, "strategy", 2, 8) for n in N], "F5": [m(n, "no_feedback", 9, 10) - m(n, "programs", 9, 10) for n in N]}
    D = {k: [round(x, 10) for x in d] for k, d in D.items()}          # equal differences stay equal: ties must not depend on the noise of adding
    raw = {k: wilcoxon(d) for k, d in D.items()}; out, top = {}, 0.0
    for i, k in enumerate(sorted(raw, key=lambda k: (raw[k], k))):
        d = D[k]; n = len(d); top = max(top, min(1.0, raw[k] * (5 - i))); mean, sd = st.fmean(d), st.stdev(d); rng = random.Random(202); b = sorted(st.fmean(rng.choices(d, k=n)) for _ in range(4000)); s = sorted(d)[n // 10: n - n // 10]
        out[k] = dict(n=n, mean=mean, median=st.median(d), sd=sd, low=b[100], high=b[3899], better=sum(x > 0 for x in d), worse=sum(x < 0 for x in d), p_raw=raw[k], p_holm=top, effect_dz=mean / sd if sd else 0.0,
                      smallest_effect_found_in_80_percent=2.8016 * sd / math.sqrt(n), trimmed_mean=st.fmean(s), halves=[st.fmean(d[: n // 2]), st.fmean(d[n // 2:])])
    return {k: {w: steady(v) for w, v in out[k].items()} for k in sorted(out)}
def steady(v):
    """12 significant digits: mathematical libraries differ in the last one or two of 17, and reports must be the same everywhere"""
    return [steady(x) for x in v] if isinstance(v, list) else float(f"{v:.12g}") if isinstance(v, float) else v
def rule(Q, lines, whole_study):
    if lines < MIN_LINES or not whole_study: return "INCOMPLETE"
    s = [0 if Q[f]["p_holm"] >= ALPHA else 1 if min(Q[f]["mean"], Q[f]["median"]) > 0 else -1 if max(Q[f]["mean"], Q[f]["median"]) < 0 else 0 for f in ("F1", "F2")]
    return "CONTRADICTED" if -1 in s else "REPLICATED" if s == [1, 1] else "NOT REPLICATED"
def kit(): 
    s = importlib.util.spec_from_file_location("kit_check", REPO / "class-e-replication-kit/check_submission.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def statistics(c):
    H, P, A, R, log = c.x["rows"], c.x["plan"], c.x["att"], c.x["ana"], c.x["log"]; ids = [f"S{i:02}" for i in range(1, 11)]
    if not H or not H[0]: [c.put(i, "INCOMPLETE", "no rows") for i in ids]; return
    H, twice, _ = H; H = {k: v for k, v in H.items() if k[1] in ARMS and WORLD.get(k[2]) == k[3]}; N = sorted({k[0] for k in H}); miss = [(n, a, k) for n in N for a in ARMS for k, w in WORLD.items() if (n, a, k, w) not in H]
    done = [n for n in N if n not in {m[0] for m in miss}]; c.ok("S01", len(done) >= MIN_LINES, f"{len(done)} complete lines", bad="INCOMPLETE")
    c.put("S02", "FAIL" if twice else "INCOMPLETE" if miss else "PASS", f"{len(miss)} missing {miss[:2]}, {len(twice)} twice {twice[:2]}")
    if P is None: c.put("S03", "INCOMPLETE", "no readable plan")
    else: L = {l["line"] for l in P["lines"]}; a, b = sorted(L - set(N)), sorted(set(N) - L); c.ok("S03", L and not a and not b, f"planned {len(L)}, in the results {len(N)}; left out {a[:5]}; not planned {b[:5]}")
    if miss or len(N) < 10: [c.put(i, "INCOMPLETE", "rows missing or fewer than 10 lines") for i in ("S04", "S05", "S06", "S07", "S08", "S09")]
    else:
        Q = five(H); c.x["five"] = Q; k = kit().analyse({(a[0], a[1], a[2]): v for a, v in H.items()}); gap = [f for f in Q if abs(Q[f]["mean"] - k[f]["mean"]) > 1e-9 or abs(Q[f]["median"] - k[f]["median"]) > 1e-9 or abs(Q[f]["p_holm"] - k[f]["p"]) > 1e-9]
        if c.res.get("R05", {}).get("result") != "PASS": c.put("S04", "INCOMPLETE", "too few decimals: ties would depend on the noise of adding")
        else: c.ok("S04", not gap, "the same" if not gap else f"different: {gap}", ["results.csv"], [] if not gap else ["defect of the engine or of the kit, not of the submission"])
        T = at(R, "results") if isinstance(at(R, "results"), dict) else {}
        want = ("mean", "median", "p_holm"); gap = [f"{f}.{w}" for f in Q for w in want if type(at(T, f, w)) not in (int, float)]; extra = sorted(set(T) - set(Q)); tests = isinstance(P, dict) and P.get("tests") == "wilcoxon signed-rank, two-sided" and P.get("correction") == "holm over F1 to F5" and at(R, "tests") == P["tests"] and at(R, "correction") == P["correction"]
        c.put("S06", "INCOMPLETE" if gap or R is None else "FAIL" if extra or not tests else "PASS", f"not reported: {gap[:6]}; not planned: {extra[:3]}; planned tests: {tests}", ["analysis.json"])
        if gap: c.put("S05", "INCOMPLETE", "numbers not reported")
        else:
            first = lambda s: float(m[0].replace("\u2212", "-")) if (m := re.search(r"[-+\u2212]?\d+(?:\.\d+)?", str(s))) else None
            off = [f"attestation {f}: {str(at(A, 'results', f))[:40]}, rows give {Q[f]['mean']:+.3f}" for f in Q if A and ((x := first(at(A, "results", f))) is None or abs(x - Q[f]["mean"]) > .0051)] + ([f"attestation: {at(A, 'run', 'lines')} lines, rows have {len(N)}"] if A and at(A, "run", "lines") != len(N) else [])
            off += [f"{f}.{w}: reported {T[f][w]}, rows give {Q[f][w]:.4g}" for f in Q for w in want[:2] if abs(T[f][w] - Q[f][w]) > TOL_REPORTED] + [f"{f}: reported p {T[f]['p_holm']}, rows give {Q[f]['p_holm']:.3g}" for f in Q if (T[f]["p_holm"] < ALPHA) != (Q[f]["p_holm"] < ALPHA)]; c.ok("S05", not off, "as reported" if not off else "; ".join(off[:4]))
        first = {a: wilcoxon([H[n, a, 1, "home"] - H[n, "no_feedback", 1, "home"] for n in N]) for a in ARMS[1:]}; c.ok("S07", min(first.values()) >= BALANCE_ALPHA, ", ".join(f"{a} p={p:.3g}" for a, p in first.items()))
        prints = {}
        for n in N: prints.setdefault(tuple(H[n, a, k, w] for a in ARMS for k, w in WORLD.items()), []).append(n)
        same = [v for v in prints.values() if len(v) > 1]; c.ok("S08", not same, f"{len(prints)} different lines" if not same else f"the same: {same[:3]}")
        v = rule(Q, len(N), not miss); c.x["rule"] = v; said = at(A, "result"); c.put("S09", "INCOMPLETE" if said is None else "PASS" if said == v == at(R, "result") else "FAIL", f"rule gives {v}; attestation says {said}; analysis says {at(R, 'result')}")
    said = at(A, "run", "lines_dropped_or_repeated"); fails = sorted({str(r.get("line")) for r in log or [] if r.get("exit") != 0})
    none = norm(said) in ("none", "no", "0"); c.put("S10", "INCOMPLETE" if empty(said) or log is None else "FAIL" if none == bool(fails) or any(not re.search(rf"\b{re.escape(l)}\b", str(said)) for l in fails) else "PASS", f"log: repeated {fails[:8]}; declared: {str(said)[:120]}")
