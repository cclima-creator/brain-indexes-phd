# Determining states of consciousness in the electroencephalogram based on spectral, complexity, and criticality features
- Walter N, Hinterberger T (2022). Neuroscience of Consciousness 2022: niac008 (article number from the citation in Irrmischer et al. 2026; DOI not printed in the extracted text).
- Drive: https://drive.google.com/file/d/1oQaH2uoZ0VG-Ix9emHpTfyXrZl8c7w7d/view
- Type: empirical (64-ch EEG, expert meditators)
- Read: full main text, tables 1-3, figure captions and references. Equations were garbled in extraction (symbols lost); supplementary figures/tables not included.

## Question
Do criticality (DFA, avalanche scaling exponent), complexity (multiscale sample entropy, Higuchi FD) and spectral features distinguish meditation states, and which discriminates best?

## Data and methods
- n = 30 experienced meditators (mean age 47, 11 F; ≥5 years or >1000 h practice; mean 20 years, 6498 h). One session: rest eyes open 5 min, rest eyes closed 5 min, reading 5 min, then three 2-min meditations with eyes closed: presence monitoring, thoughtless emptiness, focused attention (Travis & Shear categories).
- EEG: 64 channels, 250 Hz, DC-70 Hz, 50 Hz notch; detrending; linear regression EOG correction. No ICA mentioned; reference not stated.
- PSD: FFT bands delta 1-3.5, theta 4-7.5, alpha1 8-10, alpha2 10.5-12, beta1 12.5-15, beta2 15.5-25, gamma 25.5-45, global 1-45 Hz.
- HFD (Higuchi) with k_max = 5 (saturation point).
- Avalanches: NCC toolbox (Marshall et al. 2016); z-score per electrode, threshold ±1.5 SD (Shriki 2013), positive and negative excursions as events; time bin written as "Δt = 5s" (ambiguous in the text, plausibly 5 samples = 20 ms at 250 Hz; not clarified); avalanche = contiguous active bins bounded by silent bins. Only the scaling exponent of ⟨S⟩(T), 1/σνz ("SNZ"), estimated by weighted least squares, is reported. No τ, α, no Clauset tests, no DCC, no branching ratio.
- MSE: Costa 2005, m = 2, r = 0.2·SD, scale factors 1, 3, 5, 7, 10, 20, over 5 s windows.
- DFA: Colombo et al. 2016 algorithm, detrending order 2, 50 automatically chosen box sizes, non-overlapping boxes. Applied apparently to the broadband signal itself (not to band amplitude envelopes; the text does not mention filtering or Hilbert envelopes), fit range not stated.
- Stats: Kruskal-Wallis across conditions; per-electrode Cohen's d; paired t-tests on effect sizes; FDR across 17 features x 8 comparisons (they write 153 variables); Spearman correlations between features (median across participants); PLS regression (SIMPLS, 10 components) per feature and comparison, scores submitted to ROC, AUC reported as "accuracy". No surrogates.

## Main results
- Kruskal-Wallis significant (p < 0.001) for SE at scales 1, 7, 10, 20, DFA (χ² = 43.17) and SNZ (χ² = 53.42); delta and alpha1 PSD also significant.
- Eyes open vs closed: higher SE (sf1 d = 1.47; sf10 d = 0.93), higher DFA (d = 0.73), lower SNZ (d = -0.96).
- All meditations vs eyes closed: **lower DFA** (presence d = -0.49; emptiness d = -0.37; focused attention d = -0.28). Emptiness and focused attention: higher complexity (HFD d = 0.23; SE sf1 d = 0.61 for FA). Focused attention: lower SNZ (d = -0.26 vs EC; -0.32 vs presence); reading also low SNZ; FA increased gamma (d = 0.32).
- SNZ negatively correlated with SE, DFA α and HFD in every condition; DFA negatively correlated with alpha1/alpha2 power.
- Discrimination (AUC): gamma 0.83-0.98, global PSD 0.78-0.96, SE 0.86-0.90 between meditations, HFD 0.73-0.75, DFA 0.74-0.77.

## Claims about criticality and the evidence
- Claim: meditation reduces LRTC (shift to subcritical, as in Irrmischer 2018), focused attention lowers the critical exponent (subcritical, as in Fagerholm 2015). Evidence: small effect sizes on DFA and SNZ; 1/σνz "lowest" read against a theoretical critical value (Fig. 3 dashed line, Wilting & Priesemann 2019).
- Important negative finding: SNZ correlates negatively with DFA, SE and HFD, so "complexity", "LRTC" and "avalanche criticality" do not move together; the authors warn that equating stronger LRTC with closer-to-criticality requires caution.

## Limitations and criticisms
- Authors: no trait measures; proficiency ≠ duration; consciousness treated as a global, one-dimensional correlate.
- Own: (1) Fixed condition order (rest, reading, then meditations), so time-on-task, drowsiness and electrode drift are confounded with condition. (2) 2-min meditation segments are too short for DFA beyond ~12 s windows and for reliable avalanche exponents. (3) Gamma "best discriminator" in 64-ch scalp EEG with only EOG regression is very likely muscle (EMG) contamination; eyes open vs closed and reading involve eye/muscle differences. (4) Avalanche analysis reports only one exponent fitted by weighted least squares, no power-law test, ambiguous bin size; interpreting its decrease as subcritical is unsupported. (5) DFA on raw broadband EEG (not envelopes) measures something closer to the spectral slope, which explains its negative correlation with alpha power. (6) "Accuracy" = in-sample AUC of PLS scores without cross-validation, so it is inflated. (7) Mixing per-electrode d's and t-tests across participants is statistically unusual.

## Relevance to this project
- Axes: Avalanches (1/σνz), LRTC/Synchrony (DFA), Chaos/complexity (MSE, HFD), Power (PSD).
- Repo: `avalanche_criticality/power_law.third_exponent` and `dcc` give 1/σνz with a proper fit range and DCC, so we can do better than WLS-only; `compute_multiscale_entropy` (our r = 0.15, scales 1-20, MSEn) differs from their r = 0.2 and scales {1,3,5,7,10,20}; `compute_dfa` works on band envelopes (Hardstone), not on raw signal, so values are not comparable with theirs. HFD is not in our set (we have Katz FD).
- Ayahuasca vs placebo: meditation and psychedelics are both reported to lower DFA (this paper; Irrmischer 2018; Irrmischer 2026 DMT), so a DFA decrease under ayahuasca would not be psychedelic-specific; it may reflect reduced alpha power/absorption. Use this paper as a warning that avalanche exponent, LRTC and entropy can move in opposite directions; report all four axes rather than a single "criticality" score. Gamma effects in our ayahuasca data must be checked for EMG (jaw tension, nausea/vomiting are frequent under ayahuasca).
- PS vs NPS: little direct relevance; the short-segment problem (2 min) is analogous to our short IPS trains, where DFA and avalanche exponents are unreliable.
- EEG constraints: they used 64 channels; with 19 channels the avalanche size range is tiny and 1/σνz estimates will be very noisy.

## Key equations / definitions
- ⟨S⟩(T) ∝ T^{1/σνz} ("SNZ"); DFA F(n) ∝ n^α with polynomial detrending order 2; SampEn(m, r, N) = -ln(A/B); HFD = slope of log L(k) vs log(1/k).

## Related papers cited that we should know
- Irrmischer et al. 2018 Hum Brain Mapp: focused-attention meditation suppresses LRTC.
- Fagerholm et al. 2015 J Neurosci: focused attention incurs subcritical cascades.
- Dürschmid et al. 2020 PLoS One: self-regulated critical dynamics in MEG (exponent toward -1.5 during meditation).
- Marshall et al. 2016 Front Physiol: NCC toolbox.
- Timme et al. 2016 Front Physiol: criticality maximises complexity in neural tissue.
- Colombo et al. 2016 Front Physiol: LRTC and insomnia (DFA implementation).
- Mediano et al. 2021 PRL: decomposing spectral and phasic differences in nonlinear features.
- Tomen, Rotermund & Ernst 2014 Front Syst Neurosci: marginally subcritical dynamics under attention.
- Destexhe & Touboul 2021 eNeuro; Beggs & Timme 2012 Front Physiol; Wilting & Priesemann 2019: critiques/reviews.
