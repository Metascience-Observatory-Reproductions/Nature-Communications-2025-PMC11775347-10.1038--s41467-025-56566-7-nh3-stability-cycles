"""Regenerate the Fig. 3e values of the Source Data file with Python's own random generator.

    random.seed(42)
    u = [random.random() for _ in range(100)]
    faradaic_efficiency = 23.7 + 1.8 * u          # random.uniform(23.7, 25.5), 100 draws
    nh3_yield[90:100]   = 93.0 + 4.0 * u[90:100]  # random.uniform(93, 97), draws 90-99

Reads fig3e_stability_cycles.csv (the published values), writes compare.csv and exits
non-zero unless every claimed cell equals the generated value rounded to the number of
decimals printed in the source. Rows 1-90 of the "NH3 yield rate" column are NOT claimed:
compare.csv shows, for them, the draw at the same row position, which they do not equal
(see README, "Not explained", and checks.py).
"""
import csv
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
YIELD = "NH3 yield rate (mg mgcat-1 h-1)"
FE = "Faradaic efficiency (%)"

rows = list(csv.DictReader(open(HERE / "fig3e_stability_cycles.csv", encoding="utf-8")))
assert len(rows) == 100

rng = random.Random(42)                      # random.seed(42)
u = np.array([rng.random() for _ in range(100)])
gen = {FE: 23.7 + 1.8 * u,                   # random.uniform(23.7, 25.5)
       YIELD: 93.0 + 4.0 * u}                # random.uniform(93, 97)
claimed = {FE: range(0, 100), YIELD: range(90, 100)}


def decimals(text):
    return len(text.split(".")[1]) if "." in text else 0


out, tally = [], {FE: [0, 0, {}], YIELD: [0, 0, {}]}
for i, r in enumerate(rows):
    rec = {"sheet row": r["sheet row"], "Cycle number": r["Cycle number"]}
    for col in (YIELD, FE):
        text = r[col]
        pub, g = float(text), float(gen[col][i])
        d = pub - g
        rec[f"{col}_published"] = text
        rec[f"{col}_generated"] = repr(g)
        rec[f"{col}_diff"] = "0" if d == 0 else f"{d:.2e}"
        if i in claimed[col]:
            # Excel drops trailing zeros, so a cell printed with 3-4 decimals can still be a
            # 5-decimal value; only a cell that misses at 5 decimals is judged at its own precision
            dec = 5 if abs(d) <= 0.5e-5 else decimals(text)
            ok = abs(d) <= 0.5 * 10.0 ** -dec
            tally[col][0] += ok
            tally[col][1] += 1
            tally[col][2][dec] = tally[col][2].get(dec, 0) + 1
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

ok_all = n_all = 0
for col, label in ((FE, "Faradaic efficiency, rows 1-100"), (YIELD, "NH3 yield rate, rows 91-100")):
    k, n, decs = tally[col]
    where = ", ".join(f"{c} equal at {d} decimals" for d, c in sorted(decs.items(), reverse=True))
    print(f"{label}: {k} of {n} cells reproduced ({where})")
    ok_all += k
    n_all += n
print(f"\n{ok_all} of {n_all} claimed cells reproduced.")
sys.exit(0 if ok_all == n_all else 1)
