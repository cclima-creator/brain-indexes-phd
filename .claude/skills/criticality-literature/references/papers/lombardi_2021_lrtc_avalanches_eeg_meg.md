# Long-range temporal correlations in the broadband resting state activity of the human brain revealed by neuronal avalanches
- Fabrizio Lombardi, Oren Shriki, Hans J. Herrmann, Lucilla de Arcangelis, 2021, Neurocomputing 461:657–666. DOI: 10.1016/j.neucom.2020.05.126
- Drive: https://drive.google.com/file/d/12D9AOxRjIyqkX4Pf9jT7bx_RCUlILA1a/view
- Type: empirical (EEG + MEG) / method
- Read: full main text and figure captions; reference list partly read.

## Question
Can LRTC in broadband resting activity be measured by applying DFA to the sequence of avalanche sizes, and how do avalanche statistics depend on threshold h and bin Δt in EEG and MEG?

## Data and methods
- MEG: 3 healthy female participants, 40 min eyes closed, 600 Hz, 1–150 Hz band-pass, 60 Hz notch, 273 axial gradiometers (2 removed); sensor-level analysis.
- EEG: 6 right-handed healthy volunteers, 3 min eyes closed, 500 Hz, 64 gel electrodes (62 analysed), 10/20 system, linked-ears reference. Preprocessing: high-pass 1 Hz, adaptive line-noise filter, Artifact Subspace Reconstruction, average re-reference, low-pass 60 Hz, ICA with automatic removal of ocular, muscle and cardiac ICs.
- Events: threshold h = n·SD on each sensor, **positive and negative** excursions; one event at the most extreme point of each excursion.
- Avalanches: raster binned at Δt = multiple of the sampling period (T_meg = 1.67 ms, T_eeg = 4 ms); avalanche = consecutive bins with ≥1 event, ending with an empty bin (fixed grid). Size = number of events.
- Size exponent τ: fitted over a restricted range excluding the exponential cutoff ("exponent ± error on fit"; fit method not specified in detail; they mention least-squares or ML estimates give higher values than data collapse). Ranges: MEG [1,40] at Δt = 1.67 ms, [1,50] otherwise, single subject [1,30]; EEG s < 20, single subject [1,20].
- Finite-size scaling in h: P(s) = s^(−τ) f(h^b s); τ and b obtained by visual data collapse.
- DFA on the sequence of avalanche sizes (index = avalanche order, not time): integrated demeaned series, boxes of n avalanches, linear detrending, F(n) ∝ n^a. Box range not stated in the text.
- Surrogates: shuffled avalanche-size sequences (a ≈ 0.5); t-test p < 0.05.

## Main results
- MEG, Δt = 3.3 ms: power law with exponential cutoff; cutoff shifts with h; collapse with τ = 1.15, b = 1.5 (h range in Fig. 2). τ decreases with Δt: 1.52 ± 0.02 (Δt = 1.67 ms) to 1.25 ± 0.02 (8.3 ms) at h = 3 SD; single subject 1.62 → 1.36.
- EEG: τ more sensitive to h than in MEG; τ = 1.53 ± 0.04 at h = 2.8 SD, increasing with h; collapse only for h > 3.4 SD, with τ = 1.85, b = 1.5. At h = 3 SD τ decreases with Δt: 1.70 ± 0.04 (4 ms) to 1.36 ± 0.02 (20 ms); single subject 1.56 → 1.20.
- DFA of avalanche sizes, MEG: a ≈ 0.70–0.72 independent of Δt (0.7239 at 1.67 ms; 0.6963 at 8.3 ms); decreases with h (0.7150 at 2.8 SD to 0.6076 at 4.4 SD); overall 0.67 ± 0.05; surrogates 0.5011 ± 0.0082.
- DFA, EEG: a ≈ 0.70 (0.7032 at 4 ms; 0.6728 at 20 ms); h from 2.6 to 4.0 SD gives 0.7275 to 0.6666; all > surrogates (p < 0.05).
- EEG has larger τ and smaller a than MEG → suggested anti-correlation between τ and a (not testable with n = 9).

## Claims about criticality and the evidence
- Power laws alone are not sufficient (could arise from superposition of uncorrelated processes; time-varying drive, Priesemann & Shriki 2018); LRTC among avalanches support genuine criticality.
- LRTC exponent is invariant to coarse-graining (Δt), "as in systems at criticality".
- Approach works on short (3-min) EEG.

## Limitations and criticisms
- Authors: small cohorts (3 MEG, 6 EEG); τ depends on Δt and h; τ–a relation unconfirmed.
- Own: DFA on avalanche order index mixes inter-avalanche waiting times; a > 0.5 in avalanche sizes can arise from slow amplitude modulation of the signal (e.g., alpha waxing and waning, non-stationary drive) without criticality — the shuffle surrogate only tests for any temporal dependence, not for criticality. No MLE/GoF/LR on size distributions; data collapse by eye. Sensor-level EEG with volume conduction. The robustness of a to Δt is expected if a mainly reflects slow envelope fluctuations.

## Relevance to this project
- Axis: Avalanches (and LRTC link to the Chaos/LRTC indices).
- Directly comparable to our setting (resting EEG, scalp, ICA-cleaned). Use it as reference values: at h = 3 SD and Δt = 4–20 ms, τ ≈ 1.7–1.36 (pooled EEG). Our `binarize` (`mode="peak"`, `thresh_type="both"`) matches their event definition.
- Threshold: they find EEG τ depends on h below ~3.4 SD. Our IPS thresholds (1.5 SD PS, 2.0 SD NPS) are well below their range (2.6–4.0 SD): expect strong h-dependence; using different h per group will create group differences in τ and cutoff by construction. Add a common-threshold sensitivity analysis (e.g., 2.5, 3.0, 3.5 SD).
- Bin: they show τ decreases with Δt (1.70 → 1.36 for 4 → 20 ms). Our default 8 ms (`max_iei_s=0.008`) is in that range; report τ(Δt) curves, not a single bin.
- Avalanche definition: they use fixed-grid bins; `detect_avalanches` uses an IEI ≤ bin rule. Not identical; mention.
- New index to consider: DFA of the avalanche-size sequence (not in the repo). Could reuse `compute_dfa` on `sizes` ordered in time per subject, with a shuffle surrogate, but the number of avalanches per subject in short IPS blocks may be too small for DFA.
- With 19 channels the cutoff comes earlier than with 62 EEG channels, shrinking the fit range below their s < 20.

## Key equations / definitions
- Event = extreme point of each excursion beyond ±h, h = n·SD.
- Finite-size scaling: P(s) = s^(−τ) f(h^b s).
- DFA: I(k) = Σ_{i≤k}(s_i − ⟨s⟩); F(n) = sqrt(Σ_k [I(k) − I_n(k)]² / N) ∝ n^a.

## Related papers cited that we should know
- Shriki et al. 2013 — avalanches in resting MEG (event detection used here).
- Palva et al. 2013 — LRTC and avalanche exponents correlate with behavioural scaling.
- Linkenkaer-Hansen et al. 2001 — LRTC in oscillation envelopes.
- Priesemann & Shriki 2018 — time-varying external drive can produce power-law avalanches.
- Corominas-Murtra, Hanel, Thurner 2015 — scaling through history-dependent processes (power laws from uncorrelated processes).
- dalla Porta & Copelli 2019 — avalanches and LRTC at the onset of collective oscillations; varying exponents mimic M/EEG.
- Peng et al. 1994 — DFA.
