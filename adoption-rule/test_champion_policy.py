"""Tests of the rule on artificial programs, including attempts to get around it.   python3 -m pytest adoption-rule"""
import dataclasses, hashlib, json, os, random, sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).parent)); import paired_exam as A, champion_policy as P
START = {"id": "start", "kind": "param", "prior": .5}; asked = []

def make(role, name): asked.append(role); return [f"{role}/{name}/{g}/{i}" for g in "ab" for i in range(18)]
def score(p, t, s):
    if p.get("strategy") == "crash": raise RuntimeError
    return p["prior"] + (p.get("epsilon", 0) if "/b/" in t else 0) + random.Random(f"{t}{s}{p['id']}").gauss(0, .05) + random.Random(f"{t}{s}{p['prior']}").gauss(0, p.get("ucb_c", .02))
def new(tmp, **k): return P.Champions(tmp / "record.jsonl", START, score, lambda p: (p.get("kind") == "param", "kind"), make, lambda t: t, lambda t: t.split("/")[2], **k)
def c(i, q, **k): return {"id": i, "kind": "param", "prior": q, **k}

def test_01_13_marginal_gain_is_inconclusive(tmp_path):
    """The pattern of the pilot's generation 5 as fixed numbers: mean gain about +0.003, large spread between tasks."""
    table = lambda p, t, s: .6 if p["prior"] == .5 else .603 + (.17 if int(t.split("/")[-1]) % 2 else -.17)
    x = P.Champions(tmp_path / "r", START, table, lambda p: (True, ""), make, lambda t: t, lambda t: t.split("/")[2]); r = x.challenge(c("m", .51), "e1"); assert 0 < r["gain"] < .004 and r["event"] == "INCONCLUSIVE" and x.now == START
def test_01_equal_programs_are_rarely_adopted(tmp_path):
    """The rule is allowed to be wrong in about 5% of cases; here it is counted over 400 exams between equally good programs."""
    n = 0
    for k in range(400): r = random.Random(k); n += A.decide([.5 + r.gauss(0, .2) for _ in range(36)], [.5 + r.gauss(0, .2) for _ in range(36)])["adopt"]
    assert n / 400 < .09
def test_02_gain_with_a_clear_loss_in_one_group_is_rejected(tmp_path):
    x = new(tmp_path); r = x.challenge(c("m", .8, epsilon=-.4), "e1"); assert r["gain"] > .05 and r["event"] == "NOT_ADOPTED" and "worse in: b" in r["reason"] and x.now == START
def test_03_not_eligible(tmp_path):
    x = new(tmp_path)
    for k, p in enumerate((c("m", .9) | {"kind": "other"}, {"kind": "param", "prior": .9}, c("start", .9), c("m2", .9, strategy="crash"), "text", c("m3", float("inf")) if False else c("m4", .9, code_path="x"))): assert x.challenge(p, f"e{k}")["event"] == "INELIGIBLE" and x.now == START
def test_04_05_champion_stays_and_rollback_is_exact(tmp_path):
    x = new(tmp_path); assert x.challenge(c("good", .7, epsilon=.01), "e1")["event"] == "ADOPTED"; first = x.now; assert x.challenge(c("bad", .3), "e2")["event"] == "NOT_ADOPTED" and x.now == first; assert x.challenge(c("better", .9), "e3")["event"] == "ADOPTED"; x.rollback("test"); assert x.now == first; x.rollback("test"); assert x.now == START
    with pytest.raises(P.Refused): x.rollback("too far")
def test_06_07_no_sealed_task_exists_while_decisions_are_open(tmp_path):
    asked.clear(); x = new(tmp_path); x.search_tasks("s"); x.challenge(c("good", .7), "e1"); x.challenge(c("bad", .3), "e2"); assert "sealed" not in asked; x.close(); assert asked[-1] == "sealed"
    for f in (lambda: x.challenge(c("late", .99), "e3"), lambda: x.rollback("late"), x.close):
        with pytest.raises(P.Refused): f()
def test_07_overlap_of_sealed_and_validation_stops(tmp_path):
    x = P.Champions(tmp_path / "r", START, score, lambda p: (True, ""), lambda role, name: [f"{g}/{g}/{g}/{i}" for g in "ab" for i in range(18)], lambda t: t, lambda t: "a"); x.challenge(c("m", .5), "e")
    with pytest.raises(P.Refused): x.close()
def test_08_a_changed_record_is_refused(tmp_path):
    x = new(tmp_path); x.challenge(c("bad", .3), "e1"); x.challenge(c("good", .7), "e2"); f = tmp_path / "record.jsonl"; good = f.read_text(); lines = good.splitlines(True)
    for text in (good.replace("NOT_ADOPTED", "ADOPTED"), good.replace('"gain":-', '"gain":'), "".join(lines[1:]), lines[0] + lines[2], good[:-20], good + good, ""):
        f.write_text(text)
        with pytest.raises(P.Refused): P.read(f)
    f.write_text("".join(lines[:2])); assert P.read(f)[-1]["hash"] != x.head          # a cleanly cut end is only visible against a noted head
def test_08_returned_objects_are_copies(tmp_path):
    x = new(tmp_path); x.now["prior"] = 9; x.rows[0]["champion"]["prior"] = 9; p = c("good", .7); r = x.challenge(p, "e1"); p["prior"] = 9; r["champion"]["prior"] = 9; assert x.now["prior"] == .7 and P.read(tmp_path / "record.jsonl")
def test_09_restart_cannot_repeat_a_promotion(tmp_path):
    x = new(tmp_path); x.challenge(c("good", .7), "e1"); y = new(tmp_path); assert y.now == x.now and y.head == x.head
    with pytest.raises(P.Refused): y.challenge(c("good2", .9), "e1")
    assert y.challenge(c("good", .7), "e2")["event"] == "INELIGIBLE" and sum(r["event"] == "ADOPTED" for r in y.rows) == 1
def test_10_failed_promotions_keep_the_line(tmp_path):
    x = new(tmp_path); x.challenge(c("good", .7), "e1"); [x.challenge(p, n) for p, n in ((c("bad", .2), "e2"), (c("m", .9, strategy="crash"), "e3"))]; r = x.challenge(c("better", .9), "e4"); assert r["parent"] == "good" and P.read(tmp_path / "record.jsonl")
def test_11_candidate_cannot_bring_or_change_a_policy(tmp_path):
    x = new(tmp_path); assert x.challenge(c("m", .3, policy={"z": 0, "least": -1}), "e1")["event"] == "INELIGIBLE"
    with pytest.raises(dataclasses.FrozenInstanceError): P.Policy().z = 0
    with pytest.raises(P.Refused): new(tmp_path, policy=P.Policy(z=0.))
def test_12_every_decision_has_a_reason(tmp_path):
    x = new(tmp_path); [x.challenge(p, str(i)) for i, p in enumerate((c("a", .7), c("b", .3), c("d", .705, ucb_c=.3), {}))]; x.rollback("r"); x.close(); assert all(r["reason"] for r in x.rows)
def test_13_too_few_tasks(tmp_path):
    x = P.Champions(tmp_path / "r", START, score, lambda p: (True, ""), lambda role, name: [f"{name}/{i}" for i in range(9)], lambda t: t, lambda t: "a"); assert x.challenge(c("good", .9), "e")["event"] == "INCONCLUSIVE" and x.now == START
