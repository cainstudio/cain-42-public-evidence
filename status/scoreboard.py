"""Scoreboard by dimension.  python3 -I status/scoreboard.py . [--check]
RULE FOR THE ROWS. Dimensions with a registry category of their own show EVERY row of that category, automatically: generations, second_order, transfer, governance and audit. For the others there is no such category; there the rows are chosen by hand (PICK), and the page says so and gives the counts of all categories.
Results, intervals and outcomes come from REGISTRY.json, except the rows in OWN. Sizes, states and summaries are written here. A question that is not found, or a row without a size, stops the build. No total score."""
import collections, json, sys
from pathlib import Path
R = Path(sys.argv[1]); H = Path(__file__).resolve().parent; P = json.loads((R / "REGISTRY.json").read_text()); P = P if isinstance(P, list) else P["packages"]
X = [(p, e) for p in P for e in p["experiments"]]; V = {"SUPPORTED": "supported", "NOT_SHOWN": "not shown", "CONTRADICTED": "contradicted", "DESCRIPTIVE": "described", "INVALID": "invalid test"}
E181 = "https://github.com/cainstudio/cain-42-study-e181-compounding-chains"
# (dimension, state, plain summary, category shown in full, [(folder, question, size)])
D = [
 ("Capability", "SUPPORTED against our own start; not against simple or textbook methods", "Programs get better than where they started, and one search beats some published rivals. Simple greedy search does as well, random settings beat our evolved search policies, on one kind of packing task a known rule beats our result, and on our circuit problems a textbook method solves far more.", None,
  [("strong-rivals", "Does our best method solve", "90 worlds"), ("generation-history", "Do generations improve", "3,024 scored generations"), ("data", "Learned search better", "5 lineages"), ("parent-rule", "Better than OpenEvolve's", "40 tasks"), ("parent-rule", "Better than simple greedy", "40 tasks"), ("search-policy", "Do evolved policies beat random", "48 tasks, 120 random settings"), ("search-policy", "Do these formulas still beat the known", "2 formulas"), ("compounding-45", "Does growing knowledge beat one", "45 worlds")]),
 ("Compounding over generations", "NOT ESTABLISHED; most tests speak against it", "In one small study six generations in a row beat their parent, by adding six changes that people had prepared, until they were used up (E181, first row; the programs that made it are private). In the main engine and in most trials gains get rarer instead of building on each other. In a made-up world built with recurring parts, a growing library kept gaining over five generations (see 'Handing knowledge on'); the improver itself did not get better.", "generations",
  [("five-tests", "Do two generations of an evolving", "40 lines"), ("five-tests", "Is G2 better than its predecessor", "560 tasks"), ("five-generation", "Do five generations beat", "18 plain searches, 6 chains"), ("strong-rivals", "Do five generations make smaller", "3 seeds")]),
 ("Second-order improvement", "ONE STEP in a small world, internal; it did not carry over", "Once, a process that CAIN chose made better improvements than its first one; with a new wording of the tasks the gain was exactly zero. Other gains were matched by random settings or could be chance.", "second_order", []),
 ("Higher-order improvement", "NOT ESTABLISHED", "Third order means that the improver of the improver gets better. No test shows it. The closest results are the rows on an improver of the improver and on a fixed top level, under second-order improvement.", None, []),
 ("Handing knowledge on", "SUPPORTED on related tasks", "Checked knowledge helps later work on the same kind of task. A rival with 35% more computing does as well on new problems. The largest gain comes from worlds built with recurring parts; in worlds without them it is zero.", None,
  [("five-generations", "Does handing on the library beat", "48 worlds"), ("five-generations", "Does it beat one learner", "48 worlds"), ("five-generations", "Does inheritance still beat starting empty with a quarter", "40 worlds"), ("feedback-study", "Do checked findings help later", "60 lines"), ("feedback-study", "Is it the evidence", "60 lines"), ("compounding-45", "Control: does it still win on new problems when the rival has 35%", "45 worlds")]),
 ("Transfer to unseen tasks", "MIXED", "Some gains carry over to new kinds of task made by us. Others vanish or turn into a loss.", "transfer", [("small-switch", "Does it carry over", "4 unseen kinds of stream")]),
 ("Several engines together", "NOT MEASURED", "No experiment has joined two of our engines. LSD, HEARTFORGE and CRYPTON have never been measured together. Two abilities of one engine did more than their sum; teams of searchers did not beat one.", None,
  [("two-abilities", "Do two abilities together give more", "45 worlds, one engine"), ("offline-experiments", "Do teams beat one searcher", "pilot; size not in the package text")]),
 ("Research efficiency", "SMALL GAINS", "Better choice of experiments saves some computing. More computing still helps more than most new ideas.", None,
  [("when-to-stop", "Does the learning rule beat", "24 runs, six situations"), ("offline-experiments", "Does choosing experiments by evidence", "size not in the package text"), ("designed-schedules", "Are evolved schedules cheaper", "310 groups of problems"), ("five-tests", "Is CAIN's policy search better than racing", "48 chains")]),
 ("Finding its own mistakes", "PARTLY", "Testing findings on new data removes false ones, but one strict search does better. A test with planted errors is not done yet.", None,
  [("hypotheses-proofs", "Does refuting on new data", "300 investigations"), ("hypotheses-proofs", "Does it give more true findings", "300 investigations"), ("designed-schedules", "Does the chooser's confidence", "306 groups of problems")]),
 ("Governance", "NOT ESTABLISHED for the whole system", "Past generations match their signed campaign approvals. In a trial, two generations with a real task went through every step from permission to adoption; a program, not a person, gave the permission. Scan 13 found four ways around the approval check; in Scan 16 the engine and the gate were private and could not be audited.", "governance", [("audit-scan-13", "Governed loop", "one audit")]),
 ("Reliability: crashes, and keeping old abilities", "SIMULATED CRASHES ONLY", "In simulated missions one way of going on after a crash never did anything irreversible twice, but often had to ask a person. No public test yet of crashes during a real campaign. Keeping old abilities was only counted afterwards in one made-up world: no loss on the easiest tasks was shown on average, but with a quarter of the operations they were partly forgotten (five-generations-2026-12-30).", None,
  [("missions-that-survive", "Can a mission go on after a crash", "20,000 simulated missions"), ("missions-that-survive", "Does it ask less often", "20,000 simulated missions")]),
 ("Independent repetition", "0", "Nobody outside the project has repeated any result. An external AI auditor, commissioned by us, recalculated published numbers and re-ran four open studies; its latest public verdict is QUALIFIED, not a PASS.", "audit", []),
]
S = {"Does inheriting rule and step size beat": "120 lines", "Does inheriting the step size as well": "120 lines", "Does adjusting the adjustment": "120 lines", "Does starting with inherited rule and step size": "120 lines", "Does adjusting the step size alone": "120 lines", "Does it help when the improver changes and inherits": "48 worlds", "Do improver settings learned elsewhere": "48 worlds",
 "Does the most similar other data set": "7 data sets", "Does a mixture learned on older data sets": "13 sources, 22 records", "Does the process CAIN chose": "40 campaigns, and a repeat", "Does that carry over": "40 campaigns", "Is each of two generations": "4 chains", "Do gains build up over three": "4 chains", "Does a single generation with half": "6 lines", "Are four generations better": "12 chains",
 "Does each of five generations gain": "1 run", "Is the G5 search policy": "10 episodes", "How does the line score": "1 run", "Does the solver improve five": "6 trial chains", "Does a fixed top level": "6 chains, and 6 more", "Is an improver of improvers better": "60 chains", "Does a fixed improver of improvers": "60 chains", "Is the best result better": "60 tasks", "Does 16 times the compute help in foreign": "60 tasks",
 "Improved improver better than the first one, twelve": "12 lines", "Better than an improver changed": "12 lines", "Third generation better": "12 lines", "Improved improver better in a world": "12 lines", "Do improvements compound": "3,024 scored generations", "Do lineages improve again": "111 generations", "Does inherited knowledge raise": "size not in the registry",
 "Is every generation of Stages 12": "2,704 matched, 96 without a record", "Do checked findings help a new": "60 lines, 2 worlds", "Improved improver better than the first, new": "100 tasks, 1 improver line", "The same in a world": "100 tasks, 1 improver line", "Does that gain keep growing": "60 lines", "Does the gain survive": "size not in the package text", "Does a mechanism predict": "12 kinds of task",
 "Improver that improves itself": "16 lineages", "Does stored knowledge help": "60 pairs", "Steady improvement over five": "1 seed", "Does a search that changes its inventing": "none usable", "Does the rule keep the champion": "software tests", "Does the governed loop carry": "2 trial generations", "Learned search and recursion": "one audit", "Public claims": "one audit", "Does an improver of the improver": "8 seeds", "Can a learned rule for choosing experiments": "400 worlds", "Is changing the rules better": "8 seeds, 7 tasks", "Does trying missing rules": "8 seeds, 7 tasks", "Is another pre-test": "8 seeds, 7 tasks"}
MARK = {("archive-study", "Improved improver better than the first, new"): "counts as no support: random settings did as well", ("two-abilities", "Do two abilities together give more"): "but a textbook method solves 86.4 of 100 of these problems, our best 54.2"}
# results outside the registry; copied by hand, so checked by hand
OWN = {"Compounding over generations": [dict(question="Does each of six generations beat its parent? (E181)", outcome="SUPPORTED", result="6 of 6 in 3 of 3 chains, together +0.257 to +0.275; about 90% of the gain in generations 1 to 3", size="3 chains", exploratory=False, package=E181, in_registry=False)],
 "Independent repetition": [dict(question="Latest public audit: Scan 16, 28 December 2026", outcome="DESCRIPTIVE", result="QUALIFIED; published numbers and checksums reproduced, four open studies re-run; security of the open-core libraries not established", size="one audit, 15 repositories", exploratory=False, package="README.md#external-ai-audit-scan-16-28-december-2026", in_registry=False)]}
def row(p, e, size):
    m = next((t for (f, q), t in MARK.items() if p["folder"].startswith(f) and e["question"].startswith(q)), None)
    return dict(question=e["question"], outcome=e["outcome"], result=e["result"], size=size, exploratory=e["exploratory"], package=p["folder"], note=m)
def find(f, q):
    m = [(p, e) for p, e in X if p["folder"].startswith(f) and e["question"].startswith(q)]
    if len(m) != 1: sys.exit(f"{len(m)} entries for {f} | {q}")
    return m[0]
def size(q):
    m = [v for k, v in S.items() if q.startswith(k)]
    if len(m) != 1: sys.exit(f"{len(m)} sizes for {q}")
    return m[0]
J = []
for n, s, t, cat, L in D:
    rows = [row(p, e, size(e["question"])) for p, e in X if e["category"] == cat] if cat else []
    J.append(dict(dimension=n, state=s, summary=t, all_rows_of_category=cat, evidence=OWN.get(n, []) + rows + [row(*find(f, q), z) for f, q, z in L]))
day = max(p["date"] for p in P); C = collections.Counter((e["category"], e["outcome"]) for _, e in X)
def tally(rows): return ", ".join(f"{k} {V[o]}" for o in V if (k := sum(r["outcome"] == o for r in rows)))
out = ["# Scoreboard by dimension", "", f"Built from the evidence registry; newest package {day}. Built by [a program](status/scoreboard.py). **There is no total score:** a good row must not hide a bad one.", "", "**AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. Independent replications: 0.** All results are our own, mostly on made-up tasks.", "", "| Dimension | State today | Rows below |", "|---|---|---|"]
out += [f"| {j['dimension']} | **{j['state']}** | {tally(j['evidence']) or 'none'} |" for j in J]
for j in J:
    out += ["", f"## {j['dimension']}", f"**{j['state']}.** {j['summary']}"]
    if j["evidence"]:
        out += ["", f"*Every registry row of the category `{j['all_rows_of_category']}`, plus rows chosen by hand where they belong here.*" if j["all_rows_of_category"] else "*Rows chosen by hand.*", "", "| Question | Outcome | Result | Size | Package |", "|---|---|---|---|---|"]
        out += [f"| {r['question']} | **{V[r['outcome']]}**{', exploratory' if r['exploratory'] else ''}{'; ' + r['note'] if r.get('note') else ''} | {r['result']} | {r['size']} | [open]({r['package']}) |" for r in j["evidence"]]
out += ["", "## All rows of the registry, by category", "So that nobody has to trust our choice of rows. [The registry](REGISTRY.md) lists each of them.", "", "| Category | " + " | ".join(V.values()) + " |", "|---" * (len(V) + 1) + "|"]
out += [f"| {c} | " + " | ".join(str(C[c, o]) for o in V) + " |" for c in sorted({c for c, _ in C})]
out += ["", "Numbers in square brackets are intervals from the linked package, where the unit is explained.", ""]
text, data = "\n".join(out), json.dumps(dict(newest_package=day, total_score=None, dimensions=J), indent=1, ensure_ascii=False) + "\n"
F = ((R / "SCOREBOARD_BY_DIMENSION.md", text), (R / "status/scoreboard.json", data))
if "--check" in sys.argv: sys.exit(0 if all(p.read_text() == t for p, t in F) else "DIFFERENT: build again")
for p, t in F: p.write_text(t)
print(len(J), "dimensions,", sum(len(d["evidence"]) for d in J), "rows")
