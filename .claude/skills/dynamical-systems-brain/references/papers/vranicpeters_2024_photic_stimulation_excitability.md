# Response to photic stimulation as a measure of cortical excitability in epilepsy patients
- Vranic-Peters M, O'Brien P, Seneviratne U, Reynolds A, Lai A, Grayden DB, Cook MJ, Peterson ADH (2024). Frontiers in Neuroscience 17:1308013. DOI: 10.3389/fnins.2023.1308013. Drive: https://drive.google.com/file/d/1aNmUqA7oPeGJN6u8T93ciQfgdztX68tJ/view
- Type: empirical (retrospective clinical EEG)
- Read: full main text, tables, figure captions and references. The supplementary material (patient table, Suppl. Figs 2-4) is online only and was not in the file.

## Question
Can routine intermittent photic stimulation (IPS) be used as a non-invasive perturbation that reveals cortical excitability? Do early-warning signals (EWS) of a critical transition (variance, autocorrelation, synchrony) rise before a photoparoxysmal response (PPR), taken as a proxy for a seizure transition?

## Data and methods
- Retrospective EEGs from St Vincent's Hospital Melbourne (2012-2022). Groups: genetic generalized epilepsy (GGE) with PPR (n = 10; age 13-28, mean 18.4), GGE without PPR (n = 10; mean 24.3), psychogenic non-epileptic seizures (PNES, n = 10; mean 35.3). Healthy controls (n = 10, 22-45 y) come from a **different open dataset** (Torkamani-Azar et al. 2020): 2.5 min of eyes-closed **rest**, not IPS. Electrodes matched, sampling rate kept.
- Recording: Compumedics Grael 4K (or Siesta 802), 10-20 montage, 19 non-reference channels, 0.15-120 Hz bandwidth, fs = 256 Hz.
- IPS protocol (Fig. 1): 10 s trains, about 7 s rest, frequency increased until PPR (lower bound), then decreased from high frequency (upper bound). Eyes closed during stimulation. PPR identified by visual inspection.
- Confound control: in GGE (PPR) only data **before the first PPR** were analysed (frequency order changes after a PPR; ~30 s rest may not remove refractory effects). In GGE (no PPR) and PNES only trains up to 15 Hz (all PPRs occurred at or before 15 Hz).
- Preprocessing (MATLAB R2021a): 0.5-70 Hz band-pass for variance/ACF; then robust z-scoring with `normalize(..., 'medianiqr')` in 2-s windows (median 0, IQR 1).
- Measures:
  - Variance: moving window 2 s (512 samples), step 1 sample (`movvar`), per channel.
  - Autocorrelation function width (ACFW): same windows; ACF via `xcorr`, width in samples at half prominence of the central peak.
  - Phase: Hilbert analytic signal after zero-phase elliptic IIR band-pass (order 10, passband ripple 3, stopband attenuation 40); bands delta 1.5-4, theta 4-8, alpha 8-12, beta 13-30, gamma 30-70 Hz.
  - Cosine of relative phase (CRP; Honari et al. 2021) for all 171 channel pairs.
  - Global synchrony = |mean phase vector| over 19 channels (Kuramoto order parameter); posterior synchrony over P3, P4, T5, T6, O1, O2. Also an epoch version averaged over channels and samples.
- Statistics: per-group distributions pooled over channels, participants and 10-s epochs. Control distributions built by randomly sampling 10-s epochs from the controls. Permutation tests (10,000) of the two-sample KS statistic D (continuous measures; subsamples of 500 to avoid "everything significant"), chi-square for ACFW (discrete); pseudocount in p. 95% CI from the 2.5/97.5 percentiles of the permutation distribution. Bonferroni over 56 comparisons (p < 0.00096). Factor analysis (`factoran`, 5 factors) on CRP of the GGE (PPR) group to find the channels with the largest variance. Spectrograms (256-sample window, 128 overlap, nfft 512) to compare PPR with spontaneous seizures in 4 patients (P1, P2, P5, P6).

## Main results
- Groups did not differ in sex (chi2(3) = 3.58, p = 0.31). Ages differed (F(3,36) = 6.77, p < 0.001): GGE (PPR) younger than PNES and controls. GGE groups did not differ in ASMs, syndrome or seizure type.
- PPRs: generalized spike-wave, 0.6-28 s long. Individual ranges: lower bound 8-18 Hz, upper bound up to 50 Hz (Table 2).
- PPR and spontaneous seizure spectrograms "appear similar" by visual inspection (more delta/theta power at the transition). Power at the stimulation frequency and harmonics was seen in all groups, mostly occipital, even during PPR.
- Variance and ACFW (Table 3): all stimulation groups differ from resting controls (variance D = 0.16 GGE-PPR, 0.15 GGE-noPPR, 0.12 PNES; ACFW chi2 = 368, 227, 273). Within GGE (PPR), the pre-PPR epoch vs earlier stimulation: variance D = 0.19 [0.14, 0.25], ACFW chi2 = 44.9 [27.0, 66.3], both significant. **No significant difference between the photosensitive group and the two non-photosensitive groups.**
- Synchrony: factor analysis singled out posterior channels (P4, T6, O2, O1, P3, T5) in all bands. Global synchrony during IPS was lower than controls (most clearly gamma; e.g. GGE-PPR gamma D = 0.21); posterior synchrony was higher than controls in nearly all bands (e.g. delta D = 0.42-0.49, alpha 0.34-0.38). **No pre-PPR vs stimulation difference for global or posterior synchrony.** Single-subject examples (O1-Fz, Fig. 7) show more phase clustering near PPR in some bands.

## Claims about criticality / dynamics and the evidence behind them
- Claim: the run-up to PPR shows EWS of a critical transition (rising variance and autocorrelation, as in Scheffer et al. 2009), so PPR is a valid human proxy for seizure transitions. Evidence: pooled-distribution shift pre-PPR vs earlier trains in 10 patients; visual similarity of spectrograms.
- The authors themselves note that wider ACFW could also come from power moving to the stimulation frequency and harmonics, or from non-stationarity; they say the mechanism is hard to disentangle. So the EWS reading is not unique.
- The comparison with controls confounds "stimulation" with "different lab, different amplifier, rest vs IPS".

## Limitations and criticisms
- Stated: retrospective; no own baseline per patient (controls from another dataset at rest); large within-group heterogeneity; one IPS run per patient; frequency order not randomized; possible refractory effects; no individual frequency-specific analysis possible.
- Own: (1) Pseudo-replication: samples pooled over channels, epochs and subjects; permutation of pooled samples treats them as independent, so p-values are optimistic (subsampling 500 only partly helps). (2) The pre-PPR epoch is always the last and usually the highest-frequency train before PPR: time-on-task and stimulation-frequency effects are confounded with "closeness to transition". (3) Variance with 2-s windows and step 1 sample after median/IQR normalization in 2-s windows: the normalization window equals the variance window, so the variance mostly measures tails/outliers relative to the IQR, not absolute power. (4) The selection rule (stop at first PPR) means the pre-PPR epoch can contain sub-threshold epileptiform activity. (5) No surrogate test for synchrony; zero-lag Kuramoto/CRP on scalp EEG is inflated by volume conduction, which also explains why posterior channels look "synchronous" during a strong occipital SSVEP. (6) Age imbalance not controlled. (7) Bonferroni divisor (56) uses a count that does not match the table layout exactly (CI for "Controls vs PNES delta posterior" is inconsistent with its D); typos in Table 4.

## Relevance to this project
- This is the closest published analogue of our IPS PS vs NPS dataset and the direct template of our descriptive axis: `descriptive_analysis/summary_stats.py` already implements variance, ACFW (`acf_width`, FWHM of the normalized ACF, max lag 1 s), and a KS permutation test (`ks_permutation_test`). Our test **permutes subjects, not samples**: this is better than the paper and should be kept. Our variance is per whole epoch, theirs is a 2-s sliding window: if we want to compare numbers, add a windowed version.
- Chaos/edge axis: variance + ACFW are critical-slowing-down indicators (Scheffer 2009 note in this folder). If we interpret them that way we need to (a) remove the SSVEP lines (harmonics) before ACF, since entrainment narrows/widens the ACF; (b) compare trains of the same frequency across groups; (c) show that the change precedes the PPR and is not just the last-train effect.
- Synchrony axis: their "global/posterior synchrony" is the Kuramoto R in `synchrony_criticality/kuramoto.py`. Their finding (posterior up, global down during IPS, no PPR-specificity) is a warning: in our 5-ICA-component reconstruction zero-lag synchrony is even more inflated. Use the lag-insensitive measures (`synchrony_criticality/lag_insensitive.py`: wPLI, dwPLI, iCOH) and the occipital ROI (`config_ips.OCCIPITAL_CHANNELS` = O1, O2, P3, P4, Pz, T5, T6, close to their posterior set).
- Our data: 19-21 scalp channels, 10-s trains, no PPR epochs analysed, ICA reconstruction from 5 components (which lowers effective dimension and inflates channel correlation). Their group result "PS not different from NPS" is a realistic prior for our between-group tests.
- Copy: report pre-PPR vs earlier trains within PS when PPR times are known; use permutation CIs on D. Avoid: pooling across subjects for inference; resting controls from another lab.

## Key equations / definitions
- Analytic signal x(t) + iH[x(t)] = A(t) e^{iφ(t)}; requires narrow-band signal (Bedrosian).
- CRP_xy(t) = cos(φx(t) − φy(t)).
- z = (1/N) Σ_j e^{iθ_j}; |z| in [0, 1]. Epoch version ẑ = (1/(NS)) Σ_k Σ_j e^{iθ_{j,k}}.
- ACFW = width of the ACF central peak at half prominence (samples).

## Related papers cited that we should know
- Scheffer et al. 2009 Nature: early-warning signals for critical transitions (note in this folder).
- Maturana et al. 2020 Nat Commun: critical slowing down as a biomarker of seizure susceptibility.
- Meisel et al. 2015 PNAS: intrinsic excitability measures track antiepileptic drug action and the wake/sleep cycle.
- Kalitzin et al. 2002 IEEE TBME and Parra et al. 2003 Brain: gamma phase clustering (rPCI) anticipates PPR.
- Porciatti et al. 2000 Nat Neurosci: lack of cortical contrast gain control in photosensitive epilepsy.
- Kasteleijn-Nolst Trenité et al. 2012 Epilepsia: updated European IPS algorithm.
- Da Silva et al. 2003 Epilepsia: epilepsies as dynamical diseases (note in this folder); da Silva & Harding 2011 Epilepsy Res: transition to seizure in photosensitive epilepsy.
- Kramer et al. 2012 PNAS: seizures self-terminate via a critical transition. Jirsa et al. 2014 Brain: on the nature of seizure dynamics.
- Honari et al. 2021 NeuroImage: phase synchronization methods (CRP).
- Freestone et al. 2011 Epilepsy Behav: electrical probing of cortical excitability.
