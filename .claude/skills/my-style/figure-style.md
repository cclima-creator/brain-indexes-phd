# Figure style profile

Seeded from the code in this repository (`descriptive_analysis/plots.py`,
`descriptive_analysis/index_figures.py`); refine with images in `samples/figures/`.

## Base style (from `paper_style()`)
- Nature-like: sans-serif (Arial, then Helvetica), base font 14 pt, titles and axis labels +2.
- Top and right spines removed; axis and tick width 1.2; ticks outward, length 5.
- Line width 1.8; legends without frame.
- Export 300 dpi PNG; PDF/SVG with editable text (`pdf.fonttype` 42, `svg.fonttype` none).
- Interactive versions with Plotly, Arial 16.

## Layout and content
- One figure per index, one panel per frequency band, broadband first.
- Groups by fixed colour dictionary; group names with spaces instead of underscores.
- Individual subjects thin and transparent, group mean thick with SEM band.
- Group comparison: Mann-Whitney, FDR across bands of the same index; uncorrected p and FDR p
  shown in each panel; stars from FDR; write `p < 0.001` instead of `p = 0.000`.
- Spectra on log-log axes; colormaps `viridis` for time-frequency maps.

## Captions
- [TODO: from samples]

## Evidence
- Code of this repository (December 2026).
