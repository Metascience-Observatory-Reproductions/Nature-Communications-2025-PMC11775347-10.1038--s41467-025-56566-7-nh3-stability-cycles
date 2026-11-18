# Reproducing data in "Ferromagnetic Fe-TiO2 spin catalysts for enhanced ammonia electrosynthesis" with a random number generator

**Summary**

- 110 cells of the Source Data sheet `Fig. 3` (panel 3e, the 100-cycle stability test) equal the output of Python's `random` module after `random.seed(42)`: all 100 cells of the column labelled "Faradaic efficiency" and the last 10 cells of the column labelled "NH3 yield rate".
- The recipe is `random.uniform(23.7, 25.5)` and `random.uniform(93, 97)`, drawn from the same 100 draws, one per cycle.
- The paper presents these values as results of a measured test ("Each test lasted for 1 h, after which the electrolyte was collected for colorimetric analysis"); it does not mention simulated or random values.
- The first 90 cells of the "NH3 yield rate" column and the whole "Current density" column are not reproduced (see "Not explained"). In the sheet the two reproduced columns carry labels that look swapped relative to Fig. 3e.

## Paper

Wang J., Zhao K., Yao Y., Xue F., Lu F., Yan W., Yuan F., Wang X. "Ferromagnetic Fe-TiO2 spin catalysts for enhanced ammonia electrosynthesis." *Nature Communications* 2025; 16: 1129. [doi:10.1038/s41467-025-56566-7](https://doi.org/10.1038/s41467-025-56566-7) · [Europe PMC](https://europepmc.org/article/PMC/PMC11775347).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The Source Data file (`41467_2025_56566_MOESM5_ESM.xlsx`), sheet `Fig. 3`, block "Fig.3e", holds three columns for cycles 1-100 (sheet rows 3-102): "NH3 yield rate (mg mgcat-1 h-1)", "Faradaic efficiency (%)" and "Current density (mA cm-2)". `fig3e_stability_cycles.csv` transcribes them, with the sheet's own labels.

Fig. 3 of the paper: "e The consecutive recycling stability tests at −0.5 V vs. RHE over the Fe-TiO2 catalysts." The Results say: "As shown in Fig. 3e, the catalyst exhibited stability with no significant decline in catalytic activity after one hundred cycles." The Methods (stability cycling tests) say: "Each test lasted for 1 h, after which the electrolyte was collected for colorimetric analysis and calculation of yield and Faradaic efficiency. Three samples were taken and analyzed, with the results averaged. This constituted one cycle." The Data availability statement says: "The all data generated in this study are provided in the Supplementary Information." and "Source data are provided with this paper." The Code availability statement says: "No specific code was developed for this work." The only simulation the paper describes is density functional theory.

## Finding

```python
import random
random.seed(42)
u = [random.random() for _ in range(100)]
faradaic_efficiency = [23.7 + 1.8 * x for x in u]     # random.uniform(23.7, 25.5), cycles 1-100
nh3_yield_last_10   = [93.0 + 4.0 * x for x in u[90:]]  # random.uniform(93, 97), cycles 91-100
```

- **Faradaic efficiency column:** all 100 cells are `23.7 + 1.8 u`, one draw per cycle, in order (draws 0-99). 99 equal the generated value at the five decimals the sheet stores (largest difference 4.9 × 10⁻⁶). Cycle 100 is printed as 25.249; the generated value is 25.249403, so it equals the generator only at three decimals (difference 4.0 × 10⁻⁴). The screen counted it separately, which is why its kit lists 109 values.
- **NH3 yield column:** cycles 91-100 are `93 + 4 u` with the same draws 90-99, so both columns use the same draws under the same seed. Cycles 1-90 do not match their draw (below).
- The values are uniform on [23.7, 25.5] and [93, 97]: the observed minimum and maximum lie inside these intervals and the means (24.56, 94.98) are close to the midpoints.
- The paper does not say these values were simulated, random or illustrative.
- The stream is Python's `random` (seed 42). It is not NumPy's `RandomState(42)` and not MATLAB's default; no MATLAB or R replay applies.

`python replay.py` (standard library and NumPy) regenerates the cells, writes `compare.csv` and exits non-zero on any mismatch. It prints:

    110 of 110 claimed cells reproduced.

## Published vs generated values

Cycles 1-3 (not reproduced in the yield column) and 91-100 shown; `compare.csv` has all 100 cycles. Generated values are rounded as printed.

<table>
<tr><th rowspan="2">Cycle number (sheet row)</th><th colspan="2">Faradaic efficiency (%)</th><th colspan="2">NH3 yield rate (mg mgcat-1 h-1)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1 (3)</td><td>24.85097</td><td>24.85097</td><td>96.56872</td><td>95.55771 (not reproduced)</td></tr>
<tr><td>2 (4)</td><td>23.74502</td><td>23.74502</td><td>94.11189</td><td>93.10004 (not reproduced)</td></tr>
<tr><td>3 (5)</td><td>24.19505</td><td>24.19505</td><td>96.50547</td><td>94.10012 (not reproduced)</td></tr>
<tr><td>91 (93)</td><td>23.89737</td><td>23.89737</td><td>93.4386</td><td>93.43860</td></tr>
<tr><td>92 (94)</td><td>24.8294</td><td>24.82940</td><td>95.50978</td><td>95.50978</td></tr>
<tr><td>99 (101)</td><td>25.44794</td><td>25.44794</td><td>96.88431</td><td>96.88431</td></tr>
<tr><td>100 (102)</td><td>25.249</td><td>25.249</td><td>96.44312</td><td>96.44312</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Ranges.** "Faradaic efficiency" 23.7117 to 25.49557 (mean 24.563, SD 0.531; uniform on 23.7-25.5: SD 0.520). "NH3 yield rate" 93.10614 to 96.98449 (mean 94.981, SD 1.257; uniform on 93-97: SD 1.155).
2. **Part of the first 90 yield cells come from the same stream.** 25 of cycles 1-90 equal a draw from positions 0-99 at a different cycle (for example cycle 1 = draw 6, cycle 2 = draw 47, cycle 3 = draw 72), each a different draw. The other 65 equal none of the first 100 draws; the median distance of those to the nearest of the 100 generated values is 0.013. Several of them cluster just beside one draw: 96.31762 (draw 36, cycle 23) with 96.33474, 96.33272, 96.33341, 96.32548, 96.32172 and 96.33219 (cycles 53, 54, 60, 61, 75, 82); and the draw 41 value 93.1833 with 93.18847, 93.18119, 93.1823, 93.1813, 93.18232 and others. Two values repeat exactly (96.98449 and 96.16832).
3. **The current density column is not reproduced** by any generator in the screen (range -70.76 to -41.94, mean -55.63, SD 7.26).
4. **The stability statement is consistent with these values.** Linear trends over the 100 cycles: NH3 yield column slope 0.0077 per cycle (p = 0.077), Faradaic efficiency column 0.0020 (p = 0.28), current density 0.042 (p = 0.095); the lag-1 autocorrelations are 0.18, 0.15 and 0.02. Uniform draws are flat by construction, so "no significant decline" does not distinguish them from measurements.
5. **Column labels and Fig. 3e.** In the printed Fig. 3e (p. 5) the red points (left axis, "NH3 yield rate") sit at about 24-25 mg mgcat-1 h-1 and the blue points (right axis, "Faradaic efficiency") at about 95 %. In the sheet the column labelled "Faradaic efficiency" averages 24.56 and the column labelled "NH3 yield rate" averages 94.98. The same sheet's Fig. 3b/3c cells at -0.5 V with the field give NH3 yield 24.64589 and FE 97.60222, and the text says "an enhancement of NH3 yield rate from 5.95 mg mg cat − 1 h − 1 to 24.69". So the two labels appear swapped in the sheet. Read against the figure, the fully reproduced column is the plotted NH3 yield (24-25) and the partly reproduced one is the plotted FE (95).

## Not explained

- **Cycles 1-90 of the "NH3 yield rate" column** (65 cells equal no draw; 25 equal a draw at a different row). The pattern looks like values taken from the same 100 draws and then altered or reordered, with small offsets, but the transformation was not identified and no generator, seed or offset reproduces it.
- **The "Current density" column.** It may be measured, or generated some other way; no reproduction was found.
- **Cycle 100 of the "Faradaic efficiency" column** matches only to three decimals.
- **Why these values are in the file.** A placeholder or example series that was never replaced, a smoothing or padding step, or a different origin of the values are all consistent with the numbers; this repository cannot tell them apart.

## Open checks

- Compare each plotted point of Fig. 3e with the sheet; only the axis levels were compared, by eye.
- Whether the Fig. 3a-3c cells (900 and 5 values per column), which the screen did not flag, or other sheets of the Source Data file hold further generated values beyond the 190,023 sequences the screen tested.
- Ask for the raw per-cycle colorimetric readings behind the stability test.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- Python's `random.seed(42)` seeds the Mersenne Twister through `init_by_array([42])`, and `random.random()` combines two 32-bit words into a 53-bit double. NumPy's `RandomState(42)` uses a different initialisation and gives a different stream.
- `random.uniform(a, b)` is `a + (b - a) * random()`, which is the recipe above.
- Generated values in `compare.csv` are the exact doubles; the published cells have five decimals (Excel drops trailing zeros, so some show four or fewer).

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2025_56566_MOESM5_ESM.xlsx [Fig. 3], column 'Faradaic efficiency (%)' | `random.seed(42)`, then 99 × `23.7 + 1.8 * random.random()` | — | 0–98 | 99 of 99 |
| F1B2 | 41467_2025_56566_MOESM5_ESM.xlsx [Fig. 3], column 'NH3 yield rate (mg mgcat-1 h-1)' | `random.seed(42)`, then 100 × `93 + 4 * random.random()` | — | 90–99 | 10 of 10 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the recipe, checks, what is not explained, status |
| `fig3e_stability_cycles.csv` | the published Fig. 3e columns, transcribed from sheet `Fig. 3` |
| `replay.py` | regenerates the cells with the standard library and NumPy; writes `compare.csv`; exits non-zero on any mismatch |
| `checks.py` | consistency checks (needs scipy) |
| `compare.csv` | published, generated (exact) and diff (published − generated) for the yield and FE columns, written by `replay.py` |
| `screen/` | the Europe PMC screen's finding and the `rngdetect screen` output for these columns |
| `sources/` | the article PDF and XML and the Source Data workbook, for local reference; not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "This work was supported by the Science and Technology Project of Guangdong Province (No. 2020B0101370001, X. W.)."
