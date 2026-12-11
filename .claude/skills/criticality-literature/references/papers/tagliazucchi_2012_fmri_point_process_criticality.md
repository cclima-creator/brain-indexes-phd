# Criticality in large-scale brain fMRI dynamics unveiled by a novel point process analysis
- Enzo Tagliazucchi, Pablo Balenzuela, Daniel Fraiman, Dante R. Chialvo, 2012, Frontiers in Physiology 3:15. DOI 10.3389/fphys.2012.00015. Not on Drive (Undermind, cite key Tag12).
- Type: empirical + method
- Read: full
- Reading-list entry #82.

## Question
Can resting fMRI be reduced to a point process of large-amplitude BOLD events without losing connectivity information, and do the spatiotemporal clusters/avalanches of these events show signatures of a phase transition?

## Data and methods
- 10 healthy right-handed volunteers (9 F, mean age 49), eyes closed rest 10 min; GE Signa HDx 3 T; 240 volumes, TR 2.5 s, TE 35 ms, 36 slices 3 mm.
- FSL: MCFLIRT, slice timing, BET, 5 mm FWHM smoothing, MNI 4 mm voxels, band-pass 0.01–0.1 Hz.
- Point process: z-scored voxel series; event at upward crossing of 1 SD (15 ± 3 events per 240 samples, ≈ 94% data reduction). Compared with HRF/rBeta deconvolution peaks.
- Clusters: first-neighbour connected voxels above 1 SD per volume. Avalanches: clusters linked across successive volumes by spatial overlap.
- Control parameter: number of active voxels; order parameter: largest cluster / active voxels; residence time; box-counting fractal dimension. Threshold tested at 0, 1, 2 SD. No surrogates, no Ising fit, no exponent fitting.

## Main results
- Conditional-rate maps from ≈ 5 events reproduce PICA resting-state networks.
- Number of clusters peaks at ≈ 2,500 active voxels (100–150 clusters); order parameter rises and its variance peaks there; brain spends more time near this point.
- Cluster sizes scale-free over ≈ 4 decades (activity-dependent cutoff); fractal dimension 2.15 ± 0.02; avalanche sizes up to ≈ 10^3 voxels, lifetimes up to ≈ 30 s, ≈ 8,000 avalanches per subject. No numerical exponents.
- Results broadly robust for 0–2 SD thresholds.

## Claims about criticality / dynamics and the evidence
- Resting brain is near an order–disorder (percolation-like) second-order transition: evidence from cluster-number peak, order parameter, residence time and scale-free distributions.

## Limitations and criticisms
- Authors: fMRI spatial/temporal resolution and HRF; threshold is a free parameter; resting HRF uncertain.
- Own: no surrogate (e.g. phase-randomised data with same spatial smoothing) — spatial smoothing and slow BOLD autocorrelation can produce percolation-like cluster statistics; no exponent estimation or goodness-of-fit; "peak in number of clusters" is generic for any thresholded correlated field.

## Relevance to this project
- Axes: Avalanches (thresholding method). Our EEG binarization is a point process analogous to this (SD threshold). The paper's percolation-style indices (cluster number vs active channels, largest-cluster order parameter) could be computed across channels per sample, but with 19 channels finite-size limits are severe. Main lesson: test threshold robustness (0–2 SD here; we use ±3 SD peaks) and add spatially-smoothed surrogate nulls that this paper lacked.

## Key equations / definitions
- ẋ = f(x), y = h(x); events t_k at upward crossings of y_c; Poincaré map x_{k+1} = P(x_k)
- Order parameter: largest cluster / number of active sites

## Related papers cited that we should know
- Beggs & Plenz 2003; Petermann et al. 2009.
- Expert et al. 2011: self-similar correlation function in resting fMRI.
- Fraiman & Chialvo 2010: correlation length diverges (arXiv).
- Van De Ville, Britz & Michel 2010: scale-free EEG microstate sequences.
- Koenig et al. 2002: EEG microstates.
