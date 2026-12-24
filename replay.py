"""Regenerate every per-cell p16 intensity in Source Data Extended Data Fig. 2, sheet
"Extended Data Fig 2c" (all 15 patient columns, 2,794,379 cells), from MATLAB's default
random stream (Mersenne Twister, seed 5489), and compare each cell with the published value.

NumPy's legacy RandomState(5489).random_sample() gives the same doubles as MATLAB's rand after
rng('default'). Each column is:
    round(1000 * rand(n_low, 1))            the cells at or below 1,000, listed first
    round(1000 + 99000 * rand(n_high, 1))   the cells above 1,000, listed after them
Column F is drawn by a fresh stream from its first draw. The other 14 columns are drawn by a
second fresh stream that first uses 10 draws, then A, B, C, D, E, G, H, ..., O one after the other.

Reads p16_intensities.csv (the sheet transcribed), writes compare.csv (published, generated,
diff for every cell), and exits non-zero on any mismatch.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SEED = 5489
LOW_SCALE = 1000            # cells <= 1,000: round(1000 * u)
HIGH_BASE = 1000            # cells  > 1,000: round(1000 + 99000 * u)
HIGH_SCALE = 99000

# (column, cells at or below 1,000, cells above 1,000), in the order the draws are made
RUN_1 = [("F", 191343, 10932)]
RUN_2_SKIP = 10
RUN_2 = [("A", 183293, 33036), ("B", 168586, 11650), ("C", 131702, 21840), ("D", 209494, 27193),
         ("E", 186710, 6169), ("G", 291430, 19345), ("H", 104859, 132), ("I", 132357, 1544),
         ("J", 150266, 452), ("K", 224043, 427), ("L", 215635, 7487), ("M", 136008, 3303),
         ("N", 191366, 43), ("O", 131244, 2490)]


def draw_columns(columns, skip):
    """Fresh stream: skip draws, then each column's low and high draws in turn."""
    rs = np.random.RandomState(SEED)
    rs.random_sample(skip)
    pos = skip
    out = {}
    for name, n_low, n_high in columns:
        low = LOW_SCALE * rs.random_sample(n_low)
        high = HIGH_BASE + HIGH_SCALE * rs.random_sample(n_high)
        out[name] = (np.concatenate([low, high]), pos, n_low)
        pos += n_low + n_high
    return out


gen = {}
gen.update(draw_columns(RUN_1, 0))
gen.update(draw_columns(RUN_2, RUN_2_SKIP))

# --- the published sheet ----------------------------------------------------------------
with open(HERE / "p16_intensities.csv", encoding="utf-8") as f:
    rd = csv.reader(f)
    header = next(rd)
    rows = list(rd)
names = header[1:]                     # COVID-19_A ... non-COVID-19_O
letters = [n.split("_")[-1] for n in names]
pub = {L: [] for L in letters}
for r in rows:
    for L, v in zip(letters, r[1:]):
        if v != "":
            pub[L].append(v)

ok_total = n_total = 0
results = {}
for L in letters:
    g, pos, n_low = gen[L]
    p = pub[L]
    published = np.array([float(v) for v in p])
    n_ok = 0
    if len(published) == len(g):
        n_ok = int((published == np.round(g)).sum())   # printed as whole numbers
    results[L] = (p, g)
    ok_total += n_ok
    n_total += len(published)
    print(f"column {L}: {n_ok:,} of {len(published):,} cells reproduced "
          f"(draws {pos:,}-{pos + len(g) - 1:,}; {n_low:,} cells round(1000 u), "
          f"{len(g) - n_low:,} cells round(1000 + 99000 u))")

# --- compare.csv: one row per sheet row, published / generated / diff per column ----------
with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["sheet_row"] + [f"{n}_{k}" for n in names for k in ("published", "generated", "diff")])
    for i, r in enumerate(rows):
        out = [r[0]]
        for L in letters:
            p, g = results[L]
            if i < len(p):
                d = float(p[i]) - float(g[i])
                out += [p[i], repr(float(g[i])), "0" if d == 0 else f"{d:.2e}"]
            else:
                out += ["", "", ""]
        w.writerow(out)

print(f"\n{ok_total:,} of {n_total:,} cells reproduced (MATLAB default stream, seed 5489).")
sys.exit(0 if ok_total == n_total else 1)
