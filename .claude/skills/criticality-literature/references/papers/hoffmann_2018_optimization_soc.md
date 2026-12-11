# Optimization by Self-Organized Criticality
- Heiko Hoffmann, David W. Payton, 2018, Scientific Reports 8:2358. DOI: 10.1038/s41598-018-20275-7
- Source: open-access PDF via Undermind (cite key Hof18)
- Type: method (optimization algorithm, model)
- Read: full (9 pages) via Undermind full-text reader
- Reading list: Wilting & Priesemann 2019, ref #34

## Question
Can avalanches from an Abelian sandpile, run on the graph of a non-convex optimization problem, serve as search moves that escape local minima better than random search and simulated annealing (SA)?

## Data and methods
- No neural data. Sandpile on the problem graph; node toppling when grains x_i > degree d_i; random graphs use dissipation probability 0.05 (strictly breaks SOC). Each avalanche defines the set of variables to change; a candidate is accepted only if cost strictly decreases; no feedback from cost to sandpile.
- Benchmarks: 80 × 80 Ising spin glass (J uniform in (−2,2), 10 runs, SA linear schedule from T = 3); graph colouring on 1000-node small-world (k = 6) and random geometric (k = 10) graphs (5 runs, SA exponential from T = 10); two-class MRF image segmentation (LUV + 4 Gabor features, γ = 5, β = 1; 7 runs).
- Comparators: one-variable random search, random dots / squares / clusters with avalanche-matched sizes, SA. No statistical tests.

## Main results
- Spin glass: SOC search reached lower energy; SA needed ~8× more flips for the same energy; random clusters came closest. Improvement probability decayed as a power law with slope −1.5 for SOC patterns (not an avalanche exponent).
- Graph colouring: SOC and SA found legal colourings with 4 colours (small world) and 9 (geometric) vs 5 and 10 for others; SA better on dense graphs (100-colour Erdős-Rényi, data not shown).
- Segmentation: SOC most consistent across runs.

## Claims about criticality / dynamics and the evidence behind them
Scale-free avalanche sizes and connected shapes provide multi-scale perturbations useful for search. Evidence is benchmark performance only; no fitted avalanche exponent, no test that criticality per se (vs a broad size distribution) is required.

## Limitations and criticisms
- Authors: needs local graph structure; fails on dense graphs and on rings/lines (sandpile does not reach SOC); avalanche cost not counted; no theory of optimality.
- Own: functional argument for SOC in engineering, not evidence about brains. No comparison with a slightly subcritical sandpile (dissipation already makes it subcritical), so it does not tell whether exact criticality matters.

## Relevance to this project
Low. Cited by Wilting & Priesemann among "computational benefits of criticality". Useful only to show that "criticality is optimal" arguments are task-specific. Nothing for EEG analysis.

## Key equations / definitions
- Toppling: if x_i > d_i, x_i ← x_i − d_i, x_j ← x_j + 1 for neighbours j.
- Spin glass E = Σ J_ij s_i s_j; colouring cost E = −Σ|c_i|² + Σ 2|c_i||e_i|.

## Related papers cited that we should know
- Bak, Tang & Wiesenfeld 1987 — SOC sandpile.
- Dhar 1990 — Abelian sandpile.
- Boettcher & Percus 2001 — extremal optimization (SOC-inspired).
