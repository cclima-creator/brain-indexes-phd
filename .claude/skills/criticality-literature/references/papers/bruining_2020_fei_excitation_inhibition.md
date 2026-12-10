# Measurement of excitation-inhibition ratio in autism spectrum disorder using critical brain dynamics
- Hilgo Bruining, Richard Hardstone, Erika L. Juarez-Martinez, Jan Sprengers, Arthur-Ervin Avramiea, Sonja Simpraga, Simon J. Houtman, Simon-Shlomo Poil, Eva Dallares, Satu Palva, Bob Oranje, J. Matias Palva, Huibert D. Mansvelder, Klaus Linkenkaer-Hansen, 2020, Scientific Reports 10:9195. DOI: 10.1038/s41598-020-65500-4
- Drive: https://drive.google.com/file/d/15VBFeKm0RsdY6NZHkv5FHCQFQozy-dkh/view (file named "f(E/I) from DFA details")
- Type: method + model + empirical (EEG)
- Read: full main text, methods and figure captions; Supplementary Methods (CROS model details, DFA steps, κ index, recording lengths, FDR q choice) not in the file. Some figure-panel text is garbled in the extraction.

## Question
Can a functional excitation/inhibition ratio (fE/I) be estimated from the joint fluctuations of oscillation amplitude and LRTC, and does it differ in ASD?

## Data and methods
- Model: CROS (Critical Oscillations, Poil et al. 2012) — 75% excitatory, 25% inhibitory integrate-and-fire neurons on a 50 × 50 open grid; connectivity C_E, C_I = 25–100% in 5% steps within a 7-neuron local square; 20 networks per combination. Structural E/I (sE/I) = (E→E synapses)/(I→E synapses). Inhibitory decay constants 9 (baseline), 10, 11, 12 ms. Avalanche κ index (Shew 2009) used as criticality reference.
- fE/I algorithm (Methods eq. 1–2): (i) band-pass; (ii) amplitude envelope A (Hilbert); (iii) profile S(t) = Σ_{k≤t} (A(k) − ⟨A⟩) over the whole signal; split into windows "exactly as in DFA"; (iv) divide each profile window by the mean amplitude of that window; (v) linear detrend; (vi) nF = standard deviation of the detrended normalised window; (vii) fE/I = 1 − r(W_amp, W_nF) (Pearson over windows). **Windows 5 s with 80% overlap.** Inclusion only if **DFA > 0.6** (no LRTC → no amplitude/nF covariation). fE/I < 1 inhibition-dominated, > 1 excitation-dominated, = 1 balanced/critical.
- DFA: on the 8–13 Hz envelope; fit **2–30 s** (all datasets except zolpidem: **2–10 s** because of 64-s recordings). DFA exponent called β in this paper.
- Human data: (1) 176 adults eyes closed + 73 adults eyes open, 3–5 min, 129-channel EGI, 1000 Hz, Cz reference; (2) zolpidem 10 mg (n = 20) vs placebo (n = 20), bipolar Pz–Oz, 64-s eyes-closed sessions at many time points up to 12 h, downsampled to 1024 Hz, 0.5–70 Hz 4th-order Butterworth; (3) 100 ASD children (7–16 y) vs 29 TDC, 64-channel BioSemi, 2048 Hz, 3–5 min eyes closed. NBT toolbox; manual artefact cleaning; average reference.
- Spectra: Welch, 8192-point Blackman window, 0.12 Hz resolution; relative alpha power = alpha / 1–45 Hz.
- Stats: Wilcoxon (rank-sum and signed-rank), Levene for variance, ANCOVA with IQ, FDR q = 0.15 at channel level, whole-head averages.

## Main results
- Model: alpha amplitude increases ~linearly with sE/I; DFA shows inverted U vs sE/I (peak at balance), so neither alone identifies the balance point. ⟨nF⟩ in 5-s windows maps one-to-one onto the DFA exponent.
- fE/I vs sE/I r(60) = 0.83, p < 10^−16 (also 0.82 with other sE/I definitions); fE/I vs κ r(60) = 0.96, p < 10^−33. Other bands in the model: r = 0.80–0.81.
- Increasing inhibitory decay lowers fE/I: 1.35 (9 ms), 1.05 (10 ms), 0.76 (11 ms), 0.61 (12 ms).
- Healthy adults eyes closed: DFA > 0.6 in 84% of signals; whole-brain fE/I 0.99 ± 0.17 (mean ± SD); highest frontal, parietal, occipital. Eyes open 0.81 ± 0.02 vs eyes closed 0.99 ± 0.01 (p < 10^−14).
- Zolpidem: fE/I lower than placebo at 0.5–2 h (p = 0.004) and 2–4 h (p = 0.02); within-group 1.16 baseline → 0.92 (0.5–2 h) → 0.89 (2–4 h) → 1.10 (4–6 h). 87% of recordings passed DFA > 0.6; 18/20 zolpidem and 14/20 placebo subjects kept.
- ASD vs TDC: no difference in relative alpha power; DFA higher in ASD (0.70 vs 0.65, p = 0.01) and more variable (Levene p = 0.001), trend after IQ adjustment (p = 0.07); fE/I mean not different (1.03 vs 1.01) but more variable in ASD. ASD with normal EEG (n = 54): higher RP, DFA and fE/I (1.08) than TDC; ASD with abnormal EEG (n = 46): lower power.

## Claims about criticality and the evidence
- fE/I measures the emergent (functional) E/I balance relative to the critical point; healthy eyes-closed rest is near balance (fE/I ≈ 1). Evidence: model validation against sE/I and κ; GABAergic drug lowers fE/I; eyes open lowers fE/I.
- fE/I gives a per-electrode estimate, unlike avalanche-based measures which pool sensors.

## Limitations and criticisms
- Authors: sE/I definition is a simplification; fE/I only defined when DFA > 0.6; validated only for alpha in humans; MRS/TMS relationships unknown.
- Own: the key mapping (sign of amplitude–nF correlation ↔ sub/supercritical) is derived from one model (CROS); slow non-stationarities (drowsiness, eye movements, stimulation blocks) can create amplitude–fluctuation correlations unrelated to E/I. Pearson correlation over heavily overlapping (80%) windows has strongly dependent samples. Competing interests: two authors hold a patent on the method and shares in companies commercialising it. Interpretation "fE/I = 1 means critical" assumes the brain is near criticality.

## Relevance to this project
- Axis: Chaos / LRTC (`edge_of_chaos/chaos_indexes.compute_fei_ratio`, `compute_dfa`; config in `edge_of_chaos/config_chaos.py`).
- What matches: profile = cumsum of demeaned envelope over the whole signal; per-window division by mean amplitude; linear detrend; RMS of residuals (= SD after detrending); fE/I = 1 − Pearson(w_dnf, w_amp); `FEI_WINDOW_S = 5.0`, `FEI_OVERLAP = 0.8`, `FEI_DFA_THRESHOLD = 0.6` (strict ">" as in the paper).
- Mismatches to fix or justify:
  1. DFA fit range: code uses `DFA_FIT_S = (1.0, 10.0)`; Bruining uses 2–30 s (2–10 s for 64-s data). Since the DFA > 0.6 gate depends on the fit range, our inclusion differs from theirs. Use 2–30 s when recordings allow (≥ 300 s, with upper limit ≤ N/10), else 2–10 s, and report it.
  2. Bands: the code computes DFA and fE/I for every `SIGNAL_BANDS` entry including broadband. Human validation is only for alpha 8–13 Hz; the Hilbert envelope of broadband 1–45 Hz is not a well-defined oscillation amplitude (Lombardi 2021 make the same point). Treat broadband/gamma fE/I as exploratory.
  3. `CONCATENATE_EPOCHS = True` with 1-s edge trimming: concatenating non-contiguous epochs inserts jumps in the envelope profile that bias DFA and the window correlations. Bruining used continuous artefact-cleaned recordings (noisy intervals removed). For IPS (stimulation trains at varying frequencies) the envelope is driven by the stimulus; fE/I during IPS measures stimulus-locked amplitude modulation, not resting E/I — compute it on rest/baseline segments, or interpret with care.
  4. Filter: code 4th-order zero-phase Butterworth; NBT default is a FIR. Hardstone 2012 recommends the DFA lower window be well above the filter's impulse-response length; 2 s lower bound is safer than 1 s.
- Ayahuasca dataset: alpha suppression under DMT will reduce the fraction of channels passing DFA > 0.6; report the inclusion rate per condition, otherwise group means are computed on different channel subsets.
- PS vs NPS: fE/I is a natural index for photosensitivity (hyperexcitability hypothesis), but only on non-stimulated segments.
- EEG constraints: with volume conduction and 5-IC reconstruction, channel-level fE/I are strongly correlated; topographic "significant channels" with q = 0.15 FDR (as in the paper) would be too lenient for us; prefer whole-head or regional averages.

## Key equations / definitions
- S(t) = Σ_{k=1}^{t} (A(k) − ⟨A⟩).
- nF(window) = SD of [S_window / mean(A_window)] after linear detrending.
- fE/I = 1 − r(W_amp, W_nF), computed only when DFA exponent > 0.6.
- sE/I = (E→E synapses) / (I→E synapses).

## Related papers cited that we should know
- Poil, Hardstone, Mansvelder, Linkenkaer-Hansen 2012 — CROS model: critical avalanches and oscillations emerge jointly from balanced E/I.
- Hardstone et al. 2012 — DFA tutorial for neuronal oscillations (fit ranges, filter effects).
- Linkenkaer-Hansen et al. 2001 — LRTC in oscillations.
- Shew et al. 2009 — κ index; maximal dynamic range at criticality.
- Gao, Peterson, Voytek 2017 — aperiodic slope as E/I proxy (competing measure).
- Shriki et al. 2013 — avalanches in resting MEG.
- Palva et al. 2013 — LRTC and avalanches correlate with behavioural scaling.
- Fagerholm et al. 2015 — focused attention incurs subcritical dynamics.
- Wilting & Priesemann 2019 — 25 years of criticality: controversies.
- Ma et al. 2019 — homeostatic tuning to criticality in vivo.
- Zhigalov et al. 2017 — modular co-organisation of connectivity and scale-free dynamics.
- Dalla Porta & Copelli 2019 — avalanches and LRTC at onset of oscillations.
