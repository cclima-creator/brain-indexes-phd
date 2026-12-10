# Flexible brain dynamics underpins complex behaviours as observed in Parkinson's disease
- Pierpaolo Sorrentino, Rosaria Rucco, Fabio Baselice, Rosa De Micco, Alessandro Tessitore, Arjan Hillebrand, Laura Mandolesi, Michael Breakspear, Leonardo L. Gollo, Giuseppe Sorrentino, 2021, Scientific Reports 11:4051. DOI: 10.1038/s41598-021-83425-4
- Drive: https://drive.google.com/file/d/1HQ6Aw0PqLY0uiD01UJhpx2zEfe-I8hSM/view (file named "geometric BR sorrentino 2021")
- Type: empirical (source-reconstructed MEG)
- Read: full main text and methods; Supplementary Figures 1–4 not in the file.

## Question
Is the "functional repertoire" (number of distinct avalanche spatial patterns) reduced in Parkinson's disease, is it linked to symptoms and beta hypersynchronization, and which regions drive the difference?

## Data and methods
- 39 early PD patients (H&Y ≤ 2.5, off medication overnight) and 38 age-matched controls.
- MEG: 163 magnetometers + 9 references, two 2.5-min eyes-closed segments, 1024 Hz, 4th-order Butterworth 0.5–48 Hz (FieldTrip). PCA-based reference noise removal; visual rejection of noisy segments; ICA removing ECG (1–2 ICs) and EOG (0–1 ICs); ~130 ± 2 channels kept. Mean usable duration ~131 s per group.
- Source: LCMV beamformer on broadband data, single-shell head model, AAL atlas 116 ROIs, analysis on 90 cerebral ROIs (cerebellum added as control); projection on the dipole direction of maximal variance (SVD).
- Avalanches: each ROI signal z-scored; threshold |z| > 3 (controls 2.5 and 3.5). Activation = sample above threshold (whole excursion counts, not peak). Avalanche starts when ≥1 region is active and continues while any region is active (consecutive non-empty bins).
- Bin: chosen so that the branching ratio σ = 1 → **3 samples** per bin (~2.9 ms at 1024 Hz). Controls: bins 1–5 samples.
- Branching ratio (eq. 1–2): σ_i = per-avalanche geometric mean of n(j+1)/n(j) over its N_bin − 1 transitions; σ = geometric mean over all N_aval avalanches. NOTE: in the extracted text the printed equations seem to carry extra prefactors 1/(N_bin − 1) and 1/N_aval in front of the products, while the prose says "(geometrically) averaged". To be verified on the PDF; this is the source of the edgeofpy discrepancy flagged in the repo.
- Avalanche configuration (pattern) = set of ROIs active at any time during the avalanche (temporal order lost). Functional repertoire = number of unique patterns. Control: equal data length (67.01 s random segments; 38 HC, 37 PD).
- Switch rate: threshold crossings (either direction) between consecutive bins per unit time, averaged over areas.
- Similarity: Hamming distance between unique patterns; Louvain reordering for display.
- Regional contribution: shared vs group-specific patterns; KS test on regional participation; resampling for post-hoc regions.
- Synchrony: beta (13–30 Hz) phase linearity measurement (PLM), claimed insensitive to volume conduction.
- Statistics: permutation tests (10,000), KS, Pearson correlations.

## Main results
- Repertoire smaller in PD (permutation p = 0.0088). Robust to bin 1 (p = 0.011) and 5 (p = 0.0068), threshold 2.5 (p = 0.0084) and 3.5 (p = 0.0082), cerebellum included (p = 0.0042), each band (delta 0.4–4 Hz p = 0.049, theta p = 0.020, alpha p = 0.0065, beta p = 0.028, gamma 30–48 Hz p = 0.026), and equal length (p < 0.0001).
- Switch rate higher in PD (p = 0.0047): fewer patterns not due to fewer activations.
- Patterns more homogeneous in PD (Hamming, p = 0.0048).
- Beta PLM higher in PD (p < 0.001); repertoire vs beta PLM r = −0.4, p = 0.0070.
- Repertoire vs UPDRS-III r(37) = −0.31, p = 0.026; vs MoCA executive r = 0.34, attention 0.31, language 0.32, naming 0.39 (p 0.015–0.049).
- Regional: pallidum bilaterally, left thalamus, right putamen more often in group-specific patterns (p 0.02–0.04).

## Claims about criticality and the evidence
- The repertoire is maximal near criticality (citing Haldeman & Beggs 2005) and PD shifts dynamics towards stereotyped (hypersynchronized) regimes. Evidence about criticality itself is limited to σ ≈ 1 at the chosen bin; no size/duration exponents, no scaling relations, no group comparison of σ reported.

## Limitations and criticisms
- Authors: AAL atlas coarse; deep sources (basal ganglia) poorly reconstructed by MEG; cerebellum excluded in main analysis.
- Own: choosing the bin that gives σ = 1 and then calling events "avalanches" because σ = 1 is circular. Repertoire size depends on the number of avalanches and therefore on threshold, recording length and event rate; PD had a higher switch rate, so normalising by number of avalanches would be informative (not reported). Patterns from excursion-based activation with 90 correlated beamformer ROIs (source leakage) may share spurious co-activations; PLM is claimed leakage-insensitive but the avalanche patterns are not. Correlations with clinical scores are modest and uncorrected for multiple cognitive subscores.

## Relevance to this project
- Axes: Avalanches (repertoire, branching ratio) and Synchrony (beta hypersynchrony as mechanism).
- `avalanche_criticality/branching_ratio.branching_ratio_geometric` implements the geometric-mean estimator as described in the prose. The module docstring says edgeofpy's extra 1/(N_bin − 1) and 1/N factors are a bug and "here we use the article formula": the printed article equations appear to contain those same factors (typo in the paper, copied by edgeofpy). Suggest rewording to "we follow the description in the text (geometric mean); the printed eq. 1–2 contain extra prefactors".
- `binarize(mode="excursion")` reproduces Sorrentino's activation; the default `"peak"` follows Shriki/Maschke. Repertoire results depend on this choice; state which one is used.
- Avalanche definition: Sorrentino uses consecutive non-empty bins (fixed grid, 3 samples); `detect_avalanches` uses the IEI rule with 8 ms default.
- Bin: Sorrentino 3 samples at 1024 Hz ≈ 2.9 ms. Our `branching_ratio_sweep` (4–18 ms) does not include that value; do not choose the bin by σ = 1 (circular) — fix it a priori or report all bins.
- `avalanche_criticality/repertoire.py`: `repertoire_size` matches; `repertoire_rate` and `repertoire_per_avalanche` add normalisations that Sorrentino did not use (they controlled length by cropping to 67 s). With group-specific thresholds (1.5 vs 2.0 SD) per-avalanche normalisation or subsampling to equal avalanche counts is essential.
- EEG constraints: 19 scalp channels (2^19 possible patterns) vs 90 ROIs; with volume conduction neighbouring electrodes co-activate, so patterns are spatially smoothed and the repertoire is reduced for physical reasons; after 5-IC reconstruction the effective dimensionality is ≤5, so channel patterns are highly redundant. Compare groups only with identical channel sets and preprocessing.

## Key equations / definitions
- σ_i = Π_{j=1}^{N_bin−1} [n(j+1)/n(j)]^{1/(N_bin−1)}; σ = Π_{i=1}^{N_aval} σ_i^{1/N_aval} (geometric means, as described in the text).
- Functional repertoire = number of unique binary ROI patterns.
- PLM = ∫_{−B}^{B} |FT{e^{iΔφ(t)}}|² df / ∫_{−∞}^{∞} |FT{e^{iΔφ(t)}}|² df.

## Related papers cited that we should know
- Haldeman & Beggs 2005 — critical branching maximises the number of metastable states.
- Tagliazucchi et al. 2014 — enlarged repertoire of brain states under psilocybin (relevant to ayahuasca dataset).
- Cocchi, Gollo, Zalesky, Breakspear 2017 — criticality review.
- Gollo 2017 — coexistence of critical sensitivity and subcritical specificity.
- Gollo & Breakspear 2014 — the frustrated brain (synchronizability and flexibility).
- Baselice et al. 2019 — phase linearity measurement.
