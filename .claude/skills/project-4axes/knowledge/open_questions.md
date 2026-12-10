# Open questions, inconsistencies and code issues

Collected from the code map, the methodology documents, past sessions and the literature notes.
Move an item to `history.md` (with date and commit) when it is solved.

## Data and design
- PS/NPS group assignment declared wrong in `Riassunto_per_Aya.docx` (branch admiring-bardeen): group results must be redone before being cited.
- Ayahuasca: is PRE recorded before or after intake? (Aya PRE already differs from placebo PRE.) Equalising epochs across participants still open.
- Missing direct Aya-vs-placebo tests in some outputs; some p-values uncorrected.

## Axis construction
- No code for the axis PCA in the repository (only documents on branch vibrant-rubin and PC-only scripts `participant_space/*`, `criticality_space/*`).
- PC1 sign rule never fixed consistently (workflow vs TrajPy guide vs figure code); anchor measure per axis not chosen.
- Two coexisting methods: frozen `definition.py` v2 (equal weights, theory signs) vs per-space PC1 of non-redundant measures.
- Aperiodic exponent used in two axes; Power called a phase transition in paper v4 but not in the workflow; SEF50/SNR inconsistencies.
- Signs cancelling inside the Chaos axis; Synchrony axis misses the zero-lag PPC drop.

## Code issues (from literature checks, December 2026)
- Avalanche thresholds 1.7 SD (PS) / 1.9 SD (NPS) (`config_ips_avalan.THRESHOLD_SD`, own choice from divergence points, commit cc9b042) differ by group and are below the 2.8-3 SD of Beggs & Plenz, Lombardi 2021, Sorrentino 2021; τ depends on threshold (Lombardi) → group differences may be threshold artefacts. Sensitivity at a common threshold (2.5/3/3.5 SD) needed.
- `detect_avalanches` groups events by inter-event interval; Beggs/Lombardi use runs of non-empty bins on a fixed grid.
- Fixed bins: Beggs sets bin = mean IEI per subject; `mean_iei_s` is computed but unused. IEI analysis disabled (`RUN_IEI = False`); IEI beta-band all-NaN FDR bug never fixed.
- Branching ratio: conventional estimator biased by subsampling → consider MR estimator (Wilting & Priesemann 2018) and report τ = −Δt/ln m. `branching_ratio_ancestors` is not exactly Beggs's estimator; geometric σ docstring to be checked against Sorrentino 2021.
- `power_law.py`: n_boot = 200 (Clauset suggests ~2500), xmin='min' default (biases α), LR sign tested at p < 0.05.
- DFA fit range 1-10 s vs 2-30 s in Bruining 2020; fE/I computed broadband and on concatenated/IPS segments, beyond the paper's resting-alpha validation; report share of channels with DFA > 0.6 per condition (alpha suppression under ayahuasca).
- `MAIN_IPS_AVALAN`: `n_avalanches` overwritten by the equal-epoch mean. Chaos uses FDR across measure × band, other axes within band. `FLASH_HALF_WIDTH` 1.5 vs docstring ±1 Hz. No tests for `segments.py`, `cross_spectral.py`.

## Not on GitHub
- PC-only code: `participant_space/*`, most of `criticality_space/*`, `ppr_transition/*`, SDLE code, `.claude` hooks/agents on the PC; unpushed commits 7a0f160, e55a31c (topo4d).
- Stale `photosensitive_band_spaces.html`; artifact "Code Update Explained" describes only commit d878fd7.
- Group membership changed after the diary results (moved to NPS: 19215995, 19466864, 19266074; added NPS: 19926626, 19732303; six new PS, three at 256 Hz): PS vs NPS results in the diary (e.g. chaos d = 1.39) must be re-run.
- Concatenation jumps between epochs; aperiodic exponent defined in two ways; which axes are true phase transitions (PPR model on hold); references in the methodology paper written from memory need verification; normative reference for the tool.
