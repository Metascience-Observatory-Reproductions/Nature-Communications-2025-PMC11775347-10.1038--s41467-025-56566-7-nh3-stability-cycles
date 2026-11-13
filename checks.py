"""Consistency checks on the Fig. 3e columns that need no generator output beyond the seed-42 stream
(numpy + scipy). Run: python checks.py. Every number quoted in README.md comes from here."""
import csv
import random
from collections import Counter
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "fig3e_stability_cycles.csv", encoding="utf-8")))
YIELD = "NH3 yield rate (mg mgcat-1 h-1)"
FE = "Faradaic efficiency (%)"
CD = "Current density (mA cm-2)"
col = {c: np.array([float(r[c]) for r in rows]) for c in (YIELD, FE, CD)}
n = len(rows)

rng = random.Random(42)
u = np.array([rng.random() for _ in range(5000)])
g_fe = 23.7 + 1.8 * u[:100]
g_y = 93.0 + 4.0 * u[:100]
x = np.arange(1, n + 1)

print("1. Ranges (random.uniform(23.7, 25.5) and uniform(93, 97) would stay inside these)")
for c, lo, hi in ((FE, 23.7, 25.5), (YIELD, 93.0, 97.0)):
    a = col[c]
    print(f"   {c}: min {a.min()}, max {a.max()}, inside [{lo}, {hi}): {bool(((a >= lo) & (a < hi)).all())}; "
          f"mean {a.mean():.3f}, SD {a.std(ddof=1):.3f} (uniform: mean {(lo + hi) / 2}, SD {(hi - lo) / 12 ** .5:.3f})")
a = col[CD]
print(f"   {CD}: min {a.min()}, max {a.max()}, mean {a.mean():.2f}, SD {a.std(ddof=1):.2f}")

print("2. FE-labelled column against the generator at its printed precision")
d = col[FE] - g_fe
print(f"   {int((abs(d) <= 0.5e-5).sum())} of 100 within 5e-6 (five decimals); the others: "
      + ", ".join(f"row {i + 1} printed {rows[i][FE]} vs generated {g_fe[i]:.6f}" for i in np.where(abs(d) > 0.5e-5)[0]))

print("3. NH3-yield-labelled column against the same stream")
exact = [(i, int(np.argmin(abs(g_y - col[YIELD][i])))) for i in range(n) if abs(g_y - col[YIELD][i]).min() <= 0.5e-5]
head = [(i, j) for i, j in exact if i < 90]
print(f"   rows 91-100 equal draws 90-99: {sum(1 for i, j in exact if i >= 90 and i == j)} of 10")
print(f"   rows 1-90: {len(head)} equal a draw at another position < 100 (same row: {sum(1 for i, j in head if i == j)}); "
      f"{len(set(j for _, j in head))} distinct draws")
print("   (row, draw) pairs, 1-based rows / 0-based draw positions: " + ", ".join(f"({i + 1},{j})" for i, j in head))
rest = [i for i in range(90) if i not in {i for i, _ in head}]
print(f"   the other {len(rest)} of rows 1-90 equal no draw 0-99, and none in draws 0-4999 beyond chance "
      f"({sum(1 for i in rest if (abs(93 + 4 * u - col[YIELD][i]) <= 0.5e-5).any())} hit a later draw by chance)")
near = [min(abs(g_y - col[YIELD][i])) for i in rest]
print(f"   median distance of those rows to the nearest draw 0-99: {np.median(near):.4f}")
vals = Counter(col[YIELD])
print("   repeated values in the column: " + ", ".join(f"{k} x{v}" for k, v in vals.items() if v > 1))
print("   rows within 0.02 of draw 36 (96.31762): "
      + ", ".join(f"{i + 1}:{col[YIELD][i]}" for i in range(90) if abs(col[YIELD][i] - g_y[36]) < 0.02))
print("   rows within 0.03 of draw 41 (93.1833):  "
      + ", ".join(f"{i + 1}:{col[YIELD][i]}" for i in range(90) if abs(col[YIELD][i] - g_y[41]) < 0.03))

print("4. Current density column against the seed-42 stream")
best = max((abs(np.corrcoef(u[o:o + 100], col[CD])[0, 1]), o) for o in range(0, 5000 - 100))
print(f"   largest |correlation| with any 100-draw window of the first 5000 draws: {best[0]:.2f} (draws {best[1]}-{best[1] + 99}); "
      "no affine match. The rngdetect screen of this column (screen/) found no generator and seed.")

print("5. The paper: 'no significant decline in catalytic activity after one hundred cycles' (Results)")
for c in (YIELD, FE, CD):
    r = stats.linregress(x, col[c])
    print(f"   {c}: slope {r.slope:.4f} per cycle, p = {r.pvalue:.3f}; lag-1 autocorrelation {np.corrcoef(col[c][:-1], col[c][1:])[0, 1]:.2f}")
print(f"   first 10 vs last 10 cycles, mean {YIELD}: {col[YIELD][:10].mean():.2f} vs {col[YIELD][-10:].mean():.2f}; "
      f"{FE}: {col[FE][:10].mean():.2f} vs {col[FE][-10:].mean():.2f}")

print("6. Column labels against Fig. 3 of the paper")
print(f"   Fig. 3e axes (PDF p. 5): NH3 yield rate, left axis, red points at about 24-25 mg mgcat-1 h-1; "
      f"Faradaic efficiency, right axis, blue points at about 95 %.")
print(f"   Source Data sheet 'Fig. 3', same cycles: column labelled '{FE}' has mean {col[FE].mean():.2f}; "
      f"column labelled '{YIELD}' has mean {col[YIELD].mean():.2f}.")
print("   Fig. 3b/c cells in the same sheet at -0.5 V with field: NH3 yield 24.64589 (K5), FE 97.60222 (Q5); "
      "text: 'NH3 yield rate from 5.95 ... to 24.69 mg mgcat-1 h-1, while FE improved from 80 % to 97 %'.")
print("   So the generated column labelled 'Faradaic efficiency' sits at the value Fig. 3b gives for NH3 yield, "
      "and the column labelled 'NH3 yield rate' at the value Fig. 3c gives for FE: the two labels look swapped in the sheet.")
