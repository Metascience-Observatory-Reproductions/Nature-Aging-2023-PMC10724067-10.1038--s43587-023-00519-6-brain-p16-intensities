"""Draw the source-data values on the published figures they belong to.

- Extended Data Fig. 2c (article PDF page 17): box plots of per-cell p16 intensity, one box per
  patient, on a broken log axis. The boxes, whiskers and axis are vector paths. For each box the
  script recomputes the 25th, 50th and 75th percentiles and the Tukey upper whisker (largest
  value <= Q3 + 1.5 IQR) from p16_intensities.csv and compares them with the drawn box, in page
  points along the axis. It also compares the percentage printed above each box with the share
  of the column's cells above 1,000.
- Fig. 3b (article PDF page 5): percentage of p16-positive cells per patient, one dot per
  patient (vector circles). The script computes each column's share of cells above 1,000 and
  pairs it with the plotted dots.

Axis calibration comes only from the figures' own tick marks and tick labels. Every cell of
p16_intensities.csv is reproduced by replay.py (compare.csv), so every value drawn here is red.

Reads sources/10.1038--s43587-023-00519-6.pdf (the article PDF from the PMC Open Access
bucket), p16_intensities.csv and compare.csv. Writes figure_comparison.csv and
overlays/figure_ED2c_overlay.png, overlays/figure_3b_overlay.png.
"""
import csv
import re
from pathlib import Path

import fitz  # PyMuPDF
import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

import fetch_sources

fetch_sources.fetch()   # downloads what this script reads into sources/, if it is not there

HERE = Path(__file__).resolve().parent
PDF = HERE / "sources" / "10.1038--s43587-023-00519-6.pdf"
OUT = HERE / "overlays"
ZOOM = 6                      # pixels per PDF point
RED = "#e8000b"
BOX_TOL_PT = 0.5              # box edges, medians, whiskers: agreement within 0.5 pt on the page
DOT_TOL = 0.05                # Fig. 3b: agreement within 0.05 percentage points


def load_columns():
    with open(HERE / "p16_intensities.csv", encoding="utf-8") as f:
        rd = csv.reader(f)
        names = next(rd)[1:]
        vals = {n: [] for n in names}
        for r in rd:
            for n, v in zip(names, r[1:]):
                if v != "":
                    vals[n].append(float(v))
    return {n: np.array(v) for n, v in vals.items()}


def reproduced_columns():
    """Columns whose every cell compare.csv shows as published == round(generated)."""
    with open(HERE / "compare.csv", encoding="utf-8") as f:
        rd = csv.reader(f)
        head = next(rd)
        idx = {h[:-len("_published")]: i for i, h in enumerate(head) if h.endswith("_published")}
        good = {n: True for n in idx}
        for r in rd:
            for n, i in idx.items():
                if r[i] != "" and float(r[i]) != round(float(r[i + 1])):
                    good[n] = False
    return {n for n, g in good.items() if g}


def spans(page):
    for b in page.get_text("dict")["blocks"]:
        for line in b.get("lines", []):
            for s in line["spans"]:
                yield s["text"], fitz.Rect(s["bbox"])


def crop_image(page, clip):
    pix = page.get_pixmap(matrix=fitz.Matrix(ZOOM, ZOOM), clip=clip)
    return np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, :3]


def save(img, clip, title, draw, path, legend):
    h, w = img.shape[:2]
    stacked = w > 2.2 * h              # a wide, short crop: the two panels one above the other
    if stacked:
        fig, axes = plt.subplots(2, 1, figsize=(w / 150, 2 * h / 150 + 1.6), dpi=150)
    else:
        fig, axes = plt.subplots(1, 2, figsize=(2 * w / 150 + 0.4, h / 150 + 1.3), dpi=150)
    fs = 1.6 if stacked else 1.0
    for ax in axes:
        ax.imshow(img)
        ax.set_xlim(0, w)
        ax.set_ylim(h, 0)
        ax.axis("off")
    axes[0].set_title("as published", fontsize=9 * fs)
    axes[1].set_title("with the source-data values drawn on top", fontsize=9 * fs)
    draw(axes[1], lambda x: (x - clip.x0) * ZOOM, lambda y: (y - clip.y0) * ZOOM)
    fig.legend(handles=legend, loc="lower center", ncol=1, fontsize=8 * fs, frameon=False)
    fig.suptitle(title, fontsize=10 * fs)
    fig.tight_layout(rect=(0, 0.05 if stacked else 0.1, 1, 0.97))
    fig.savefig(path, dpi=85 if stacked else 150)
    plt.close(fig)


def ed2c(doc, cols, good, rows):
    page = doc[16]
    # tick marks: short horizontal lines left of the y axis; tick labels: the numbers beside them
    ticks = []
    for d in page.get_drawings():
        r = d["rect"]
        if d["type"] == "s" and len(d["items"]) == 1 and r.y0 > 540 and abs(r.x0 - 141.18) < 0.5 \
                and abs(r.width - 5.24) < 0.2 and r.height < 0.01:
            ticks.append(r.y0)
    labels = {}
    for t, b in spans(page):
        if re.fullmatch(r"10+", t.strip()) and b.y0 > 540:
            y = min(ticks, key=lambda v: abs(v - (b.y0 + b.y1) / 2))
            labels[int(t)] = y
    # broken axis: 100-1000 below the break, 1000-100000 above it
    lo = (labels[100], labels[1000])
    hi = (labels[10000], labels[100000])

    def y_of(v):
        if v <= 1000:
            return lo[0] + (lo[1] - lo[0]) * (np.log10(v) - 2)
        return hi[0] + (hi[1] - hi[0]) * (np.log10(v) - 4)

    # boxes (filled rectangles) and whisker groups (5 strokes: whisker, cap, whisker, cap, median)
    boxes = sorted([d["rect"] for d in page.get_drawings() if d["type"] == "f" and d["rect"].y0 > 660
                    and d["rect"].y1 < 682 and 15 < d["rect"].width < 16], key=lambda r: r.x0)
    groups = sorted([d for d in page.get_drawings() if d["type"] == "s" and len(d["items"]) == 5
                     and d["rect"].y0 > 640], key=lambda d: d["rect"].x0)
    # percentages printed above the boxes, left to right
    pct_text = [t for t, b in spans(page) if t.strip().startswith("0.12%")][0]
    printed = [float(x) for x in re.findall(r"([\d.]+)%", pct_text)]
    share = {n: 100 * (v > 1000).mean() for n, v in cols.items()}
    order = [min(share, key=lambda n: abs(share[n] - p)) for p in printed]
    assert len(boxes) == len(groups) == len(printed) == 15 and len(set(order)) == 15

    stats = []
    n_agree = 0
    for k, (box, g, n) in enumerate(zip(boxes, groups, order)):
        v = cols[n]
        q1, med, q3 = np.percentile(v, [25, 50, 75])
        whisk = v[v <= q3 + 1.5 * (q3 - q1)].max()
        it = g["items"]
        pub = {"q1": box.y1, "median": it[4][1].y, "q3": box.y0, "whisker": it[0][1].y}
        fil = {"q1": y_of(q1), "median": y_of(med), "q3": y_of(q3), "whisker": y_of(whisk)}
        diffs = {key: fil[key] - pub[key] for key in pub}
        agree = all(abs(d) <= BOX_TOL_PT for d in diffs.values())
        n_agree += agree
        stats.append((box, n, q1, med, q3, whisk, diffs, printed[k], share[n]))
    worst = max(abs(d) for s in stats for d in s[6].values())
    n_pct = sum(abs(s[8] - s[7]) < 0.01 for s in stats)     # printed to 2 decimals (some cut, some rounded)
    n_round = sum(round(s[8], 2) == s[7] for s in stats)
    rows.append({"panel": "Extended Data Fig. 2c", "plotted": "15 boxes (Q1, median, Q3, upper whisker) "
                 "and 15 printed percentages", "file_values": f"{sum(len(v) for v in cols.values())} cells "
                 "in 15 columns", "agree": f"{n_agree} of 15 boxes; {n_pct} of 15 percentages",
                 "tolerance": f"{BOX_TOL_PT} pt on the page (largest difference {worst:.2f} pt); "
                 f"percentages within 0.01 ({n_round} rounded, {n_pct - n_round} cut to 2 decimals)", "reproduced_cells": sum(len(cols[n]) for n in good)})
    for box, n, q1, med, q3, whisk, diffs, p, s in stats:
        print(f"  ED Fig. 2c box {n}: file Q1/median/Q3/whisker {q1:.0f}/{med:.0f}/{q3:.0f}/{whisk:.0f}; "
              "offset from drawn box (pt) " + ", ".join(f"{k} {d:+.2f}" for k, d in diffs.items())
              + f"; printed {p:.2f}% vs file {s:.4f}%")

    clip = fitz.Rect(70, 538, 522, 708)
    img = crop_image(page, clip)

    def draw(ax, X, Y):
        for box, n, q1, med, q3, whisk, diffs, p, s in stats:
            c = RED if n in good else "#1f77b4"
            for v, lw in ((q1, 1.2), (med, 1.8), (q3, 1.2)):
                ax.plot([X(box.x0 - 2), X(box.x1 + 2)], [Y(y_of(v))] * 2, color=c, lw=lw)
            xm = (box.x0 + box.x1) / 2
            ax.plot([X(xm - 5), X(xm + 5)], [Y(y_of(whisk))] * 2, color=c, lw=1.2)

    legend = [matplotlib.lines.Line2D([], [], color=RED, lw=1.5,
                                      label="Q1, median, Q3 and Tukey upper whisker recomputed from "
                                            "the file (every cell reproduced by replay.py); "
                                            f"largest offset from the drawn line {worst:.2f} pt")]
    save(img, clip, f"Extended Data Fig. 2c: {n_agree} of 15 boxes and {n_pct} of 15 percentages equal the "
         f"file's (±{BOX_TOL_PT} pt; ±0.01%)", draw, OUT / "figure_ED2c_overlay.png", legend)


def fig3b(doc, cols, good, rows):
    page = doc[4]
    ticks, labels = [], {}
    for d in page.get_drawings():
        r = d["rect"]
        if d["type"] == "s" and len(d["items"]) == 1 and abs(r.x0 - 269.88) < 0.5 and r.height < 0.01 \
                and r.y0 < 170:
            ticks.append(r.y0)
    for t, b in spans(page):
        if re.fullmatch(r"0|5|10|15|20", t.strip()) and 255 < b.x0 < 266 and b.y1 < 172:
            labels[int(t)] = min(ticks, key=lambda v: abs(v - (b.y0 + b.y1) / 2))
    y0, y20 = labels[0], labels[20]
    pct = lambda y: (y - y0) / (y20 - y0) * 20  # noqa: E731
    y_of = lambda p: y0 + (y20 - y0) * p / 20   # noqa: E731
    dots = {}
    for d in page.get_drawings():
        r = d["rect"]
        if 271 < r.x0 < 388 and r.y1 < 171 and abs(r.width - 4.64) < 0.1 and [i[0] for i in d["items"]] == ["c"] * 4:
            dots[(round((r.x0 + r.x1) / 2, 2), round((r.y0 + r.y1) / 2, 2))] = r
    dots = sorted(dots)
    share = {n: 100 * (v > 1000).mean() for n, v in cols.items()}
    split = 330  # the two groups' columns sit left (non-COVID-19) and right (COVID-19) of x = 330
    pairs, unpaired = [], []
    for n, s in share.items():
        cand = [d for d in dots if (d[0] > split) == n.startswith("COVID")]
        best = min(cand, key=lambda d: abs(pct(d[1]) - s))
        (pairs if abs(pct(best[1]) - s) <= DOT_TOL else unpaired).append((n, s, best))
    used = {p[2] for p in pairs}
    worst = max(abs(pct(p[2][1]) - p[1]) for p in pairs)
    rows.append({"panel": "Fig. 3b", "plotted": f"{len(dots)} dots", "file_values": "15 percentages "
                 "(cells > 1,000 / all cells, per column)", "agree": f"{len(pairs)} of 15 file values have a dot; "
                 f"{len(dots) - len(used)} dots without a file value", "tolerance": f"±{DOT_TOL} percentage "
                 f"points (largest difference {worst:.3f})", "reproduced_cells": sum(len(cols[n]) for n in good)})
    for n, s, d in pairs:
        print(f"  Fig. 3b {n}: file {s:.4f}% , dot at {pct(d[1]):.4f}%")

    clip = fitz.Rect(250, 56, 492, 182)
    img = crop_image(page, clip)

    def draw(ax, X, Y):
        for n, s, d in pairs:
            ax.plot([X(d[0] - 4), X(d[0] + 4)], [Y(y_of(s))] * 2, color=RED, lw=1.4)

    legend = [matplotlib.lines.Line2D([], [], color=RED, lw=1.5,
                                      label="% of cells > 1,000 in each column of the Ext. Data Fig. 2c file; "
                                            f"largest |dot - file value| {worst:.3f} percentage points")]
    save(img, clip, f"Fig. 3b: {len(pairs)} of {len(dots)} plotted points equal a percentage computed from the "
         f"Ext. Data Fig. 2c source data (±{DOT_TOL})", draw, OUT / "figure_3b_overlay.png", legend)


def main():
    OUT.mkdir(exist_ok=True)
    doc = fitz.open(PDF)
    cols = load_columns()
    good = reproduced_columns()
    rows = []
    ed2c(doc, cols, good, rows)
    fig3b(doc, cols, good, rows)
    with open(HERE / "figure_comparison.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(f"{r['panel']}: {r['agree']} ({r['tolerance']})")


if __name__ == "__main__":
    main()
