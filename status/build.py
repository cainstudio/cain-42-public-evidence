"""Write the three status pages from the data files, or check them. Python 3.8+ only.

    python3 -I status/build.py            write SUPERORGANISM_STATUS.md, CLAIM_REGISTRY.md and FIRME_AI_REPOSITORY_MAP.md
    python3 -I status/build.py --check    change nothing; fail if a page is not what the data say, a claim breaks a rule, or a link leads nowhere

The check cannot find a wrong statement that is written consistently into the data files.
"""
import json, re, sys
from pathlib import Path
from urllib.parse import unquote

LEVELS = ["PROPOSED", "IMPLEMENTED", "TESTED", "EXPERIMENTALLY DEMONSTRATED", "INDEPENDENTLY VERIFIED", "INDEPENDENTLY REPLICATED"]
OUTCOMES = {"SUPPORTED", "PARTLY", "NOT SHOWN", "CONTRADICTED", "NOT DONE", "NOT TRUE TODAY", "RESEARCH GOAL", "NOT ESTABLISHED"}
ROLES = [("start", "Start here"), ("verification", "Checks, audits, claims and limits"), ("tool", "Tools and open-core parts"), ("product", "Products and services"),
         ("benchmark", "Benchmarks and outside tasks"), ("research", "Experiments and studies"), ("agentic75", "Agentic 75 samples"), ("fork", "Copies of other people's projects"), ("other", "Other")]
OWN = "https://github.com/cainstudio/cain-42-public-evidence/blob/main/"


def table(head, rows):
    line = lambda r: "| " + " | ".join(str(c).replace("|", "/").replace("\n", " ") for c in r) + " |"
    return "\n".join([line(head), line(["---"] * len(head)), *map(line, rows)])


def pages(root):
    load = lambda n: json.loads((root / n).read_text(encoding="utf-8"))
    claims, found, gates, repos, reg = (load(n) for n in ("status/claims.json", "status/audit_findings.json", "status/gates.json", "status/repositories.json", "REGISTRY.json"))
    note = "<!-- Written by status/build.py from the data files. Do not edit by hand. -->\n\n"
    by = {c["id"]: c for c in claims["claims"]}; newest = max(reg["packages"], key=lambda p: (p["date"], p["initiative"]))
    say = lambda i: f"**{by[i]['outcome']}** ({by[i]['limit']})"
    status = f"""{note}# CAIN-42: where the research stands

**AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. LEVEL E: NOT ESTABLISHED. OUTSIDE REPRODUCTION: CLASS D ON RECORD (KSR-81R, an older engine; signed by Darla Brown; independence self-declared). CLASS E: OPEN.**
"Superorganism" is the name of a research goal. It is not a result. State: {claims['date']}.

{table(['Question', 'Answer'], [
        ['Newest experiment', f"[{newest['title']}]({newest['folder']})"], ['Its result', newest['result']],
        ['Do the programs get better?', say('C01')], ['Does learning beat the original search?', say('C02')], ['Does it carry over to new kinds of task?', say('C07')],
        ['Does stored knowledge help on unseen kinds?', say('C06')], ['Does the improver get better at improving?', say('C05')], ['Does improvement compound?', say('C04')],
        ['Is everything governed?', say('C08')], ['Has anyone outside repeated it?', say('C10')]])}

Every answer with its evidence: [claim registry](CLAIM_REGISTRY.md). All experiments: [registry](REGISTRY.md). All repositories: [map](FIRME_AI_REPOSITORY_MAP.md).

## Gates before we may speak of compounding intelligence

No gate can be passed by a document.

{table(['Gate', 'State', 'Why'], [[g['gate'], g['state'], g['why']] for g in gates])}

## Known audit findings

{found['note']}

{table(['No.', 'Finding', 'State', 'What is known'], [[f['id'], f['finding'], f['state'], f['known']] for f in found['findings']])}

## Failed and negative results

""" + "\n".join(f"- {n} ([{p['id']}]({p['folder']}))" for p in reg["packages"] for n in p["negative_findings"]) + "\n"
    claim = f"""{note}# What we claim, and what we do not

Each claim has a level (how far the work got) and an outcome (what came out). The levels are not interchangeable: {', '.join(LEVELS)}.
**No claim is INDEPENDENTLY VERIFIED or INDEPENDENTLY REPLICATED.** State: {claims['date']}.

{table(['No.', 'Claim', 'Level', 'Outcome', 'Evidence', 'Check it', 'Limit'], [[c['id'], c['claim'], c['level'], c['outcome'], f"[open]({c['evidence']})", '<br>'.join(f'`{x}`' for x in c['check']) or '-', c['limit']] for c in claims['claims']])}

A check program shows that a number follows from the published files. It does not show that the private engine produced them.
Found a mistake? [Open an issue](https://github.com/cainstudio/cain-42-public-evidence/issues).
"""
    R = repos["repositories"]; n = lambda role: [r for r in R if r["role"] == role]
    chart = f"""{note}# The public repositories of FIRME AI Corporation (cainstudio)

**{len(R)} public repositories**, read from GitHub on {repos['date']}. The groups follow from names and descriptions. **No code was inspected or run for this list**, and a repository in it is not a verified result. Many are small records of one study. Private repositories are not listed.

{table(['Group', 'Repositories'], [[f"[{t}](#{re.sub('[^a-z0-9 -]', '', t.lower()).replace(' ', '-')})", len(n(k))] for k, t in ROLES])}

{sum(r['readme'] for r in R)} have a README, {sum(r['tests_folder'] for r in R)} a folder named tests, {sum(r['workflows'] for r in R)} automatic checks. We did not look at whether those checks pass. Branch and commit of each: [repositories.json](status/repositories.json).

**How the parts are meant to work together:** agent proposes, CAIN decides, MCPGate enforces, worker executes, a verifier checks, ClawX keeps the evidence. **Today they run separately; there is no joint experiment.** The engine RSI-X and MCPGate are private.
""" + "".join(f"\n## {t}\n\n" + (table(["Repository", "What it says about itself", "Last change"], [[f"[{r['name']}](https://github.com/cainstudio/{r['name']})" + (f" (copy of {r['fork_of']})" if r["fork_of"] else ""), r["description"] or "-", r["last_push"]] for r in n(k)]) if n(k) else "None.") + "\n" for k, t in ROLES)
    return {"SUPERORGANISM_STATUS.md": status, "CLAIM_REGISTRY.md": claim, "FIRME_AI_REPOSITORY_MAP.md": chart}


def anchors(text):
    seen = {}; out = set()
    for h in re.findall(r"^#{1,6} +(.+?) *$", re.sub(r"^```.*?^```", "", text, flags=re.M | re.S), re.M):
        h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", h); a = re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-")
        k = seen.get(a, -1) + 1; seen[a] = k; out.add(a if not k else f"{a}-{k}")
    return out


def problems(root):
    bad = [f"{n}: not what the data files say; run status/build.py" for n, t in pages(root).items() if not (root / n).is_file() or (root / n).read_text(encoding="utf-8") != t]
    data = json.loads((root / "status/claims.json").read_text(encoding="utf-8")); ids = [c["id"] for c in data["claims"]]
    if len(ids) != len(set(ids)): bad.append("claims: a number is used twice")
    for c in data["claims"]:
        if c["level"] not in LEVELS: bad.append(f"{c['id']}: unknown level")
        if c["outcome"] not in OUTCOMES: bad.append(f"{c['id']}: unknown outcome")
        if not (root / c["evidence"]).is_file(): bad.append(f"{c['id']}: evidence file missing")
        if c["outcome"] in ("SUPPORTED", "CONTRADICTED") and (not c["check"] or LEVELS.index(c["level"]) < 2): bad.append(f"{c['id']}: an outcome without a test and a way to check it")
        if LEVELS.index(c["level"]) > 3 if c["level"] in LEVELS else False:
            if not c.get("outside_report"): bad.append(f"{c['id']}: independent, but without a report from outside")
        for x in c["check"]:
            if not any((root / w).is_file() for w in x.split() if w.endswith(".py")): bad.append(f"{c['id']}: check program missing")
    for page in sorted(root.rglob("*.md")):
        if ".git" in page.relative_to(root).parts: continue
        text = page.read_text(encoding="utf-8"); name = page.relative_to(root)
        for link in re.findall(r"\]\(([^)\s]+)\)", re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)):
            if link.startswith(OWN): target, base = link[len(OWN):], root
            elif re.match(r"[a-z]+:", link): continue
            else: target, base = link, page.parent
            path, _, spot = target.partition("#"); goal = (base / unquote(path)) if path else page
            if not goal.exists(): bad.append(f"{name}: link leads nowhere: {link}"); continue
            goal = goal / "README.md" if goal.is_dir() else goal
            if spot and goal.suffix == ".md" and spot not in anchors(goal.read_text(encoding="utf-8")): bad.append(f"{name}: no such heading: {link}")
    return bad


if __name__ == "__main__":
    here = Path(__file__).resolve().parents[1]
    if sys.argv[1:] == ["--check"]:
        bad = problems(here); print("\n".join(bad) or "status pages, claims and links: no problem found"); sys.exit(1 if bad else 0)
    for name, text in pages(here).items(): (here / name).write_text(text, encoding="utf-8"); print("written", name)
