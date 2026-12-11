# Decline of long-range temporal correlations in the human brain during sustained wakefulness
- Christian Meisel, Kimberlyn Bailey, Peter Achermann, Dietmar Plenz, 2017, Scientific Reports 7:11825. DOI: 10.1038/s41598-017-12140-w
- Source: Undermind (cite key Mei17); the PDF read is the arXiv preprint arXiv:1706.03835v1 — check numbers against the published version
- Type: empirical (scalp EEG)
- Read: full preprint (25 pages) via Undermind full-text reader
- Reading list: Wilting & Priesemann 2019, ref #52

## Question
Do LRTC of resting EEG oscillations change across 40 h of sustained wakefulness, and recover after sleep?

## Data and methods
- 8 healthy young men; EEG every 3 h over 40 h (14 sessions) + 1 after recovery sleep. 27 channels (extended 10-20), 256 Hz, 0.16-70 Hz; artifact-free eyes-open data, average reference, 20-s segments.
- Bands theta 4-8, alpha 8-12, "beta" 12-30 Hz; 3rd-order zero-phase Butterworth; Hilbert envelope.
- LRTC: envelope lag-1 autocorrelation; DFA with windows 16-4096 samples (0.0625-16 s), detrending orders 1-10 (DFA-4 main), fit range 2-16 s chosen after DFA of 100 filtered white-noise segments to avoid the filter-induced kink.
- Power with 4-s Hanning FFT. ANOVA, t-tests, regression. Control for power confound: restrict to channels without significant power change.

## Main results
- Alpha-envelope autocorrelation and DFA exponents decreased from early (0-6 h) to late (33-39 h) wake (p < 0.05; significant for DFA orders ≥ 3) and increased after recovery sleep. Exact exponent means not given in the text read.
- Theta (r = 0.80) and beta (r = 0.62) power increased with time awake; alpha power did not (r = 0.15, p = 0.61). Theta/beta DFA changes disappeared when channels with power changes were excluded; alpha decline persisted (87/189 channel-sessions).
- Alpha decline strongest frontal and parieto-occipital.

## Claims about criticality / dynamics and the evidence behind them
LRTC as a marker of near-critical dynamics; their decline with sleep pressure parallels fading avalanche/synchronization signatures (Meisel 2013) and supports sleep as restoring critical dynamics. Criticality not measured directly.

## Limitations and criticisms
- Authors: power/SNR changes bias LRTC; filtering creates short-range correlations; short segments limit PSD estimates.
- Own: n = 8; 20-s segments cap DFA at 16 s; LRTC decline could reflect any loss of slow modulation (e.g., microsleeps, vigilance fluctuations) rather than distance to criticality.

## Relevance to this project
- Best scalp-EEG template for our DFA: average reference, zero-phase Butterworth + Hilbert envelope, fit range set by filtered-white-noise check, control for power changes. Copy the white-noise calibration for `compute_dfa` and report the power confound (crucial for ayahuasca alpha reduction and IPS-driven power changes).
- Vigilance/time-of-day is a confound for state comparisons (ayahuasca session length; PS vs NPS recording times).

## Key equations / definitions
- ACF(s) = Σ (x_t − µ)(x_{t+s} − µ)/v; F(t) ∝ t^α.

## Related papers cited that we should know
- Linkenkaer-Hansen et al. 2001 — LRTC in oscillations (note linkenkaerhansen_2001).
- Hardstone et al. 2012 — DFA tutorial.
- Meisel et al. 2013 — fading signatures of critical dynamics during sustained wakefulness.
- Finelli et al. 2000 — EEG markers of sleep homeostasis (data source).
