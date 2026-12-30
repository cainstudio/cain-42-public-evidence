"""Reads the data. Every series belongs to one half by the hash of set and name: 'open' for development, 'locked' for an exam. The locked half is counted, never returned, unless asked for by name."""
import hashlib, io, zipfile
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent / "data"
SETS = {"tourism_monthly": (12, 12), "hospital": (12, 12), "fred_md": (12, 12), "cif_2016": (12, 6), "nn5_weekly": (52, 8), "traffic_weekly": (52, 8), "electricity_weekly": (52, 8)}     # season, horizon
def half(s, n): return "open" if hashlib.sha256(f"d109|{s}|{n}".encode()).digest()[0] % 2 == 0 else "locked"
def load(s, which="open"):
    z = zipfile.ZipFile(H / f"{s}.zip"); n = [x for x in z.namelist() if x.endswith(".tsf")]; assert len(n) == 1 and z.getinfo(n[0]).file_size < 50_000_000
    out, other, on = {}, 0, False
    for l in io.TextIOWrapper(z.open(n[0]), encoding="cp1252"):
        l = l.strip()
        if on and l:
            p = l.split(":"); name = p[0]
            if half(s, name) != which: other += 1; continue
            v = np.array([np.nan if x.strip() in ("?", "") else float(x) for x in p[-1].split(",")])
            if not np.isnan(v).any(): out[name] = v
        if l.lower() == "@data": on = True
    return out, other
