"""Mark the generated cells on the published Fig. 4f (article PDF page 7, vector circles).

Every plotted circle is read from the PDF, its value found from the panel's own y-axis labels, and
the circles are counted per group and value and compared with the source-data file. Below the
published panel, a grey copy has a red ring on every circle whose value is reproduced by
replay_fig4f.py and a blue ring on the 8 that are not (circles of equal value and group are
interchangeable, so the rings show how many, not which). Needs sources/10.1038--s43587-023-00519-6.pdf.
"""
import collections
import csv
from pathlib import Path

import fitz
import numpy as np
from PIL import Image, ImageDraw

import fetch_sources

fetch_sources.fetch()   # downloads what this script reads into sources/, if it is not there

HERE = Path(__file__).resolve().parent
CLIP = fitz.Rect(205, 444, 325, 600)
Z = 9
page = fitz.open(HERE / "sources" / "10.1038--s43587-023-00519-6.pdf")[6]
ticks = {int(w[4]): (w[1] + w[3]) / 2 for w in page.get_text("words")
         if w[4] in ("0", "5", "10", "15", "20") and 218 < w[0] < 226 and 478 < w[1] < 575}
slope, icpt = np.polyfit([ticks[k] for k in sorted(ticks)], sorted(ticks), 1)
dots = []
for d in page.get_drawings():
    r, f = d["rect"], d.get("fill")
    if f and 1.9 < r.width < 2.3 and 1.9 < r.height < 2.3 and 228 < r.x0 < 320 and 484 < r.y0 < 575:
        c = fitz.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
        colour = "SARS POS" if f[0] > 0.8 else "SARS NEG"
        dots.append([c, colour, slope * c.y + icpt])
zero = np.median([d[2] for d in dots if d[2] < 0.6 and d[1] == "SARS NEG" and d[0].x < 255])
for d in dots:                       # labels are centred a fraction of a unit off their ticks
    d[2] -= zero
print("largest distance of a circle from a whole number:", round(max(abs(d[2] - round(d[2])) for d in dots), 3))
xs = np.sort([d[0].x for d in dots])
gaps = np.argsort(np.diff(xs))[-2:]
cuts = sorted((xs[g] + xs[g + 1]) / 2 for g in gaps)
name = lambda x: ("Uninfected", "Wuhan", "Delta")[int(np.searchsorted(cuts, x))]
plotted = collections.defaultdict(list)
for c, colour, v in dots:
    plotted[name(c.x), colour, round(v)].append(c)
filed = collections.Counter()
with open(HERE / "fig4f_foci.csv") as f:
    for r in csv.DictReader(f):
        for c in ("Wuhan", "Delta", "Uninfected"):
            if r[c] != "":
                filed[c, r[c + "_group"], int(r[c])] += 1
same = sum(min(len(plotted[k]), filed[k]) for k in filed)
print(f"{len(dots)} circles in the panel, {sum(filed.values())} cells in the file; {same} agree in group and value")
print("differences:", {k: (len(plotted[k]), filed[k]) for k in set(plotted) | set(filed) if len(plotted[k]) != filed[k]})
miss = collections.Counter()
with open(HERE / "compare_fig4f.csv") as f:
    for r in csv.DictReader(f):
        if r["match"] == "0":
            miss[r["column"], r["group"], int(r["published"])] += 1
pix = page.get_pixmap(matrix=fitz.Matrix(Z, Z), clip=CLIP)
top = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
grey = Image.blend(top.convert("L").convert("RGB"), Image.new("RGB", top.size, "white"), 0.6)
dr = ImageDraw.Draw(grey)
for k, cs in plotted.items():
    if k[0] == "Uninfected":
        continue
    for i, c in enumerate(sorted(cs, key=lambda c: c.x)):
        x, y, r = (c.x - CLIP.x0) * Z, (c.y - CLIP.y0) * Z, 1.15 * Z
        blue = i < miss[k]
        dr.ellipse((x - r, y - r, x + r, y + r), outline="#0057e8" if blue else "#e8000b", width=5 if blue else 3)
out = Image.new("RGB", (top.width * 2 + 60, top.height), "white")
out.paste(top, (0, 0))
out.paste(grey, (top.width + 60, 0))
out.save(HERE / "overlays" / "figure_4f_overlay.png", optimize=True)
print(out.size)
