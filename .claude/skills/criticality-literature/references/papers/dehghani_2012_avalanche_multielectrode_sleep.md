# Avalanche Analysis from Multielectrode Ensemble Recordings in Cat, Monkey, and Human Cerebral Cortex during Wakefulness and Sleep
- Nima Dehghani, Nicholas G. Hatsopoulos, Zach D. Haga, Rebecca A. Parker, Bradley Greger, Eric Halgren, Sydney S. Cash, Alain Destexhe, 2012, Frontiers in Physiology 3:302. DOI 10.3389/fphys.2012.00302, PMID 22934053, PMCID PMC3429073. Not on Drive (PMC full text). (Author list from Hengen & Shew 2025 ref. 84.)
- Type: empirical + method
- Read: full (all sections, Tables 1–3, figure captions). Figures themselves not seen.

## Question
Do neuronal avalanches in vivo (awake, SWS, REM) follow power laws when sampled densely and tested rigorously, in cat, monkey and human? Answer the subsampling criticism of Bédard et al. 2006 (8 electrodes).

## Data and methods
- Cat: 2 cats, M1 hindlimb, 96-electrode Utah arrays (400 µm spacing, 1 mm shanks), awake unrestrained; plus "cat iii" = 8 bipolar electrodes in parietal area 5–7 (Destexhe et al. 1999) in wake, SWS, REM; up to 160 single units.
- Monkey: 3 monkeys, Utah arrays in MI and PMd; monkeys i, ii during a reaching task (64+64 or 96 electrodes), monkey iii during sleep (96 PMd + 32 MI). LFP 0.3–250/500 Hz at 1 kHz; spikes 250 Hz–7.5 kHz at 30 kHz.
- Human: 2 epilepsy patients, NeuroPort 96-microelectrode array (4×4 mm, 400 µm) in layers II/III of middle temporal gyrus; 30 kHz, LFP downsampled to 1250 Hz; segments without interictal spikes or seizures.
- Spike avalanches: all units pooled; bins δt = 1–15/16 ms in 2 ms steps (upper limit 16 ms because silent bins disappear with 160 cells); size = number of spikes between empty bins.
- LFP avalanches: linear detrend, z-score, 3-pass running-average smoothing, local extrema with minimum peak distance 3 samples; thresholds 1.25 to 5 SD in 0.25 steps (17 levels), both polarities; "low/medium/high" = 1.25/1.75/2.25 SD.
- nLFP vs pLFP relation to firing: wave-triggered average, controls with Poisson surrogate spikes (1000 reps), random permutation, local jitter of LFP peaks, fixed-ISI circular shifts.
- Power-law test on the CDF: xmin by KS minimization, MLE exponent, 1000 semi-parametric bootstrap repetitions, PL rejected if p ≤ 0.1 (Clauset 2009); random numbers with Mersenne Twister.
- Alternatives: exponential, discretized lognormal, single exponential and sum of two exponentials (adjusted R², Levenberg–Marquardt), linearity in log-linear plot with robust bisquare fit and RMSE-based xmin.
- Bias tests: effect of forcing xmin = 1 and xmax = N (number of electrodes/units).

## Main results
- Spike avalanches: never a clear power law in any species or state. Where a PL tail is accepted, CDF exponents are high (Table 1 means 2.84–4.63; e.g. human i awake 3.55 ± 0.88; cat iii SWS 4.21 ± 0.79), far from SOC values; distributions are close to linear in log-linear plots (exponential-like) for all bin sizes.
- Same in SWS and REM; no state trend.
- nLFP avalanches look like power laws in log–log PDFs (agreeing with Petermann et al. 2009), but CDF analysis shows narrow scaling; only monkey ii shows >1 decade. Human i Table 3: nLFP CDF exponents 1.55–2.99, pLFP 1.37–5.0, many p = 0.
- pLFPs (only weakly or not related to firing; WTA controls robust) give strikingly similar avalanche statistics to nLFPs.
- Forcing xmin = 1 gives "desired" but unreliable exponents; xmin from Clauset gives reliable but high exponents. Capping xmax = N biases results differently by bin size and by area (MI vs PMd).
- PL fits better than exponential, but neither is satisfactory; a bi-exponential fits the whole distribution best (interpreted as possible E and I populations).

## Claims about criticality and the evidence
- No evidence for power-law avalanches or SOC in wake, SWS or REM in cat, monkey, human (evidence: spike CDF tests, alternative fits).
- LFP-peak power laws are phenomenological: pLFP control shows the same behaviour.
- Suggested mechanism for LFP scaling: volume conduction of the same event across many array channels inflating large avalanches (proposed, not tested).
- In vitro and anesthesia criticality are not contradicted (different wiring/dynamics).

## Limitations and criticisms
- Authors: differences with Petermann 2009 may reflect area, layer, method, volume conduction.
- Own: maximum bin ≈ 15 ms; Hengen & Shew 2025 argue ΔT ≤ mean ISI hides scale invariance (their meta-analysis ρ = 0.89 between ΔT and power-law range for awake single-unit data). PL rejection at p ≤ 0.1 with very large N will reject almost any empirical distribution. Exponent "too high to be SOC" assumes a mean-field value. No MR branching estimator (it did not exist yet). Bi-exponential is flexible (4 parameters) and fits many shapes.

## Relevance to this project
- Axis: Avalanches. Directly relevant to two choices in `avalanche_criticality/`: (1) `power_law.py` default `xmin='min'` (Maschke 2024 / edgeofpy) is the "xmin = 1" practice this paper shows biases exponents toward critical values; keep the Clauset-xmin fit alongside and report both. (2) Caps at N: with 19 channels (fewer effective sources after 5-IC reconstruction), avalanche size is strongly bounded; do not cut at N without reporting how many avalanches are removed per group.
- Volume conduction remark is crucial for scalp EEG: one source projects to many electrodes, so one event becomes a multi-channel "avalanche". Our 5-IC reconstruction reduces dimensionality further. Use per-source (IC-space) events or Laplacian/source montages as a robustness check.
- Copy: test polarity (positive vs negative excursions separately; our default is both), threshold sweep (1.25–5 SD), bin sweep (we have `branching_ratio_sweep` 4–18 ms), and compare PL with exponential/bi-exponential/lognormal.

## Key equations / definitions
- CDF Pr(X > x) ∝ x^−(α−1) for a PDF exponent α (the tables report CDF exponents).
- Adjusted R² = 1 − (1−R²)(N−1)/(N−M−1); oRMSE and rRMSE criteria for log-linear linearity.

## Related papers cited that we should know
- Bédard, Kröger & Destexhe 2006 – exponential unit avalanches in cat (8 electrodes).
- Touboul & Destexhe 2010 – thresholded stochastic processes give apparent power laws.
- Petermann et al. 2009; Ribeiro et al. 2010 – positive in vivo reports.
- Klaus, Yu & Plenz 2011 – power law better than alternatives with bounded fits (criticized here).
- Hahn et al. 2010 – anesthetized cat LFP avalanches.
- Friedman et al. 2012 PRL – shape collapse in cultures (acknowledged as in vitro evidence).
- Reed & Hughes 2002 – killed exponential growth gives power laws.
- Mastromatteo & Marsili 2011 – inference artefacts in high-dimensional data.
- Peyrache et al. 2012 – E and I dynamics in human/monkey cortex (motivates bi-exponential).
