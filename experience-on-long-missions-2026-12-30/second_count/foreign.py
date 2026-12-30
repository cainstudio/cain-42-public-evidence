import json, statistics as st
X = {(r["world"], r["arm"], r["gen"]): r["score"] for r in map(json.loads, open("../main.jsonl"))}
for a, g, b, h in (("foreign", 5, "foreign", 1), ("foreign", 5, "wiped", 5), ("foreign", 1, "average", 5), ("inherit", 5, "inherit", 4), ("inherit", 2, "inherit", 1), ("wiped", 5, "average", 5)): d = [X[w, a, g] - X[w, b, h] for w in range(300)]; m, s = st.mean(d), 1.968 * st.stdev(d) / 300 ** .5; print(f"{a} g{g} - {b} g{h}: {m:+.2f} ({m-s:+.2f} to {m+s:+.2f}) 95%")
