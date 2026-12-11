# Irregular spiking of pyramidal neurons organizes as scale-invariant neuronal avalanches in the awake state
- Timothy Bellay, Andreas Klaus, Saurav Seshadri, Dietmar Plenz, 2015, eLife 4:e07224. DOI: 10.7554/eLife.07224
- Drive: not on Drive (full text via Undermind, cite key Bel15)
- Type: empirical (2-photon calcium imaging in vivo + organotypic cultures)
- Read: full (main text, methods, figures; supplementary figures only as referenced in text)

## Question
Do irregularly firing single L2/3 pyramidal neurons (PNs) organise into neuronal avalanches at the group level, and does this depend on state (awake vs isoflurane)?

## Data and methods
- In vivo: YC2.60 in L2/3 PNs of rats (in utero electroporation), head-restrained 2-photon imaging, depth ~270 ± 50 µm, field 0.15 ± 0.05 mm², 15–30 active PNs per recording (~10% of PNs in plane). Main set 6 rats, 38 recordings at frame Δt = 250 ms; second set 6 rats, 19 recordings at 167 or 88 ms. 10–15 min each.
- States in the same animals: anaesthesia (AN, 1–2% isoflurane), waking (WK, 5–20 min after shut-off), awake (AW, > 20 min).
- In vitro: organotypic cortex–VTA co-cultures, 129 movies / 35 cultures (15–80 ROIs), PTX (n = 8), DNQX/AP5 (n = 6); GCaMP3 9 cultures.
- Event inference: ratiometric ΔR/R → fast non-negative deconvolution (OOPSI) → firing-rate-like λ; linear to AP counts up to 28 Hz (cell-attached calibration n = 8). ROIs with λ_avg < 0.016 (< ~1 AP/min) excluded.
- Threshold λ_thr varied; analyses at λ_thr maximising number of clusters.
- Avalanche (cluster): active ROIs in a frame, concatenated over consecutive non-empty frames; size s = Σλ normalised by Λ = N·λ_pop,avg (size by count gives same, R² = 0.98). Alternative: threshold the population vector λ_pop.
- Fit: truncated power law on [s_min, Λ], exponent by **minimum KS distance** (not MLE); LLR power law vs **exponential only**, p via erfc (Clauset-style).
- Null: shuffle λ time series (independent neurons); rate-preserved shuffling for λ_pop.
- σ = descendants/ancestors between successive bins.

## Main results
- AW: size power law over ~2 decades, **α = 1.63 ± 0.13** (88 ms data); LLR 25.7–201.4 vs exponential, p < 0.003 (10/10). Cutoff at Λ (stronger at coarse bins and high thresholds).
- Lifetime exponents: 1.7 ± 0.1 (250 ms), 1.9 ± 0.2 (167 ms), 2.2 ± 0.2 (88 ms); LLR 100.4–344.1, p < 0.001. Exponent depends on frame rate.
- σ covaries with α; α ≈ −1.5 ↔ σ ≈ 1; overall σ **slightly below 1** (attributed to small groups). Size–lifetime scaling and waveform collapse "consistent with criticality" (no numbers in main text).
- Shuffled: exponential better in 7/10 (LLR −66.6 to −6.9, p < 0.05).
- AW → WK → AN: progressive deviation from power law (ANOVA p < 0.05; λ_pop method p < 0.01); AN slightly bimodal with excess of large clusters. Single-cell firing irregular (exponential-like IEIs) and mean pairwise correlations unchanged across states — avalanche organisation is invisible at single-cell/pair level.
- In vitro: avalanches under ACSF, destroyed by PTX or DNQX/AP5 (E/I dependence).

## Claims and evidence
Awake L2/3 PN groups show five hallmarks (size ≈ −1.5, σ ≈ 1, threshold robustness, lifetime ≈ −2, size–lifetime scaling) → awake cortex near/at criticality; anaesthesia moves it away. Authors concede the exact distance to criticality is unknown.

## Limitations and criticisms
- Stated: ~10% sampling, small field (finite size), slow imaging (88–250 ms bins), indirect spike inference, L2/3 PNs only.
- Own: exponent and lifetime slope depend on Δt (classic bin dependence; Priesemann 2009/2014); KS-min fit and only exponential as alternative; σ slightly < 1 is also what a reverberating regime (m ~ 0.98) would give under subsampling (Wilting & Priesemann). Shuffle null does not test time-varying common drive.

## Relevance to this project
- Axis Avalanches: state dependence (awake vs anaesthesia) of avalanche statistics with unchanged single-channel irregularity — analogous question to ayahuasca vs placebo. Shows the value of choosing the threshold that maximises the number of avalanches and of checking threshold robustness (our `divergence_threshold` / threshold sweep). Exponent bin-dependence warns against comparing groups at different effective bins.

## Key equations
P_α(s) = c s^α on [s_min, s_max], c = (α+1)/(s_max^(α+1) − s_min^(α+1)); α̂ = argmin D_KS; LLR = l(α|x) − l(γ|x), exponential alternative.

## Related papers cited that we should know
Petermann 2009 PNAS (avalanches in awake monkeys); Priesemann 2014 (subsampled spikes in vivo); Shew 2009; Klaus 2011 (statistical analyses); Hahn 2010.
