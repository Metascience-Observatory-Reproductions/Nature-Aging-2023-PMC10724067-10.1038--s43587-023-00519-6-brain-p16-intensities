"""Regenerate the per-cell gamma-H2AX foci counts of the infected organoids in Source Data Fig. 4,
sheet "Fig 4f" (columns Wuhan and Delta, 1,049 cells), from MATLAB's default random stream
(Mersenne Twister, seed 5489), and compare each cell with the published value.

NumPy's legacy RandomState(5489).random_sample() gives the same doubles as MATLAB's rand after
rng('default'). Every block is round(low + range * rand(n, 1)). Both columns come from one
stream: the first Delta cell uses the draw after the last Wuhan cell. Draws between some blocks
match no cell of the sheet. The Uninfected column (372 cells, 355 of them 0) was not matched.

Reads fig4f_foci.csv (the sheet transcribed), writes compare_fig4f.csv, recomputes the two
P values printed in Fig. 4f, and exits non-zero unless 1,041 of the 1,049 cells are reproduced.
"""
import csv
import sys
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
SEED = 5489
EXPECTED = 1041
# column, first sheet row, last sheet row, first draw (from 0), low, range
BLOCKS = [("Wuhan", 2, 101, 300, 0, 1), ("Wuhan", 102, 201, 400, 0, 3), ("Wuhan", 202, 401, 500, 0, 1),
          ("Wuhan", 402, 450, 710, 0, 5), ("Wuhan", 451, 527, 802, 0, 15), ("Wuhan", 528, 544, 879, 7, 2),
          ("Delta", 2, 321, 896, 0, 1), ("Delta", 322, 404, 1216, 0, 3),
          ("Delta", 406, 465, 1386, 5, 4), ("Delta", 466, 507, 1473, 0, 15)]

with open(HERE / "fig4f_foci.csv", encoding="utf-8") as f:
    rows = {int(r["sheet_row"]): r for r in csv.DictReader(f)}
u = np.random.RandomState(SEED).random_sample(1515)
gen = {(c, r): low + rng * u[d + r - a] for c, a, b, d, low, rng in BLOCKS for r in range(a, b + 1)}

ok = n = 0
with open(HERE / "compare_fig4f.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["column", "sheet_row", "group", "published", "generated", "match"])
    for c in ("Wuhan", "Delta"):
        for r, rec in rows.items():
            if rec[c] == "":
                continue
            g = gen.get((c, r))
            m = g is not None and round(float(g)) == int(rec[c])
            n += 1
            ok += m
            w.writerow([c, r, rec[c + "_group"], rec[c], "" if g is None else f"{g:.6f}", int(m)])
for c, a, b, d, low, rng in BLOCKS:
    k = sum(round(float(gen[c, r])) == int(rows[r][c]) for r in range(a, b + 1))
    print(f"{c} rows {a}-{b}: {k} of {b - a + 1} cells reproduced (draws {d}-{d + b - a}, round({low} + {rng} u))")
for c, printed in (("Wuhan", "1.78e-30"), ("Delta", "2.05e-44")):
    v = {g: [int(r[c]) for r in rows.values() if r[c + "_group"] == g] for g in ("SARS NEG", "SARS POS")}
    p = stats.ttest_ind(v["SARS POS"], v["SARS NEG"], equal_var=False).pvalue
    print(f"{c}: SARS POS (n = {len(v['SARS POS'])}) against SARS NEG (n = {len(v['SARS NEG'])}), "
          f"unequal-variance t-test P = {p:.2e}; Fig. 4f prints {printed}")
print(f"\n{ok:,} of {n:,} cells reproduced (MATLAB default stream, seed {SEED}).")
sys.exit(ok != EXPECTED)
