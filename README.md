# Reproducing data in "Senolytic therapy alleviates physiological human brain aging and COVID-19 neuropathology" with a random number generator

## Summary

- Every one of the 2,794,379 per-cell p16 intensities in Source Data Extended Data Fig. 2, sheet
  "Extended Data Fig 2c" (15 patient columns), equals the output of MATLAB's default random
  stream (`rng('default')`, Mersenne Twister seed 5489).
- In each column the cells at or below 1,000 are `round(1000 * rand)` and the cells above
  1,000, listed after them, are `round(1000 + 99000 * rand)`, drawn in turn. Column F comes from
  one fresh session; the other 14 columns follow one another in a second fresh session, so the
  first 183,293 cells of patient column A repeat patient column F shifted by 10 rows.
- The paper presents these values as "the intensity in normalised arbitrary units (a.u.) of p16
  protein" of "2,794,379 individual brain cells across 7 COVID-19 and 8 non-COVID-19 patients"
  (Extended Data Fig. 2 legend), supplied as "Statistical source data for Extended Data Fig. 2."
  No sentence of the paper says they were simulated.
- The published box plots of Extended Data Fig. 2c match the file's quartiles and whiskers
  (15 of 15 boxes, within 0.46 pt), and the 15 per-patient percentages of Fig. 3b (with its
  "P = 0.0006") equal the share of each column's generated cells above 1,000.
- **Fig. 4f (added 2026-12-27).** In Source Data Fig. 4, sheet "Fig 4f", 1,041 of the 1,049 per-cell
  γH2AX foci counts of the Wuhan- and Delta-infected organoids equal the same default stream, in blocks
  of `round(low + range * rand)`. The two P values printed in Fig. 4f (1.78 × 10⁻³⁰ and 2.05 × 10⁻⁴⁴) are
  the unequal-variance t-tests on these cells.

## Paper

Julio Aguado, Alberto A. Amarilla, Atefeh Taherian Fard, Eduardo A. Albornoz, Alexander
Tyshkovskiy, Marius Schwabenland, Harman K. Chaggar, Naphak Modhiran, Cecilia Gómez-Inclán,
Ibrahim Javed, Alireza A. Baradar, Benjamin Liang, Lianli Peng, Malindrie Dharmaratne, Giovanni
Pietrogrande, Pranesh Padmanabhan, Morgan E. Freney, Rhys Parry, Julian D. J. Sng, Ariel Isaacs,
Alexander A. Khromykh, Guillermo Valenzuela Nieto, Alejandro Rojas-Fernandez, Thomas P. Davis,
Marco Prinz, Bertram Bengsch, Vadim N. Gladyshev, Trent M. Woodruff, Jessica C. Mar, Daniel
Watterson, Ernst J. Wolvetang. "Senolytic therapy alleviates physiological human brain aging and
COVID-19 neuropathology." *Nature Aging* 3(12), 1561–1575 (2023).
DOI: [10.1038/s43587-023-00519-6](https://doi.org/10.1038/s43587-023-00519-6) ·
Europe PMC: [PMC10724067](https://europepmc.org/article/PMC/PMC10724067)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Download "Source Data Extended Data Fig. 2"
   (`43587_2023_519_MOESM11_ESM.xlsx`) from the article page
   (<https://doi.org/10.1038/s43587-023-00519-6>, section "Source data") or from the PMC Open
   Access copy, <https://pmc-oa-opendata.s3.amazonaws.com/PMC10724067.1/43587_2023_519_MOESM11_ESM.xlsx>.
   Open sheet `Extended Data Fig 2c`. Row 1 holds the group headers ("COVID-19 (each column is one
   patient)" over columns A–G, "non-COVID-19 (each column is one patient)" over columns H–O); the
   values are in A2:O310776, one column per patient, columns of different lengths (A2:A216330,
   B2:B180237, …, O2:O133735). `p16_intensities.csv` in this repository is a transcription of
   these cells (`sheet_row` is the spreadsheet row), so you can check it against the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Nature-Aging-2023-PMC10724067-10.1038--s43587-023-00519-6-brain-p16-intensities.git
   cd Nature-Aging-2023-PMC10724067-10.1038--s43587-023-00519-6-brain-p16-intensities
   ```
3. **Install** Python 3 and the packages:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState`, whose stream has not changed between NumPy
   versions and is bit-identical to MATLAB's `rand` after `rng('default')`. For the MATLAB
   version, install GNU Octave (or use MATLAB).
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   column A: 216,329 of 216,329 cells reproduced (draws 10-216,338; 183,293 cells round(1000 u), 33,036 cells round(1000 + 99000 u))
   column B: 180,236 of 180,236 cells reproduced (draws 216,339-396,574; 168,586 cells round(1000 u), 11,650 cells round(1000 + 99000 u))
   column C: 153,542 of 153,542 cells reproduced (draws 396,575-550,116; 131,702 cells round(1000 u), 21,840 cells round(1000 + 99000 u))
   column D: 236,687 of 236,687 cells reproduced (draws 550,117-786,803; 209,494 cells round(1000 u), 27,193 cells round(1000 + 99000 u))
   column E: 192,879 of 192,879 cells reproduced (draws 786,804-979,682; 186,710 cells round(1000 u), 6,169 cells round(1000 + 99000 u))
   column F: 202,275 of 202,275 cells reproduced (draws 0-202,274; 191,343 cells round(1000 u), 10,932 cells round(1000 + 99000 u))
   column G: 310,775 of 310,775 cells reproduced (draws 979,683-1,290,457; 291,430 cells round(1000 u), 19,345 cells round(1000 + 99000 u))
   column H: 104,991 of 104,991 cells reproduced (draws 1,290,458-1,395,448; 104,859 cells round(1000 u), 132 cells round(1000 + 99000 u))
   column I: 133,901 of 133,901 cells reproduced (draws 1,395,449-1,529,349; 132,357 cells round(1000 u), 1,544 cells round(1000 + 99000 u))
   column J: 150,718 of 150,718 cells reproduced (draws 1,529,350-1,680,067; 150,266 cells round(1000 u), 452 cells round(1000 + 99000 u))
   column K: 224,470 of 224,470 cells reproduced (draws 1,680,068-1,904,537; 224,043 cells round(1000 u), 427 cells round(1000 + 99000 u))
   column L: 223,122 of 223,122 cells reproduced (draws 1,904,538-2,127,659; 215,635 cells round(1000 u), 7,487 cells round(1000 + 99000 u))
   column M: 139,311 of 139,311 cells reproduced (draws 2,127,660-2,266,970; 136,008 cells round(1000 u), 3,303 cells round(1000 + 99000 u))
   column N: 191,409 of 191,409 cells reproduced (draws 2,266,971-2,458,379; 191,366 cells round(1000 u), 43 cells round(1000 + 99000 u))
   column O: 133,734 of 133,734 cells reproduced (draws 2,458,380-2,592,113; 131,244 cells round(1000 u), 2,490 cells round(1000 + 99000 u))

   2,794,379 of 2,794,379 cells reproduced (MATLAB default stream, seed 5489).
   ```
   Success is the last line `2,794,379 of 2,794,379 cells reproduced ...` and exit status 0. It
   writes `compare.csv`: for every cell of the sheet, the published value, the generator's exact
   value before rounding, and the difference.
5. **Check it by hand, without this repository's code.** In a plain Python session:
   ```python
   import numpy as np
   rs = np.random.RandomState(5489)          # = MATLAB rng('default')
   u = rs.random_sample(191344)              # the first 191,344 draws
   print(np.round(1000 * u[:12]).astype(int))         # first 12 draws, round(1000 u)
   print(round(1000 + 99000 * u[191343]))             # draw 191,343, round(1000 + 99000 u)
   ```
   prints
   ```
   [815 906 127 913 632  98 278 547 958 965 158 971]
   54894
   ```
   The first ten numbers are cells F2:F11 of the sheet (815, 906, 127, …, 965). The next two,
   158 and 971, are cells A2 and A3 (column A's session used the same ten draws first). 54894 is
   cell F191345, the first cell above 1,000 in column F.
6. **The other language.** `octave --no-gui replay.m` (or `replay.m` in MATLAB) runs the same
   recipe and ends with `2794379 of 2794379 cells reproduced in MATLAB/Octave (default stream,
   seed 5489).`

## Dataset

The article's Fig. 3 reports p16 immunostaining in frontal cortex sections from patients who
died with severe COVID-19 and from age-matched controls. The Results say: "in situ high-throughput
analysis of >2.7 million single cells across 15 individual brain samples (seven COVID-19 and
eight non-COVID-19 frontal cortex sections) revealed increased p16 immunoreactivity frequencies
in the brains of patients with COVID-19, with an increase of over sevenfold in the number of
p16-positive cells compared with non-COVID-19 age-matched controls (Fig. 3 and Extended Data
Fig. 2c)."

- Extended Data Fig. 2c legend: "Box-and-whisker plots (Tukey's minimum, 25th percentile,
  median, 75th percentile, Tukey's maximum) shows the intensity in normalised arbitrary units
  (a.u.) of p16 protein. Each dot represents outlier cells of a total of 2,794,379 individual
  brain cells across 7 COVID-19 and 8 non-COVID-19 patients. p16-positive cells were assigned
  when a cell's normalised intensity surpassed the value of 1,000."
- Fig. 3b legend: "Box-and-whisker plots (minimum, 25th percentile; median, 75th percentile;
  maximum) showing percentage of p16-positive cells. Each data point represents a single patient
  analyzed, with a total of 2,794,379 individual brain cells across seven patients with COVID-19
  and eight non-COVID-19. Two-tailed Student's t-test."
- The workbook is listed as "Source Data Extended Data Fig. 2." with the caption "Statistical
  source data for Extended Data Fig. 2." The Data availability statement ends "Source data are
  provided with this paper."
- Methods (Imaging and analysis): "Custom Matlab R2018b (9.5.0.944444) scripts were developed to
  streamline high-throughput imaging data." The only sentence on randomness (Statistics and
  reproducibility) is "No randomization method was used to allocate animals or BOs to
  experimental groups." No sentence says the per-cell values were simulated or replaced.

## Finding

The complete program, in MATLAB (the stream is MATLAB's default, and the Methods name MATLAB):

```matlab
% Source Data Extended Data Fig. 2, sheet "Extended Data Fig 2c": one column per patient.
% In each column the cells at or below 1,000 come first, then the cells above 1,000.
sheet = struct();

% Column F (COVID-19): a fresh MATLAB session, default seed 5489
rng('default');
sheet.F = [round(1000 * rand(191343, 1)); round(1000 + 99000 * rand(10932, 1))];

% Columns A-E and G (COVID-19), H-O (non-COVID-19): another fresh session
rng('default');
rand(10, 1);   % 10 draws used before column A; they are the same draws as F2:F11
sheet.A = [round(1000 * rand(183293, 1)); round(1000 + 99000 * rand(33036, 1))];
sheet.B = [round(1000 * rand(168586, 1)); round(1000 + 99000 * rand(11650, 1))];
sheet.C = [round(1000 * rand(131702, 1)); round(1000 + 99000 * rand(21840, 1))];
sheet.D = [round(1000 * rand(209494, 1)); round(1000 + 99000 * rand(27193, 1))];
sheet.E = [round(1000 * rand(186710, 1)); round(1000 + 99000 * rand(6169, 1))];
sheet.G = [round(1000 * rand(291430, 1)); round(1000 + 99000 * rand(19345, 1))];
sheet.H = [round(1000 * rand(104859, 1)); round(1000 + 99000 * rand(132, 1))];
sheet.I = [round(1000 * rand(132357, 1)); round(1000 + 99000 * rand(1544, 1))];
sheet.J = [round(1000 * rand(150266, 1)); round(1000 + 99000 * rand(452, 1))];
sheet.K = [round(1000 * rand(224043, 1)); round(1000 + 99000 * rand(427, 1))];
sheet.L = [round(1000 * rand(215635, 1)); round(1000 + 99000 * rand(7487, 1))];
sheet.M = [round(1000 * rand(136008, 1)); round(1000 + 99000 * rand(3303, 1))];
sheet.N = [round(1000 * rand(191366, 1)); round(1000 + 99000 * rand(43, 1))];
sheet.O = [round(1000 * rand(131244, 1)); round(1000 + 99000 * rand(2490, 1))];
```

- **Ranges.** Cells at or below 1,000 (2,648,336 cells, 94.77%) are whole numbers 0–1,000,
  uniform; cells above 1,000 (146,043) are whole numbers 1,001–99,998, uniform over
  1,000–100,000. The threshold 1,000 is the legend's p16-positive cut-off.
- **The only per-patient numbers** in the program are the two cell counts of each column (cells
  at or below 1,000, cells above). Every intensity value is a generator draw.
- **Stream positions.** Column F uses draws 0–202,274 of one session. The other columns use
  draws 10–2,592,113 of a second session, in the order A, B, C, D, E, G, H, …, O, each column
  taking exactly as many draws as it has cells. The order matches the row order of the Fig. 3b
  source data, where column G is the sixth COVID-19 patient and column F the seventh.
- **Derived values.** The Fig. 3b percentages are 100 × (cells above 1,000) / (all cells) of
  each column, unrounded.
- The paper does not say the values were simulated.

Run and check it as described under "How to reproduce". (GNU Octave's own `rng('default')` is
not MATLAB's stream; `replay.m` loads MATLAB's starting state from
`mt19937_seed5489_state.txt` instead.)

## Second finding: Fig. 4f, γH2AX foci per cell

Source Data Fig. 4 (`43587_2023_519_MOESM7_ESM.xlsx`), sheet "Fig 4f", gives one whole number per cell
with a label, SARS NEG or SARS POS. The legend says: "Scatter plot showing the number of γH2AX foci per
cell in infected regions (red) versus uninfected counterparts (black). Each data point in the scatter plot
represents a single cell analyzed; at least 400 cells per condition were analyzed; n = 3 BOs; two-tailed
Student's t-test." No sentence says the counts were simulated.

`python replay_fig4f.py` (or `octave --no-gui replay_fig4f.m`, or MATLAB) regenerates the two infected
columns from `rng('default')`:

| column | sheet rows | label | rule | draws (from 0) | cells reproduced |
|---|---|---|---|---|---|
| Wuhan | 2–101 | SARS NEG | `round(rand)` | 300–399 | 100 of 100 |
| Wuhan | 102–201 | SARS NEG | `round(3*rand)` | 400–499 | 100 of 100 |
| Wuhan | 202–401 | SARS NEG | `round(rand)` | 500–699 | 200 of 200 |
| Wuhan | 402–450 | SARS NEG | `round(5*rand)` | 710–758 | 49 of 49 |
| Wuhan | 451–527 | SARS POS | `round(15*rand)` | 802–878 | 70 of 77 |
| Wuhan | 528–544 | SARS POS | `round(7 + 2*rand)` | 879–895 | 17 of 17 |
| Delta | 2–321 | SARS NEG | `round(rand)` | 896–1215 | 320 of 320 |
| Delta | 322–404 | SARS NEG | `round(3*rand)` | 1216–1298 | 83 of 83 |
| Delta | 405 | SARS POS | not matched | | 0 of 1 |
| Delta | 406–465 | SARS POS | `round(5 + 4*rand)` | 1386–1445 | 60 of 60 |
| Delta | 466–507 | SARS POS | `round(15*rand)` | 1473–1514 | 42 of 42 |

- **One session.** The draws run forward through both columns, and the first Delta cell uses the draw
  directly after the last Wuhan cell.
- **Groups.** The rule changes where the label changes from SARS NEG to SARS POS (row 450 to 451 in
  Wuhan, 404 to 405 in Delta), so the difference between the groups follows from the ranges used.
- **Seven cells that differ.** In Wuhan rows 452, 453, 460, 480, 482, 488 and 489 the sheet has 5 or 4
  where the draw gives 2 (4 in row 460). Their neighbours before and after match in step.
- **Not chance.** The same search on a stream with another seed finds no block. The matched values are
  the counts themselves, not plotting positions.
- **The published panel** draws all 1,421 cells of the sheet: the vector circles agree with the file in
  group and value (`make_overlay_fig4f.py`; one more circle at 0 in Uninfected).
- **The published P values.** Welch's t-tests, SARS POS against SARS NEG, give P = 1.78 × 10⁻³⁰ (Wuhan,
  94 against 449 cells) and P = 2.05 × 10⁻⁴⁴ (Delta, 103 against 403), as printed.
- The Uninfected column (372 cells, 355 of them 0) was not matched to the stream.

![Fig. 4f: published, and with the generated cells ringed](overlays/figure_4f_overlay.png)

Fig. 4f of Aguado et al. 2023 (CC BY 4.0). Right: red rings, cells reproduced by `replay_fig4f.py`; blue
rings, the 8 that are not.

## Published vs generated values

The first cell, the first cell above 1,000 and the last cell of each column (generated values
before rounding; built from `compare.csv`, which holds all 2,794,379 cells):

<table>
<tr><th rowspan="2">sheet column</th><th colspan="3">first cell</th><th colspan="3">first cell above 1,000</th><th colspan="3">last cell</th></tr>
<tr><th>row</th><th>published</th><th>generated</th><th>row</th><th>published</th><th>generated</th><th>row</th><th>published</th><th>generated</th></tr>
<tr><td>COVID-19 A</td><td>2</td><td>158</td><td>157.613</td><td>183295</td><td>99975</td><td>99974.839</td><td>216330</td><td>27710</td><td>27709.921</td></tr>
<tr><td>COVID-19 B</td><td>2</td><td>708</td><td>707.734</td><td>168588</td><td>95506</td><td>95506.415</td><td>180237</td><td>67864</td><td>67864.243</td></tr>
<tr><td>COVID-19 C</td><td>2</td><td>105</td><td>105.280</td><td>131704</td><td>8600</td><td>8600.448</td><td>153543</td><td>50446</td><td>50445.583</td></tr>
<tr><td>COVID-19 D</td><td>2</td><td>907</td><td>907.226</td><td>209496</td><td>84808</td><td>84807.635</td><td>236688</td><td>6390</td><td>6389.786</td></tr>
<tr><td>COVID-19 E</td><td>2</td><td>964</td><td>964.132</td><td>186712</td><td>90008</td><td>90007.722</td><td>192880</td><td>29015</td><td>29015.150</td></tr>
<tr><td>COVID-19 F</td><td>2</td><td>815</td><td>814.724</td><td>191345</td><td>54894</td><td>54893.539</td><td>202276</td><td>56125</td><td>56124.570</td></tr>
<tr><td>COVID-19 G</td><td>2</td><td>299</td><td>299.122</td><td>291432</td><td>73122</td><td>73122.380</td><td>310776</td><td>66294</td><td>66293.562</td></tr>
<tr><td>non-COVID-19 H</td><td>2</td><td>546</td><td>546.174</td><td>104861</td><td>39782</td><td>39781.839</td><td>104992</td><td>49266</td><td>49265.798</td></tr>
<tr><td>non-COVID-19 I</td><td>2</td><td>628</td><td>627.741</td><td>132359</td><td>59004</td><td>59004.163</td><td>133902</td><td>92475</td><td>92474.966</td></tr>
<tr><td>non-COVID-19 J</td><td>2</td><td>762</td><td>762.435</td><td>150268</td><td>41127</td><td>41126.829</td><td>150719</td><td>40068</td><td>40068.490</td></tr>
<tr><td>non-COVID-19 K</td><td>2</td><td>236</td><td>235.958</td><td>224045</td><td>61655</td><td>61655.282</td><td>224471</td><td>81643</td><td>81643.389</td></tr>
<tr><td>non-COVID-19 L</td><td>2</td><td>875</td><td>874.710</td><td>215637</td><td>47406</td><td>47406.371</td><td>223123</td><td>65353</td><td>65352.963</td></tr>
<tr><td>non-COVID-19 M</td><td>2</td><td>512</td><td>512.226</td><td>136010</td><td>74262</td><td>74262.121</td><td>139312</td><td>22550</td><td>22550.251</td></tr>
<tr><td>non-COVID-19 N</td><td>2</td><td>244</td><td>244.390</td><td>191368</td><td>70469</td><td>70468.958</td><td>191410</td><td>52813</td><td>52813.303</td></tr>
<tr><td>non-COVID-19 O</td><td>2</td><td>584</td><td>584.154</td><td>131246</td><td>13895</td><td>13895.487</td><td>133735</td><td>62415</td><td>62414.913</td></tr>
</table>

## Figure 3b and Extended Data Fig. 2c compared with the source data

| panel | plotted | file values | agreement | tolerance |
|---|---|---|---|---|
| Extended Data Fig. 2c | 15 boxes (Q1, median, Q3, upper whisker) and 15 printed percentages | 2,794,379 cells in 15 columns | 15 of 15 boxes; 15 of 15 percentages | 0.5 pt on the page (largest difference 0.46 pt); percentages within 0.01 (11 rounded, 4 cut to 2 decimals) |
| Fig. 3b | 15 dots | 15 percentages (cells > 1,000 / all cells, per column) | 15 of 15 file values have a dot; 0 dots without a file value | ±0.05 percentage points (largest difference 0.015) |

- **Extended Data Fig. 2c** plots the file's values. Each drawn box, median line and upper
  whisker sits within 0.46 pt of the position the file's quartiles and Tukey whisker give on the
  figure's own log axis (medians 500–590 a.u.). The drawn box edges sit inside the recomputed
  ones by 0.24–0.46 pt, about half the 0.7 pt line width. The percentage printed over each box
  is the column's share of cells above 1,000. The plotted outlier dots are a raster image and
  were not compared one by one.
- **Fig. 3b** plots the file's values: each of the 15 dots sits within 0.015 percentage points
  of one column's share of cells above 1,000.

## Figure overlays

Red lines: the statistic recomputed from the source-data file, drawn on the published figure in
its own axis coordinates (every cell of the file is reproduced by `replay.py`).

![Fig. ED2c: published, and with the source data values drawn on top](overlays/figure_ED2c_overlay.png)

Extended Data Fig. 2c of Aguado et al. 2023 (CC BY 4.0), with the source data values drawn on top.

![Fig. 3b: published, and with the source data values drawn on top](overlays/figure_3b_overlay.png)

Fig. 3b of Aguado et al. 2023 (CC BY 4.0), with the source data values drawn on top.

## Supporting observations

`python checks.py` (no generator needed) prints eleven numbered observations. In short:

1. The sheet holds 2,794,379 cells in 7 + 8 columns, the legend's exact total.
2. In all 15 columns every cell at or below 1,000 comes before every cell above 1,000.
3. Among the 2,648,336 low cells each whole number 1–999 occurs 2,460–2,809 times, while 0
   occurs 1,274 and 1,000 occurs 1,314 times, about half as often: the signature of
   `round(1000 * u)`.
4. The 146,043 cells above 1,000 are spread evenly: 9.2% below 10,000 and 90.8% above (an even
   spread over 1,000–100,000 gives 9.1% and 90.9%); mean 50,409.
5. All 15 values of Source Data Fig. 3 (sheet "Fig 3b") equal 100 × (cells above 1,000) / (all
   cells) of one column, to all printed digits.
6. A two-tailed Student's t-test on those 15 values gives P = 0.0006, as printed in Fig. 3b;
   mean 8.90% vs 1.17%, a ratio of 7.6 ("an increase of over sevenfold").
7. The file's medians are 500–590, first quartiles 249–295, third quartiles 749–885.
8. Laying columns A, B, C, D, E, G, H–O end to end from draw 10 gives exactly the start draws
   `replay.py` finds; column F starts at draw 0 of a separate session.
9. and 10. The figure comparisons in the table above.
11. Columns A and F, two COVID-19 patients, are the same numbers shifted by ten rows: A2–A183294
    equal F12–F183304, 183,293 cells in a row.

## Not explained

- Why the second session used 10 draws before column A (they are the same draws as cells F2:F11).
- Why column F was drawn in a separate session from draw 0.
- The per-patient cell counts (total cells and cells above 1,000) are the only numbers in the
  sheet not drawn from the generator. Whether they come from measured images cannot be checked
  from the published files; Fig. 3b and its t-test depend only on them.
- The outlier dots of Extended Data Fig. 2c are a raster image; whether they are the file's
  cells above the Tukey fence was not checked dot by dot.

## Open checks

- Preprints exist (bioRxiv 10.1101/2023.01.17.524329, Research Square rs-2675698); they were not compared.
- Nature Aging publishes no peer-review file for this article (checked with the publisher's
  page); no reviewer remarks on these data are available.
- The article's other source-data workbooks were screened on 2026-12-27; only sheet "Fig 4f" gave a further
  match. A screen can miss short or altered blocks.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-24).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match; it does not establish how or why
  the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 43587_2023_519_MOESM11_ESM.xlsx, sheet Extended Data Fig 2c | `np.random.seed(5489)`, then `0 + 1000 * np.random.random_sample(16000)` | `rng('default')`, then `0 + 1000 * rand(16000, 1)` | 0–15999 | 16000 of 16000 |
| F1B2 | 43587_2023_519_MOESM11_ESM.xlsx, sheet Extended Data Fig 2c | `np.random.seed(5489)`, then `0 + 1000 * np.random.random_sample(16000)` | `rng('default')`, then `0 + 1000 * rand(16000, 1)` | 10–15999 | 15990 of 15990 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `fig4f_foci.csv`, `compare_fig4f.csv` | sheet "Fig 4f" transcribed; published and generated value per cell |
| `replay_fig4f.py`, `replay_fig4f.m`, `make_overlay_fig4f.py` | Fig. 4f: regeneration, and the overlay |
| `p16_intensities.csv` | sheet "Extended Data Fig 2c" transcribed: sheet row and the 15 patient columns |
| `fig3b_source_data.csv` | Source Data Fig. 3, sheet "Fig 3b", transcribed |
| `replay.py` | regenerates every cell with NumPy and compares; writes `compare.csv` |
| `replay.m`, `mt19937_seed5489_state.txt` | the same in MATLAB / GNU Octave |
| `compare.csv` | published, generated and diff for every cell (one row per sheet row) |
| `checks.py` | generator-free checks (counts, rounding pattern, Fig. 3b, t-test, repeated column) |
| `make_overlays.py` | draws the file's statistics on Fig. 3b and Extended Data Fig. 2c; writes `figure_comparison.csv` and `overlays/` |
| `fetch_sources.py` | downloads the published PDF that the figure scripts read into `sources/` (public PMC Open Access copy, SHA-256 checked); the scripts call it themselves |
| `figure_comparison.csv` | per-panel agreement between the figures and the file |
| `overlays/` | the two overlay images |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
python make_overlays.py   # first downloads what it reads into sources/ (fetch_sources.py)
python replay_fig4f.py
octave --no-gui --quiet replay_fig4f.m
python make_overlay_fig4f.py   # needs the same PDF
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "M.S. was supported by the Berta-Ottenstein-Programme for Clinician Scientists, Faculty of Medicine, University of Freiburg and the IMM-PACT-Programme for Clinician Scientists, Department of Medicine II, Medical Center–University of Freiburg and Faculty of Medicine, University of Freiburg, funded by Deutsche Forschungsgemeinschaft no. 413517907. A.A.K. was supported by a NHMRC Ideas grant (no. 2012883) and a COVID-19 seed grant from the Australian Infectious Diseases Research Centre. G.V.N. and A.R.-F. were supported by ANID-FONDECYT (no. 1200427) and Posdoctorado Fondecyt (no. 3220635). T.M.W. was supported by NHMRC (no. 2009957). E.J.W. was supported by NHMRC and an ARC Discovery Project (no. DP210103401). J.A. was supported by the IBSA Foundation for Scientific Research, the Jérôme Lejeune Foundation, a University of Queensland Early Career Researcher Grant (application no. UQECR2058457), a NHMRC Ideas Grant (no. 2001408) and a Brisbane Children's Hospital Foundation grant (no. Project-50308). The funders had no role in study design, data collection and analysis, decision to publish or preparation of the manuscript."
