# Brain entropy, fractal dimensions and predictability: A review of complexity measures for EEG in healthy and neuropsychiatric populations
- Lau ZJ, Pham T, Chen SHA, Makowski D, 2022, European Journal of Neuroscience 56: 5047-5069. DOI: 10.1111/ejn.15800
- Drive: https://drive.google.com/file/d/1arll4hzVmMwpE6WtSFC-wu2Igc0yX-CW/view
- Type: review
- Read: full (text, Tables 1-5, figure captions; reference list skimmed)

## Question
Give an entry-level explanation of EEG complexity measures and synthesize findings in schizophrenia, mood/anxiety disorders, neurodevelopmental/neurodegenerative disorders, lifespan and consciousness, with methodological reasons for discrepant findings.

## Data and methods
- Narrative review (no systematic search criteria stated). Taxonomy (Fig. 1):
  - Predictability, spatial dimensionality (need delay embedding): correlation dimension (D2), Lyapunov exponents (L1), Kolmogorov-Sinai entropy.
  - Predictability, temporal dimensionality (directly on the series): Higuchi FD, Katz FD, Hurst exponent (R/S, DFA), multifractal DFA.
  - Regularity, single scale: ApEn, SampEn, FuzzyEn, LZC; multiscale: MSE, MPE, MFE, refined MSE, multivariate MSE, MMSE.
- Tables 1-5 list direction of change per study and measure.

## Main results (review synthesis)
- KFD vs HFD: HFD more accurate, KFD underestimates true FD, but KFD is less sensitive to noise and more consistent at discriminating states; recommended when changes matter more than exact FD and data are short.
- DFA preferred to R/S for non-stationary biological signals. For 0.5 < alpha < 1, closer to 1 = "more complex"; for alpha > 1 higher = less complex.
- ApEn biased toward regularity; SampEn fixes this and is less length-dependent; both sensitive to m and r; FuzzyEn more stable. MSE needs long series.
- LZC is cheap, easy, applicable without preprocessing, robust for short noisy data; LZC and HFD used for anaesthesia depth.
- Schizophrenia and depression: both increases and decreases reported (symptom type, medication, onset). ADHD: lower resting complexity, mixed in tasks. Alzheimer's: consistent decrease (L1, CD, LZC, HFD, MSE), MSE tracks severity. Lifespan: inverted U (MSE, HFD). Consciousness: wake and REM > light sleep > deep sleep (LZC, HFD, SampEn, ApEn, MSE, CD); wake > anaesthesia (LZC); wake > seizures (L1, ApEn, KSE).
- Psychedelics: elevated complexity reported mainly from MRI and MEG (Schartner et al. 2017), not yet robustly in EEG at the time.
- Discussion: complexity is not randomness; high values of LZC, SampEn, CD can come from random systems. MSE (entropy falling with scale indicates randomness) and DFA may better separate structure from noise. Warns against computing many measures (fishing, cherry-picking); asks to report recording length and sampling rate. Software: NeuroKit2, antropy.

## Claims about criticality / dynamics and the evidence behind them
- Frames complexity in chaos-theory terms ("chaotic system" = unpredictable, irregular). No test of chaos or criticality; the claim "higher complexity = healthier/more conscious" is stated as the dominant but not universal view, with contrary evidence tabulated.

## Limitations and criticisms
- Authors: interpretational ambiguity (complexity vs randomness), parameter sensitivity, data length and SNR, lack of normative data, poor generalizability of ML comparisons.
- Own: no meta-analysis or effect sizes; tables count studies regardless of n, reference, montage or filter. Ignores spectral confounds: most measures listed (LZC, SampEn, HFD, KFD, DFA on raw EEG) co-vary with the 1/f slope and with alpha power, so many "complexity" differences may be power differences. Uses "chaotic" loosely; positive L1 from EEG does not establish chaos without surrogate tests. Renyi entropy and entropy production are not covered.

## Relevance to this project
- Axis: Chaos. Direct coverage of our LZ, Katz FD, MSE and DFA; no coverage of Renyi entropy or entropy production.
- Mapping and redundancy (combining this review with Fulcher 2013):
  - Regularity group (expected redundant): LZ (`compute_lempel_ziv_complexity`), MSE at fine scales (`compute_multiscale_entropy`), and Katz FD (`compute_katz_fd`) all increase with high-frequency, irregular content. On EEG they will correlate with each other and negatively with the aperiodic exponent (`compute_spectral_slope`). Keep one representative (LZ: cheapest, robust on short data) plus the MSE curve shape (coarse scales), not all three as independent evidence.
  - Long-range group: DFA on envelopes (`compute_dfa`, 1-10 s, Hardstone 2012) measures LRTC, a different time scale (seconds) from the regularity group (milliseconds). Not redundant with LZ, but related to fE/I (`compute_fei_ratio`), which is defined only where DFA > 0.6.
  - Distribution group: Renyi H2 (`compute_renyi_entropy`) is amplitude-distribution only; not in this taxonomy.
  - Irreversibility: entropy production (`compute_entropy_production`); not in this taxonomy, the only multichannel index.
- Katz FD with 12 s epochs (10 s after trim) is in the regime where the review favours KFD over HFD (short data, state discrimination).
- PS vs NPS: seizures show lower complexity (L1, ApEn, KSE); PPR epochs (spike-wave) should lower LZ/KFD. Mark PPR-containing epochs, otherwise group differences may reflect a few discharges.
- Ayahuasca: expect LZ increase (psychedelics), but control for alpha suppression, which alone raises LZ.
- EEG constraints: with 5-ICA-component reconstruction, per-channel LZ/MSE values are linear mixtures of 5 sources; channel differences partly reflect mixing weights. Average over regions; do not treat 19 channels as independent.

## Key equations / definitions
- DFA alpha: fluctuation F(n) ~ n^alpha over window size n (0.5 uncorrelated, 0.5-1 LRTC, 1.5 Brownian).
- KSE = sum of positive Lyapunov exponents (Pesin).

## Related papers cited that we should know
- Costa, Goldberger & Peng 2002/2005: multiscale entropy.
- Richman & Moorman 2000: sample entropy; Chen W et al. 2009: fuzzy entropy.
- Esteller et al. 2001; Castiglioni 2010: Katz vs Higuchi FD comparisons.
- Higuchi 1988: HFD; Katz 1988 (our compute_katz_fd reference).
- Peng et al. 1995; Hardstone et al. 2012: DFA.
- Kantelhardt et al. 2002; Ihlen 2012: MF-DFA.
- Schartner et al. 2015, 2017: LZ under anaesthesia and psychedelics (MEG).
- Zhang et al. 2001: LZC for anaesthesia depth.
- Kannathal et al. 2005: entropies for epilepsy detection.
- Makowski et al. 2021: NeuroKit2 (our backend); Vallat 2021: antropy.
- de la Torre-Luque et al. 2016: optimum variability vs randomness.
