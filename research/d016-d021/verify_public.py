"""Check D022 numerical claims from the anonymized public table, not raw campaign replay."""

from collections import Counter
from fractions import Fraction
from itertools import product
import json
from pathlib import Path


def check(condition, description):
    if not condition:
        raise ValueError(description)


def main():
    data = json.loads(Path(__file__).with_name("outcomes.json").read_text())
    d = data["D021"]
    for arm, solved in {"partition": 24, "inverted": 24, "D018-J": 0, "no-join": 0, "uniform": 0}.items():
        r = d["replication"][arm]
        check((r["solved"], r["trials"]) == (solved, 96), f"replication {arm}")
        check(sum(v["solved"] for v in r["families"].values()) == solved
              and sum(v["trials"] for v in r["families"].values()) == 96, f"replication families {arm}")
    arithmetic = d["arithmetic"]
    rows = arithmetic["trials"]
    arms = ("partition", "arithmetic-fallback")
    families = ("X1", "X2", "X3", "X4")
    pairs = range(1, 13)
    by_id = {(r["arm"], r["family"], r["pair"]): r for r in rows}
    check(len(rows) == len(by_id) == 96 and set(by_id) == set(product(arms, families, pairs)), "pair identities")
    totals = {a: Counter() for a in arms}
    components = ("root_scalar", "inverse_scalar", "combination_checks", "generation_slots", "index_entries",
                  "inverse_queries", "mask_entries", "partition_ticks")
    for r in rows:
        costs = [r[name] for name in components + ("charged_units",)]
        check(r["solved"] in (0, 1) and all(type(c) is int and c >= 0 for c in costs), "row schema")
        check(sum(costs[:-1]) == costs[-1] <= 24000, "row cap and meter accounting")
        check(r["inverse_scalar"] == 12 * r["inverse_queries"], "failed and successful inverse queries charged")
        check(r["root_scalar"] + r["inverse_scalar"] <= 3840, "search scalar cap")
        totals[r["arm"]].update({k: r[k] for k in components + ("charged_units", "solved")})
    expected = ((151704, 0, 700484, 24), (151848, 11808, 717812, 36))
    for a, result in zip(arms, expected):
        check(tuple(totals[a][k] for k in ("root_scalar", "inverse_scalar", "charged_units", "solved")) == result,
              f"arithmetic work/solve totals {a}")
    differences = []
    for p in pairs:
        seed_difference = 0
        for f in families:
            x, y = (by_id[a, f, p] for a in arms)
            outcome = {"X1": (1, 1), "X2": (0, 1), "X3": (1, 1), "X4": (0, 0)}[f]
            check((x["solved"], y["solved"]) == outcome, f"paired outcomes {f}/{p}")
            seed_difference += y["solved"] - x["solved"]
        differences.append(seed_difference)
    for f, count in zip(families, (0, 2736, 0, 9072)):
        check(sum(by_id[arms[1], f, p]["inverse_scalar"] for p in pairs) == count, f"inverse calls {f}")
    observed = sum(differences)
    permuted = product((-1, 1), repeat=len(differences))
    p_value = Fraction(sum(abs(sum(a * b for a, b in zip(signs, differences))) >= abs(observed)
                           for signs in permuted), 2 ** len(differences))
    check(p_value == Fraction(1, 2048) == arithmetic["statistics"]["raw_p"], "exact paired p")
    check(Fraction(observed, 48) == arithmetic["statistics"]["risk_difference"], "risk difference")
    check(arithmetic["gates"]["breadth"] is False and arithmetic["champion"] == "partition", "advancement gate")
    print("D021 replication 24/96 vs 0/96; arithmetic 24/48 vs 36/48; p=1/2048; only X2 improved; fallback rejected.")


if __name__ == "__main__":
    main()
