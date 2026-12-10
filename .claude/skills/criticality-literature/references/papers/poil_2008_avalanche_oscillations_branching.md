# Avalanche Dynamics of Human Brain Oscillations: Relation to Critical Branching Processes and Temporal Correlations
- Simon-Shlomo Poil, Arjen van Ooyen, Klaus Linkenkaer-Hansen, 2008, Human Brain Mapping 29:770–777. DOI: 10.1002/hbm.20590
- Drive: https://drive.google.com/file/d/1obr1mcCWBHoRUyF_pS6d6L14cNGOn8EW/view
- Type: empirical (MEG) + model (branching process)
- Read: full (8 pages incl. references).

## Question
Do alpha-oscillation bursts in resting MEG have the temporal structure of avalanches in a critical branching process, and can a branching process explain the long-range temporal correlations (LRTC) of oscillation amplitude?

## Data and methods
- MEG: 13 healthy subjects (20–30 y, 2 females), 20 min eyes-closed rest; 20 data sets (some subjects recorded 2–4 times) but statistics use one recording per subject. 11 sets with 122 planar gradiometers, 9 with 204. Sampled 900 Hz, decimated to 300 Hz, passband 0.1–100 Hz (6th-order Butterworth). 4 channels with largest mean amplitude in parietal and in right sensorimotor regions per subject; exponents averaged over the 4 channels.
- Band and envelope: 8–13 Hz FIR (Hamming window, order 90) + Hilbert amplitude envelope.
- PSD: Welch, Hanning window, log-binned 10 bins/decade.
- DFA (Peng 1994) on the envelope; fit range 1–20 s.
- Oscillation-burst "avalanche" life-time: threshold = **median** of the envelope per channel; life-time = time above threshold. PDF with log bins (10/decade). Power law fitted by **least squares** in 153–893 ms (range chosen by visual inspection). Threshold varied by ±20% and more (one-way ANOVA).
- Reference: 20-min empty-room recording analysed identically.
- Model: Galton–Watson-type branching process, each unit active one step, non-interacting branches; branching ratio r = Σ k p(k) with p(0), p(1), p(2) chosen (e.g., 0.5, 0, 0.5 → r = 1); avalanche starts from one unit, ends when no unit active or at 10,000 activations (cutoff). 10 processes × 10^6 avalanches per r (r = 0.9, 1.0, 1.1).
- Statistics: two-tailed t-test, Pearson correlation, mean ± SEM, n = 13.

## Main results
- Model: critical process life-time exponent s = 1.54 ± 0.00 on short life-times; s drops towards 1.03 if p(0) decreases towards 0.05 (so the short-time exponent of a critical process ranges ~1.0–1.6; analytic asymptotic value is 2, Harris). Sub- and supercritical fitted in the same range: s = 2.00 and 1.93. PSD β: critical 1.80, sub 1.50, super 1.71, but correlations only up to the longest avalanche.
- MEG: power-law life-time distributions, s = 1.99 ± 0.06 (right sensorimotor) vs 1.29 ± 0.06 (parietal), p < 0.005. Exponent insensitive to threshold within ±20% of the median. No correlation between median amplitude and s.
- PSD of envelope: β = 0.47 ± 0.07 (sensorimotor), 0.56 ± 0.05 (parietal). DFA (1–20 s): α = 0.78 ± 0.02 (sensorimotor), 0.83 ± 0.01 (parietal); empty room near-flat spectrum.
- Life-time exponent and DFA exponent correlate negatively: r = −0.77, p < 0.002 (sensorimotor); r = −0.45, p = 0.12 (parietal).
- Longest bursts are 1–2 orders of magnitude shorter than the LRTC time scales.

## Claims about criticality and the evidence
- Short time scales (< ~1 s): alpha bursts resemble a critical branching process (s in 1.3–2.0 vs ~1.5 in the model).
- Long time scales (1–20 s): a simple branching process cannot produce LRTC beyond the longest avalanche; LRTC need other mechanisms (subcortical modulation, plasticity, infraslow excitability).
- Proposed: life-time exponent as a clinical biomarker.

## Limitations and criticisms
- Authors: burst boundaries are ambiguous; the model lacks mechanisms for long-range correlations.
- Own: least-squares fit in a visually chosen range (no MLE, no GoF, no alternatives). The upper value s ≈ 2 is close to the subcritical model value (authors note it), so the comparison does not discriminate critical from subcritical. Median threshold on an amplitude envelope: life-times of a band-passed Gaussian noise envelope also have a characteristic shape set by filter bandwidth; no filtered-noise surrogate for life-times (only empty-room). The "1/f" at > ~1 Hz is partly a filter effect (authors note). Sensor-level MEG with 4 channels per region; n = 13.

## Relevance to this project
- Axes: Avalanches (temporal "burst" avalanches on one channel) and Synchrony/LRTC (DFA).
- No implementation in the repo of burst life-time statistics. If added: median threshold per channel on band envelope, log-binned PDF, but fit with MLE + range test from `power_law.py`, and compare with band-passed noise surrogates.
- DFA: our `edge_of_chaos/chaos_indexes.compute_dfa` fits 1–10 s (config `DFA_FIT_S`), Poil used 1–20 s on 20-min recordings. Upper limit should stay ≤ N/10 (as in `dfa_windows`). Our recordings are shorter; report the actual fit range per subject.
- Filters: Poil used an FIR (Hamming, order 90 at 300 Hz); we use 4th-order zero-phase Butterworth (`FILTER_ORDER = 4`). The filter sets the shortest correlation time of the envelope; the lower DFA window (1 s) must be well above it (Hardstone 2012).
- `CONCATENATE_EPOCHS = True`: DFA and burst life-times on concatenated non-contiguous epochs introduce artificial jumps; for IPS stimulation blocks, prefer per-block computation or ensure epochs are contiguous.
- Volume conduction / 5-IC reconstruction: alpha envelope at neighbouring scalp sites is largely shared, so channel-wise exponents are not independent; use region averages as Poil did.

## Key equations / definitions
- Branching ratio r = Σ_k k p(k); critical r = 1.
- DFA: ⟨F(τ)⟩ ∝ τ^α; 0.5 < α < 1 LRTC; α = 0.5 uncorrelated.
- Life-time = duration of envelope above median.

## Related papers cited that we should know
- Linkenkaer-Hansen et al. 2001 — LRTC in alpha/beta oscillations (DFA on envelope).
- Linkenkaer-Hansen et al. 2004 — stimulus-induced change in LRTC of sensorimotor oscillations.
- Linkenkaer-Hansen et al. 2007 — genetic contribution to LRTC.
- Nikulin & Brismar 2005 — LRTC in EEG by topography, band, age, sex.
- Davidsen & Paczuski 2002 — 1/f noise from correlations between avalanches in SOC.
- Kinouchi & Copelli 2006 — optimal dynamic range at criticality.
- Levina, Herrmann, Geisel 2007 — dynamical synapses yield SOC.
- Monto et al. 2007 — abnormal LRTC in epileptogenic cortex (subdural EEG).
- Gao et al. 2006 — pitfalls in assessing long-range correlations.
