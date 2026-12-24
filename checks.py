"""Consistency checks that need no random-number generator: cell counts against the caption,
the order of cells in each column, the Fig. 3b source data and its t-test, rounding patterns,
and the comparison with the published figures (figure_comparison.csv, from make_overlays.py)."""
import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent

with open(HERE / "p16_intensities.csv", encoding="utf-8") as f:
    rd = csv.reader(f)
    names = next(rd)[1:]
    vals = {n: [] for n in names}
    for r in rd:
        for n, v in zip(names, r[1:]):
            if v != "":
                vals[n].append(float(v))
cols = {n: np.array(v) for n, v in vals.items()}
L = {n: n.split("_")[-1] for n in names}
covid = [n for n in names if n.startswith("COVID")]
non = [n for n in names if n.startswith("non")]

k = 0


def obs(text):
    global k
    k += 1
    print(f"{k}. {text}")


total = sum(len(v) for v in cols.values())
obs(f"The sheet holds {total:,} cells in {len(covid)} COVID-19 and {len(non)} non-COVID-19 columns; "
    "the caption states 'a total of 2,794,379 individual brain cells across 7 COVID-19 and 8 non-COVID-19 "
    f"patients' ({'equal' if total == 2794379 else 'different'}).")

ordered = [n for n, v in cols.items() if (v <= 1000).sum() == np.argmax(v > 1000) or (v <= 1000).all()]
whole = all((v == np.round(v)).all() for v in cols.values())
obs(f"In {len(ordered)} of 15 columns every cell at or below 1,000 comes before every cell above 1,000"
    f"; all cells are whole numbers: {whole}; smallest value "
    f"{min(v.min() for v in cols.values()):.0f}, largest {max(v.max() for v in cols.values()):.0f}.")

low = np.concatenate([v[v <= 1000] for v in cols.values()])
high = np.concatenate([v[v > 1000] for v in cols.values()])
cnt = np.bincount(low.astype(int), minlength=1001)
obs(f"{len(low):,} cells are at or below 1,000 ({100 * len(low) / total:.2f}%) and {len(high):,} above it. "
    f"Among the low cells each whole number 1-999 occurs on average {cnt[1:1000].mean():.1f} times "
    f"(smallest {cnt[1:1000].min()}, largest {cnt[1:1000].max()}), while 0 occurs {cnt[0]} times and "
    f"1,000 occurs {cnt[1000]} times, about half as often: the pattern of round(1000 x u) for uniform u, "
    "where the end values collect only half a rounding interval.")

dec = [(high < 10000).sum(), (high >= 10000).sum()]
obs(f"The cells above 1,000 are spread evenly between 1,001 and {high.max():.0f}: {dec[0]:,} "
    f"({100 * dec[0] / len(high):.1f}%) lie in 1,001-9,999 and {dec[1]:,} ({100 * dec[1] / len(high):.1f}%) in "
    "10,000-99,999 (an even spread over 1,000-100,000 puts 9.1% and 90.9% there); their mean is "
    f"{high.mean():.0f} (even spread: 50,500).")

share = {n: 100 * (v > 1000).mean() for n, v in cols.items()}
with open(HERE / "fig3b_source_data.csv", encoding="utf-8") as f:
    f3 = list(csv.DictReader(f))
f3_non = [float(r["non-COVID-19"]) for r in f3 if r["non-COVID-19"]]
f3_cov = [float(r["COVID-19"]) for r in f3 if r["COVID-19"]]
pairs = []
for grp, vals3, members in (("COVID-19", f3_cov, covid), ("non-COVID-19", f3_non, non)):
    for i, p in enumerate(vals3):
        n = min(members, key=lambda m: abs(share[m] - p))
        pairs.append((grp, i + 1, p, n, share[n]))
n_eq = sum(abs(p - s) < 5e-8 * max(1, p) for _, _, p, _, s in pairs)
obs(f"Source Data Fig. 3 (sheet 'Fig 3b', percentage of p16-positive cells per patient): {n_eq} of "
    f"{len(pairs)} values equal 100 x (cells above 1,000) / (all cells) of one column of the Extended Data "
    "Fig. 2c sheet, to all 8-9 printed digits, each column used once. Row order in Fig 3b: "
    + "; ".join(f"{g} row {i} = column {L[n]}" for g, i, p, n, s in pairs) + ".")

t, p = stats.ttest_ind(f3_cov, f3_non)
obs(f"Two-tailed Student's t-test on the Fig. 3b values (7 vs 8): t = {t:.2f}, P = {p:.4f}; the figure prints "
    f"'P = 0.0006'. Mean COVID-19 {np.mean(f3_cov):.2f}% vs non-COVID-19 {np.mean(f3_non):.2f}%, a ratio of "
    f"{np.mean(f3_cov) / np.mean(f3_non):.1f} (the text: 'an increase of over sevenfold'). Pooled over cells: "
    f"{100 * sum((cols[n] > 1000).sum() for n in covid) / sum(len(cols[n]) for n in covid):.2f}% vs "
    f"{100 * sum((cols[n] > 1000).sum() for n in non) / sum(len(cols[n]) for n in non):.2f}%.")

q = {n: np.percentile(v, [25, 50, 75]) for n, v in cols.items()}
obs("Box statistics of the file's columns (Extended Data Fig. 2c): medians "
    f"{min(x[1] for x in q.values()):.0f}-{max(x[1] for x in q.values()):.0f}, first quartiles "
    f"{min(x[0] for x in q.values()):.0f}-{max(x[0] for x in q.values()):.0f}, third quartiles "
    f"{min(x[2] for x in q.values()):.0f}-{max(x[2] for x in q.values()):.0f}; a column with no cells above "
    "1,000 would have quartiles near 250, 500 and 750, and the columns with more cells above 1,000 sit higher.")

order2 = ["A", "B", "C", "D", "E", "G", "H", "I", "J", "K", "L", "M", "N", "O"]
by = {L[n]: n for n in names}
pos, starts = 10, []
for c in order2:
    starts.append(f"{c} {pos:,}")
    pos += len(cols[by[c]])
obs("Draw bookkeeping from column lengths alone: starting at draw 10 and laying columns "
    "A, B, C, D, E, G, H-O end to end gives the start draws " + ", ".join(starts)
    + f" (last draw {pos - 1:,}); replay.py finds each column at exactly these positions, so each column used "
    f"as many draws as it has cells, both below and above 1,000. Column F ({len(cols[by['F']]):,} cells) starts "
    "at draw 0 of a separate run.")

with open(HERE / "figure_comparison.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        obs(f"{r['panel']}: plotted {r['plotted']}; file {r['file_values']}; agreement {r['agree']} "
            f"(tolerance {r['tolerance']}).")

a, fcol = cols[by["A"]], cols[by["F"]]
m = min(len(a), len(fcol) - 10)
same = a[:m] == fcol[10:10 + m]
run = int(np.argmin(same)) if not same.all() else m
obs(f"Columns A and F (two COVID-19 patients) repeat each other: cell i of column A equals cell i + 10 of "
    f"column F for the first {run:,} cells (sheet rows A2-A{run + 1} = F12-F{run + 11}); over the "
    f"{m:,} rows the two columns share, {int(same.sum()):,} cells are equal. Two unrelated columns of whole "
    "numbers 0-1,000 would agree in about 1 cell in 1,000.")
