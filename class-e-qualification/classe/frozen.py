"""The frozen requirements. Fixed on 30 December 2026, before any outside submission existed. Changing a value here means a new STANDARD version."""
STANDARD = "class-e-qualification/1"
STUDY = "feedback-study-2026-12-28"
SPEC_SHA = "c66f338cb8eaa340ec39bba06edcf6cadf59987d292c9fae6f7afffdfd3806ef"          # class-e-replication-kit/SPEC.md at 326c850
PROTOCOL_SHA = "7bffeb080870359deb6681de291ef457d9462c3b39b6bf018120d6099480a2c3"      # CLASS_E_PROTOCOL.md at 326c850
ARMS = ("no_feedback", "programs", "results_ignored", "strategy")
WORLD = {**{c: "home" for c in range(1, 9)}, 9: "foreign_1", 10: "foreign_2"}
COLUMNS = ("line", "arm", "cycle", "world", "waste_percent")
PARAMS = {"budget": {"no_feedback": 1000, "programs": 990, "results_ignored": 990, "strategy": 1000}, "home_cycles": 8, "foreign_cycles": 2, "training": [4, 1000], "check": [20, 1000], "hidden": [20, 2000], "max_nodes": 32, "memory_given": 5}
MIN_LINES, ALPHA, BALANCE_ALPHA = 60, 0.05, 0.001
# Lower bound of the hidden set: 40,000 items x mean size / bin size, plus half a bin for each of 20 instances. Window 400 = more than 8 standard deviations.
LOW, WINDOW, DECIMALS = {"home": 15870, "foreign_1": 16010, "foreign_2": 16510}, 400, 6
TOL_REPORTED, TOL_RERUN = 0.0015, 1e-6      # reported mean and median, in points (three decimals plus rounding); a rerun of the same program must agree to the sixth decimal
ANCESTRY_LIMIT, ANCESTRY_K, ANCESTRY_KINDS = 0.20, 12, 5       # share of 12-token runs, names and numbers ignored, also found in our programs
COPIED_LIMIT = 0.02                         # share of (arm, cycle, value) also in our published rows
FILES = ("ATTESTATION.json", "ATTESTATION.json.sig", "PLAN.md", "plan.json", "environment.json", "run.jsonl", "chain.jsonl", "results.csv", "analysis.json", "SHA256SUMS")
FOLDERS = ("program", "logs", "documents")
EVENTS = ("plan_published", "run_started", "run_finished", "results_written", "analysis_written", "packaged")
TOPICS = ("affiliation", "relationship_to_team", "ownership", "infrastructure", "execution_environment", "credentials", "source_ancestry", "access_to_original", "collaboration", "conflicts", "provenance")
ROLES = ("submission_administrator", "evidence_verifier", "statistical_reviewer", "qualification_adjudicator")
STATES = ("RECEIVED", "STRUCTURALLY_VALID", "INCOMPLETE", "REJECTED", "UNDER_REVIEW", "VERIFIED", "QUALIFIED")
MOVES = {"RECEIVED": {"STRUCTURALLY_VALID", "INCOMPLETE", "REJECTED"}, "STRUCTURALLY_VALID": {"UNDER_REVIEW", "INCOMPLETE", "REJECTED"}, "UNDER_REVIEW": {"VERIFIED", "INCOMPLETE", "REJECTED"},
         "VERIFIED": {"QUALIFIED", "REJECTED"}, "INCOMPLETE": set(), "REJECTED": set(), "QUALIFIED": set()}
RESULTS = ("PASS", "FAIL", "INCOMPLETE", "NOT_APPLICABLE", "NOT_VERIFIABLE")
EV, ST, AD = "evidence_verifier", "statistical_reviewer", "qualification_adjudicator"
# id: (component, requirement, how it is checked, who may settle it if a program cannot, what the check cannot see)
REQ = {
 "A01": ("intake", "The package opens safely: no links, no paths out of the folder, within the size limits", "opened file by file, never extracted blindly", None, ""),
 "A02": ("intake", "All mandatory files are there", "fixed list", None, ""),
 "A03": ("intake", "The attestation has every field of the kit template (schema v2) and none is empty or a placeholder", "field by field", None, "not whether the statements are true"),
 "A04": ("intake", "The study identifier is the frozen one, everywhere", "comparison", None, ""),
 "A05": ("intake", "plan.json and environment.json have their mandatory fields", "field by field", None, ""),
 "A06": ("intake", "run.jsonl, chain.jsonl, results.csv, analysis.json and SHA256SUMS can be read strictly", "strict parsers: no double keys, no NaN", None, ""),
 "A07": ("intake", "There are no unexpected files", "fixed list and three folders", None, ""),
 "A08": ("intake", "The program is there as source text; nothing in the package is a compiled program or a pickled object", "file signatures and endings", None, "an unusual binary format could be missed"),
 "I01": ("independence", "The replicator declares control, payment, help, ties and access to our programs", "attestation", None, "a declaration is not evidence"),
 "I02": ("independence", "The replicator is not controlled by CAIN or FIRME AI", "attestation", None, "a declaration is not evidence"),
 "I03": ("independence", "The signing key does not belong to the original team, to an auditor we commissioned, or to a different earlier submitter", "registry", None, "only keys in the registry"),
 "I04": ("independence", "Replicator, contact and affiliation are not in the register of the original team", "normalised names", None, "a false name is not seen"),
 "I05": ("independence", "The program does not share its text with our programs", "12-token runs without names and numbers", None, "a translation into another language or a thorough rewrite is not seen"),
 "I06": ("independence", "No trace of our machines, accounts or folders in logs and environment", "markers and registered machine hashes", None, "only known traces"),
 "I07": ("independence", "The results are not our published rows", "row by row", None, ""),
 "I08": ("independence", "Payment, help, ties and access that were declared are described", "attestation", None, ""),
 "I09": ("independence", "Independence was corroborated by a reviewer, on all eleven topics (level I3)", "signed review record", EV, "a corroborated statement can still be wrong"),
 "E01": ("evidence", "Every file has the SHA-256 in the manifest", "recalculated", None, "integrity, not truth"),
 "E02": ("evidence", "Manifest and package name the same files, each once", "comparison", None, ""),
 "E03": ("evidence", "The attestation names the SHA-256 of the manifest and of the plan", "recalculated", None, ""),
 "E04": ("evidence", "The signature over the attestation is valid for the key in it", "Ed25519", None, "shows who holds the key, not who that is"),
 "E05": ("evidence", "The key was obtained outside the package and belongs to the replicator", "trust store kept by the reviewers", None, "as good as the way the key was obtained"),
 "E06": ("evidence", "The evidence chain is unbroken: numbers, order and digests fit", "recalculated", None, "a chain can be built afterwards in one go"),
 "E07": ("evidence", "The chain names the files that are really there", "recalculated", None, ""),
 "E08": ("evidence", "The chain has all mandatory events in order", "fixed list", None, ""),
 "E09": ("evidence", "All times fit together: plan before run, run before results, results before signature", "comparison", None, "times are statements of the replicator"),
 "E10": ("evidence", "No evidence file appears twice under different names", "digests", None, ""),
 "E11": ("evidence", "An outside service shows that the plan existed before the first run", "a reviewer looks it up", EV, ""),
 "E12": ("evidence", "The same package is published in a place CAIN does not control", "a reviewer looks it up", EV, ""),
 "R01": ("reproducibility", "The plan names the frozen specification and protocol by digest", "comparison", None, ""),
 "R02": ("reproducibility", "The plan has the frozen parameters", "comparison", None, "whether the program follows them: R10"),
 "R03": ("reproducibility", "Arms, cycles and worlds are those of the specification", "every row", None, ""),
 "R04": ("reproducibility", "Every line has its own seed, planned, used as planned, and none of our published seeds", "plan against run log", None, ""),
 "R05": ("reproducibility", "The raw values are written with at least 6 decimals", "every row", None, ""),
 "R06": ("reproducibility", "The four arms of a cycle were scored on the same instances: one whole lower bound explains all four values as whole numbers of bins", "every group of four", None, "a careful forger can invent values that fit"),
 "R07": ("reproducibility", "Own implementation: declared, and written without having seen our programs", "attestation", None, "see I05"),
 "R08": ("reproducibility", "The program in the package is the one in the plan", "digest of the program folder", None, ""),
 "R09": ("reproducibility", "The run log has a successful run for every line, and every failure is explained", "plan against log", None, ""),
 "R10": ("reproducibility", "A reviewer ran the submitted program again on some lines and got the same rows", "signed review record; the engine never starts submitted code", EV, "covers only the lines that were run again"),
 "R11": ("reproducibility", "Differences from the specification are declared, and were in the plan", "plan against attestation", None, "undeclared differences: R10"),
 "S01": ("statistics", "At least 60 complete lines", "counted", None, ""),
 "S02": ("statistics", "No row is missing, none is there twice", "counted", None, ""),
 "S03": ("statistics", "Exactly the planned lines: none left out, none added, no early stop", "plan against rows", None, "lines dropped before the plan was published are not seen"),
 "S04": ("statistics", "F1 to F5 calculated from the raw rows by two separate programs agree", "this engine and check_submission.py of the kit", None, "both were written by CAIN"),
 "S05": ("statistics", "The numbers in analysis.json and in the signed attestation are those of the raw rows", "recalculated", None, ""),
 "S06": ("statistics", "All five questions are reported, with the planned tests and correction", "analysis.json", None, ""),
 "S07": ("statistics", "The arms do not differ in cycle 1, where they are still the same search", "Wilcoxon test at 0.001 for each arm against no_feedback", None, "one false alarm in about 330 honest studies"),
 "S08": ("statistics", "No line is a copy of another", "comparison of all values", None, ""),
 "S09": ("statistics", "The result follows from the rule fixed in the protocol", "rule applied to the recalculated numbers", None, ""),
 "S10": ("statistics", "Lines left out or repeated are declared as they are in the log", "log against attestation", None, ""),
 "S11": ("statistics", "A statistical reviewer checked the analysis and the limits", "signed review record", ST, ""),
 "X01": ("infrastructure", "The attack tests of exactly this version of the engine were run and behaved as expected", "report bound to the digest of the code", None, "known attacks only"),
 "Q01": ("review", "Four different people with four different keys filled the four roles; none is the replicator; CAIN fills at most the administrator", "review records, trust store", None, "two keys can belong to one person"),
 "Q02": ("review", "The adjudicator signed a decision for exactly this submission", "signed review record", AD, "")}
