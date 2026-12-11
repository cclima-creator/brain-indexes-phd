# Neuronal avalanches in the resting MEG of the human brain
- Oren Shriki, Jeff Alstott, Frederick Carver, Tom Holroyd, Richard N. A. Henson, Marie L. Smith, Richard Coppola, Edward Bullmore, Dietmar Plenz, 2013, Journal of Neuroscience 33(16):7079–7090. DOI 10.1523/JNEUROSCI.4286-12.2013. Not on Drive (Undermind, cite key Shr12).
- Type: empirical + model (sensor-mixing simulation)
- Read: full
- Reading-list entry #78.

## Question
Does resting human MEG show neuronal avalanches with the signatures of a critical branching process (size exponent −3/2 at branching parameter σ = 1), and are they robust to sensor mixing and other confounds?

## Data and methods
- NIH (CTF): 104 subjects, 273 axial gradiometers, eyes closed 4 min, 600 Hz. Cambridge (Elekta): 20 subjects × 2 visits, 87 planar-gradiometer pairs (15 sensors excluded), eyes closed 3.5 min, downsampled 250 Hz.
- Band-pass 1–80 Hz; line noise removed; Cambridge Maxfilter SSS + head-movement correction + ICA of eye components; ICA removal of cardiac (MCG) components in both; NIH also converted to virtual planar.
- Events: z-score per sensor; one event per excursion beyond ±3 SD at its extreme (positive and negative). Threshold chosen where amplitude distribution departs from Gaussian (≈ ±2.7 SD; ±3 SD ≈ 0.1% Gaussian false positives); tested ±2.7 to ±4.2 SD and an all-extrema method. Planar pairs combined by OR.
- Bins: multiples of the sampling interval (1.67 ms NIH; 4 ms Cambridge), several bins tested; not tied to IEI.
- Avalanche: consecutive bins with ≥ 1 event anywhere, ended by an empty bin; size S = events.
- Fits: power law vs exponential by MLE, x_min = 1, x_max = 1.5N (N sensors), log-likelihood ratio with p-value. σ = mean over avalanches of n(2nd bin)/n(1st bin) (single-bin avalanches count as 0).
- Finite-size scaling: contiguous sub-arrays, cutoff vs N, Z = S/N collapse; spatial coarse-graining by OR of neighbours.
- Controls: phase-shuffled surrogates (same spectra, destroyed phase relations), 8 empty-scanner recordings; simulation of 2,025 binary neurons read by 64 sensors with Gaussian overlap (Poisson vs critical network).

## Main results
- NIH: power law beats exponential in > 98% of subjects at 1.67 ms, 89% at 10 ms (p < 0.05); cutoff grows linearly with array size (R² = 0.99); collapse with Z = S/N; robust to coarse-graining (> 97% → 90%).
- Cambridge: weaker, shallower; > 82% significant at 8–20 ms.
- α and σ both increase with Δt; where σ ≈ 1, α ≈ −3/2 (NIH Δt = 3.3 ms; avalanche rate 18.3 ± 4.1 /s). Holds across subsampling, coarse-graining, thresholds, detection method; Cambridge shallower than −3/2 at σ = 1.
- Test–retest: α R² = 0.83 / 0.84, σ R² = 0.72 / 0.73.
- Phase-shuffled: power law lost (spectrum 10–50 Hz exponent −2.8 ± 0.6). Empty scanner: distributions fall off well before array size. Phase-locking-interval power laws appear also in empty scanner (ambiguous metric).
- Simulation: Poisson neurons do not give sensor-level power laws; critical network does; more sensor overlap makes exponent shallower while σ stays ≈ 1.

## Claims about criticality / dynamics and the evidence
- Resting MEG is consistent with critical branching dynamics: power laws, finite-size scaling, σ ≈ 1 with α ≈ −3/2 at the same bin, robust to controls.
- Sensor mixing changes exponents but cannot create avalanches from uncorrelated activity (in their simulation).

## Limitations and criticisms
- Authors: sensor-level, mixing; bin-dependence (chosen by search); Cambridge results weaker; healthy rest only.
- Own: power law only compared with exponential (not lognormal, truncated power law); σ is the one-step conventional estimator, which for thresholded subsampled signals is biased and bin-dependent (Priesemann 2014; Wilting & Priesemann 2018) — choosing Δt where σ = 1 is circular as a criticality test; the phase-shuffle null preserves spectra but not amplitude envelope non-stationarity (time-varying drive, Priesemann & Shriki 2018); Poisson null in the mixing model is the weakest possible null (a subcritical reverberating model was not tested).

## Relevance to this project
- Axis: Avalanches. This is the closest published pipeline to ours (±3 SD peaks, bin sweep, σ from first two bins, x_max tied to N, phase-shuffled surrogate). Our `binarization.py` and `branching_ratio_ancestors` reproduce it; `power_law.py` should add lognormal/truncated alternatives. With 19 EEG channels the fit range (x_max = 1.5N ≈ 28) is tiny – exponent estimates have large variance; finite-size scaling across sub-montages is a feasible extra check. EEG has more volume conduction than MEG → expect shallower exponents.
- Add: empty/phantom or eyes-open baseline controls; test–retest split halves.

## Key equations / definitions
- Critical branching: σ = 1, α = −3/2
- σ = (1/N_av) Σ_k n(bin 2)/n(bin 1)
- Z = S/N

## Related papers cited that we should know
- Beggs & Plenz 2003; Petermann et al. 2009.
- Clauset et al. 2009; Klaus, Yu & Plenz 2011.
- Kitzbichler et al. 2009: broadband criticality of synchronization (PLI).
- Shew et al. 2009, 2011: dynamic range and information capacity at criticality.
