# Altered cortical synchronization in photosensitive idiopathic generalized epilepsy
- Benedetto A, et al. (2026; author initials in the contributions: R.C., G.S., A.B., C.S., F.T.; Neurology, Novara, Italy). Epilepsia. DOI: 10.1002/epi.70425. PMC13768895. Source: PubMed Central full text; not on the author's Drive.
- Type: empirical (SSVEP under clinical xenon IPS, patients vs healthy subjects)
- Read: full main text, Table 1, figure captions; Supplementary Figures S1-S3 (including all resting-state results) not read.

## Question
Do photosensitive IGE patients show altered amplitude and phase precision of steady-state responses to rhythmic flashes, even without PPR, and altered resting activity?

## Data and methods
- 15 patients with IGE + PPR (12 F, 28.3 ± 8.0 y; 9 JME, 1 EMA; 14 seizure-free; 12/15 on ASMs: VPA, LTG, TPM, CLB, PB, LEV); PPR confirmed on routine IPS the same day; 4 posterior (type II), 11 widespread (III-IV). Table 1 lists each patient's photosensitivity range (e.g. 8-20, 10-25, 8-60 Hz) and PPR eye state per frequency. 21 age/sex-matched healthy subjects (17 F, 25.6 ± 6.3 y). Final n per condition differs (patients: 9 eyes open; 13-15 eyes closed; 9 resting).
- Recording: only 5 electrodes (Oz, Pz, C3, C4, Fz); all analyses on Oz referenced to Pz; 10 kHz, 1-1000 Hz.
- Stimulation: Nihon-Kohden xenon lamp, 25 cm from nasion, 20-µs flashes of 0.64 J; 8 and 16 Hz; eyes open and closed blocks; many brief trains: 3 s on, ~1 s off, ITI 4 ± 0.7 s; ~73 ± 21 artefact-free trials per participant. Online rejection of trials with ocular, EMG or epileptiform artefacts.
- Flash artefact removal: high-pass at 4x stimulation frequency, peaks > 5 SD, 2.8-ms windows replaced by Gaussian noise with local mean/SD (Hoffmann method).
- Analysis window 0.5-3 s (steady-state). Evoked power = FFT of trial average; induced = average of single-trial FFT power. f0 and first harmonic f1; dB spectrum 0-35 Hz, frequency-wise FDR (q = 0.05). Three-way linear model (group x eyes x frequency), Satterthwaite. Normalisation controls: divide by eyes-closed post-stimulus alpha (7-13 Hz) power or by broadband post-stimulus scalar. Time-domain trial energy (variance). ITPC at f0 (Hilbert, ±1 Hz band), mean over 0.5-3 s.

## Main results
- Evoked f0: patients marginally higher (F = 3.89, p = 0.051); evoked f1 higher (F = 7.73, p = 0.006). Evoked broadband energy 0-35 Hz higher in patients (F = 33.17, p < 0.001); eyes closed > open.
- Induced f0 higher (F = 7.83, p = 0.005), f1 higher (F = 14.91, p < 0.001), group x eye interaction for f1 (p = 0.046, larger with eyes closed).
- Frequency-wise: group effect widespread across 0-35 Hz EXCEPT the alpha range (~8-12 Hz).
- Effect size larger for induced (partial eta2 = 0.206) than evoked (0.09).
- ITPC at f0 lower in patients in all conditions (F = 9.21, p = 0.002): stronger but less phase-consistent responses.
- Trial energy (variance) higher in patients (F = 15.64, p < 0.001). Normalised spectra still higher in patients (mostly > 4 Hz).
- Resting (supplement, summarised in text): higher broadband power and greater variability of individual alpha-peak frequency in patients.

## Claims about criticality / dynamics and the evidence behind them
- Claim: photosensitive IGE = "strong but temporally unstable" activity - increased excitability with impaired temporal precision; "enhanced ongoing network reverberations"; an "early stage of network instability" predisposing to paroxysm. Evidence: induced > evoked group effects; lower ITPC; higher variance.
- Cites desynchronisation preceding hypersynchrony in focal seizures, and Kalitzin's phase clustering (increase in harmonics during PPR) - their result (lower ITPC before/without PPR) goes in the opposite direction to the phase-clustering-before-PPR idea, at the fundamental frequency.

## Limitations and criticisms
- Stated: single channel (Oz-Pz bipolar) so no network claims; ASMs; IGE only; group differences in stimulation cannot be separated from baseline spectral differences.
- Own: (1) bipolar Oz-Pz and a broadband group difference could reflect skull/scalp or amplifier-independent amplitude differences (normalisation helps but does not remove). (2) Lower ITPC with higher induced power is also what one expects if patients have larger ongoing non-phase-locked activity (e.g. higher alpha/beta) superimposed on a similar evoked response - ITPC falls when noise power rises; ITPC is not independent of SNR. (3) Small, unequal n per condition (9 patients eyes open). (4) Variance increase is also a classic early-warning indicator; the paper does not compute autocorrelation, so it cannot separate rising variance from slowing.

## Relevance to this project
- Power axis: predicts PS > NPS broadband power during IPS outside the alpha band, and larger induced than evoked differences. Compute both evoked (trial-averaged) and induced power per flash frequency if our IPS trains allow trial segmentation; with clinical 10-s trains, only a few "trials" per frequency exist (their main criticism of Timar 2025).
- Synchrony axis: ITPC/phase locking to the flash is predicted to be LOWER in PS - a counter-intuitive, testable prediction for our data (photic-driving phase locking per frequency; Kuramoto-type order parameter across trains). Contrast with Parra/Kalitzin (higher gamma phase clustering just before PPR): the two can coexist (lower locking at f0 overall, higher clustering in harmonics right before a PPR).
- Chaos/criticality axes: higher variance and less temporal precision fit a system closer to an instability (larger fluctuations). Vranic-Peters 2024 (in dynamical-systems-brain) showed variance and ACF width rising before PPR; combine with this paper to define our early-warning analyses. Caution: variance rises also from noise-level changes - use surrogate/null models (criticality-literature skill).
- Alpha: no group difference in alpha band during IPS here, but resting alpha-peak frequency variability higher; compare Vaudano 2017 (higher resting alpha power in PS). For our eyes-closed epochs measure alpha peak frequency variability over time as a simple index.
- Note eyes-closed condition increases group differences (f1 induced), consistent with eye-closure sensitivity.

## Key equations / definitions
- ITPC(tau) = | (1/n) sum_j exp(i phi_j(tau)) |, phi from Hilbert transform in f0 ± 1 Hz.
- Trial energy E = sum_t (x_t - mean x)^2.

## Related papers cited that we should know
- Timar et al. 2025 Epilepsia (note in this folder) - network connectivity by PPR type.
- Vranic-Peters et al. 2023/2024 - phase coherence variable across individuals and proximity to paroxysms (note in dynamical-systems-brain).
- Kalitzin et al. - phase clustering as excitability measure; increased harmonic phase synchronisation during PPR.
- Bauer et al. - higher phase coherence in drug-free JME (SSVEP).
- Strigaro et al. - paired-flash VEP hyperexcitability; Brinciotti et al.; Lee et al. - enhanced VEPs.
- Porciatti et al. 2000 (note in this folder).
- Bhagat et al. - entropy of visual responses in epilepsy.
