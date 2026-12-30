"""Review records, independence level and the decision. Fails closed: whatever is missing, skipped or unclear blocks."""
import base64
from pathlib import Path
from . import ed25519
from .checks import at, norm
from .frozen import *
from .safe import Malformed, canon, load_json, sha, sha_file

def records(c, folder, sid):
    """Reads the signed review records. Only a record with a valid signature, by a key of the trust store that was not taken from the package, counts."""
    out, notes = {}, []; folder = Path(folder) if folder else None
    if not folder or not folder.is_dir(): return out, ["no review records"]
    docs = {sha_file(p) for p in (folder / "documents").rglob("*") if p.is_file()} if (folder / "documents").is_dir() else set(); c.x["docs"] = docs | {sha_file(c.d / f) for f in c.files()}
    for role in ROLES:
        p = folder / f"{role}.json"
        if not p.is_file(): notes.append(f"{role}: no record"); continue
        try: r = load_json(p); sig = base64.b64decode((folder / f"{role}.json.sig").read_bytes().strip(), validate=True)
        except (Malformed, OSError, ValueError) as e: notes.append(f"{role}: not readable ({type(e).__name__})"); continue
        k = next((k for k in c.reg.get("reviewer_keys", []) if k.get("key") == r.get("public_key") and role in k.get("roles", [])), None)
        try: good = bool(k) and ed25519.verify(bytes.fromhex(k["key"]), p.read_bytes(), sig)
        except ValueError: good = False
        why = "key not in the trust store for this role" if not k else "signature not valid" if not good else "no word on how the key was obtained" if not str(k.get("obtained_via", "")).strip() else "name differs from the trust store" if norm(k.get("name")) != norm(r.get("name")) else "record is for another submission" if r.get("submission_id") != sid else "wrong role" if r.get("role") != role else "conflict of interest not declared" if r.get("conflict_present") not in (True, False) else "has a conflict of interest" if r["conflict_present"] and role != "submission_administrator" else None
        if why: notes.append(f"{role}: {why}")
        else: out[role] = {**r, "_cain": k.get("belongs_to_cain") is not False}
    return out, notes

def independence_level(c, recs):
    """I0 to I3. Declarations alone never lead beyond I1."""
    bad = [i for i in ("I02", "I03", "I04", "I05", "I06", "I07") if c.res[i]["result"] == "FAIL"]; T = at(recs.get(EV, {}), "independence", "topics"); T = T if isinstance(T, dict) else {}; table, limits = {}, []
    for t in TOPICS:
        x = T.get(t) if isinstance(T.get(t), dict) else {}; ev = [h for h in x.get("evidence", []) if h in c.x.get("docs", ())] if isinstance(x.get("evidence"), list) else []
        kind = x.get("kind") if x.get("kind") in ("documentary_evidence", "technical_evidence", "independent_corroboration") and ev else "self_declaration"
        table[t] = dict(kind=kind, finding=x.get("finding") if x.get("finding") in ("clear", "concern") else "unresolved", evidence=ev, statement=str(x.get("statement", ""))[:300])
        if kind != "independent_corroboration" or table[t]["finding"] != "clear": limits.append(f"{t}: {kind}, {table[t]['finding']}")
    if bad: return "I0", table, ["evidence against independence: " + ", ".join(bad)] + limits
    if c.res["I01"]["result"] != "PASS": return "I0", table, ["not even declared completely"] + limits
    if not limits: return "I3", table, ["covers the documents that were looked at, not everything that could exist"]
    return ("I2" if any(x["kind"] != "self_declaration" for x in table.values()) else "I1"), table, limits

def settle(c, recs, notes):
    for i, (_, _, _, role, _) in REQ.items():
        if i in ("I09", "Q02") or not role: continue
        x = at(recs.get(role, {}), "checks", i); old = c.res.pop(i, None)
        if old and old["result"] != "NOT_VERIFIABLE": c.res[i] = old; continue
        if not isinstance(x, dict) or x.get("result") not in ("PASS", "FAIL"): c.res[i] = old or dict(result="NOT_VERIFIABLE", observed=f"needs a signed record of the {role}", evidence=[], deviations=[]); continue
        ev = [h for h in x.get("evidence", []) if h in c.x["docs"]] if isinstance(x.get("evidence"), list) else []
        c.put(i, "INCOMPLETE" if x["result"] == "PASS" and not ev else x["result"], f"{role}: {x.get('statement')}" + ("" if ev else " (no evidence that can be found)"), ev)
    lvl, table, limits = independence_level(c, recs); c.x["independence"] = dict(level=lvl, topics=table, limitations=limits)
    c.put("I09", "PASS" if lvl == "I3" else "FAIL" if lvl == "I0" and c.res["I01"]["result"] == "PASS" else "NOT_VERIFIABLE", f"level {lvl}")
    names, keys = [norm(r["name"]) for r in recs.values()], [r["public_key"] for r in recs.values()]; bad = []
    if len(set(names)) < len(names) or len(set(keys)) < len(keys): bad.append("one person or key fills two roles")
    if norm(at(c.x["att"], "replicator", "name")) in names or c.x.get("key") in keys: bad.append("the replicator reviews their own work")
    bad += [f"{role} belongs to CAIN" for role, r in recs.items() if role != "submission_administrator" and (r["_cain"] or any(f" {norm(n)} " in f" {norm(r['name'])} " for n in c.reg.get("team_names", []) if norm(n)))]
    c.put("Q01", "FAIL" if bad else "PASS" if len(recs) == 4 else "NOT_VERIFIABLE", "; ".join(bad + notes) or "four people, four keys")
    a = recs.get(AD, {}); c.put("Q02", {"QUALIFY": "PASS", "REFUSE": "FAIL"}.get(a.get("decision"), "NOT_VERIFIABLE") if str(a.get("reason", "")).strip() else "NOT_VERIFIABLE", f"{a.get('decision')}: {a.get('reason')}" if a else "no decision")

class States:
    def __init__(self, sid): self.sid, self.log, self.state = sid, [], None; self.to("RECEIVED", "package stored")
    def to(self, new, why):
        if new not in STATES or (self.state is None and new != "RECEIVED") or (self.state and new not in MOVES[self.state]): raise ValueError(f"move not allowed: {self.state} to {new}")
        r = dict(n=len(self.log) + 1, prev=self.log[-1]["digest"] if self.log else "0" * 64, submission_id=self.sid, state=new, reason=why); r["digest"] = sha(canon(r)); self.log.append(r); self.state = new

def decide(c, sid, synthetic, recs, notes):
    for i in REQ:
        if i not in c.res and not REQ[i][3] and i != "Q01": c.put(i, "INCOMPLETE", "the check did not run")
    settle(c, recs, notes); s = States(sid); R = {i: c.res[i]["result"] for i in REQ}; own = ("S04", "X01")          # own: faults of our infrastructure, never held against a submission
    intake = {i: r for i, r in R.items() if i[0] == "A"}; fails = [i for i, r in R.items() if r == "FAIL" and i not in own + ("Q01",)]; open_ = [i for i, r in R.items() if r not in ("PASS", "FAIL", "NOT_APPLICABLE") and not REQ[i][3] and i not in own + ("Q01", "E05")]
    if "FAIL" in intake.values(): s.to("REJECTED", "intake: " + ", ".join(i for i, r in intake.items() if r == "FAIL"))
    elif any(r != "PASS" for r in intake.values()): s.to("INCOMPLETE", "intake: " + ", ".join(i for i, r in intake.items() if r != "PASS"))
    else:
        s.to("STRUCTURALLY_VALID", "intake passed; says nothing about the science"); hard = [i for i in fails if i != "Q02"]
        if hard: s.to("REJECTED", "failed: " + ", ".join(hard))
        elif open_: s.to("INCOMPLETE", "open: " + ", ".join(open_))
        else:
            s.to("UNDER_REVIEW", "machine checks passed; people have to do the rest")
            if all(r == "PASS" for i, r in R.items() if i != "Q02"):
                s.to("VERIFIED", "every requirement except the adjudication is met")
                if R["Q02"] == "FAIL": s.to("REJECTED", "refused by the adjudicator")
                elif R["Q02"] == "PASS" and not synthetic: s.to("QUALIFIED", "adjudicated")
    block = [dict(id=i, requirement=REQ[i][1], result=R[i], observed=c.res[i]["observed"], needs=REQ[i][3] or "submission or infrastructure") for i in REQ if R[i] not in ("PASS", "NOT_APPLICABLE")]
    if synthetic: block.append(dict(id="SYNTHETIC", requirement="A demonstration can never qualify", result="FAIL", observed="marked as synthetic", needs="nothing: this cannot be lifted"))
    of = lambda *k: all(R[i] in ("PASS", "NOT_APPLICABLE") for i in REQ if i[0] in k); verified = of("A", "E", "R", "S") and s.state in ("UNDER_REVIEW", "VERIFIED", "QUALIFIED"); indep = verified and of("I") and R["Q01"] == "PASS"; valid = of("S")
    return dict(standard=STANDARD, study=STUDY, submission_id=sid, synthetic=synthetic, state=s.state,
        five_separate_questions=dict(infrastructure_ready=R["X01"] == "PASS", submission_accepted=s.state not in ("RECEIVED", "INCOMPLETE", "REJECTED"), replication_verified=verified and not synthetic, independent_replication=indep and not synthetic, scientific_qualification=s.state == "QUALIFIED"),
        result_by_the_rule=c.x.get("rule", "INCOMPLETE"), positive_statistical_conclusion_allowed=valid and not synthetic and c.x.get("rule") == "REPLICATED",
        designation=f"Class E for {STUDY} only" if s.state == "QUALIFIED" else None, independence=c.x["independence"], blockers=block, state_history=s.log,
        limitations=["Digests and signatures show that nothing was changed and who holds a key. They do not show that the experiment took place.", "Statistical significance is not practical importance and not generalisation; F1 to F5 speak about one small search on one kind of task."] + [f"{i}: {REQ[i][4]}" for i in REQ if REQ[i][4]])
