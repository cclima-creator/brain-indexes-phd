# A Hierarchy of Temporal Receptive Windows in Human Cortex
- Uri Hasson, Eunice Yang, Ignacio Vallines, David J. Heeger, Nava Rubin, 2008, J Neurosci 28(10):2539-2550. DOI: 10.1523/JNEUROSCI.5487-07.2008
- Source: open-access PDF via Undermind workspace "Criticality – Wilting & Priesemann 2019 reading" (cite key Has08)
- Type: empirical (fMRI)
- Read: full main text via Undermind full-text reader; supplementary figures/tables not available
- Reading list: Wilting & Priesemann 2019, ref #33

## Question
Do cortical areas differ in how far back in time sensory input can affect their response (temporal receptive window, TRW), and is there a hierarchy of TRWs?

## Data and methods
- BOLD fMRI, 3 T, TR 2 s, 3 mm voxels, 6 mm FWHM smoothing, linear detrending, high-pass. 9 observers in total: time reversal n = 8, scrambling n = 5, block control n = 5.
- Stimuli: silent films (Chaplin, Keaton; 12 min) played forward, backward, and scrambled in segments of 4 ± 1 s, 12 ± 3 s, 36 ± 4 s.
- Reliability = normalized correlation between response time courses to repeated presentations (C_F1:F2, C_B1:B2, C_rB:F with 5 s hemodynamic shift, C_F:B as low-correlation control). Group-averaged time courses; 60-s segments for SEM. Map threshold r > 0.3 (highest C_F:B value). Coherence 0-0.25 Hz with 15 overlapping windows. Fisher-z t-tests, one-tailed p < 0.05.
- No surrogate or generative null model.

## Main results
- V1 and MT+: reliable responses at all scrambling scales and under time reversal (MT+ TRW upper bound ~1 s under a linear-integration argument).
- Posterior STS and precuneus: reliability reduced by 4-s scrambling, recovered at longer scales (TRW ~12 s).
- Posterior lateral sulcus, TPJ, FEF: reliable only for the 36-s scale (longest TRW).
- Response amplitude (SD of BOLD) and power spectra did not change across conditions: reliability, not amplitude, tracks temporal structure. Eye movements equally reproducible (p = 0.22-0.54).

## Claims about criticality / dynamics and the evidence behind them
No claim about criticality. Claim: a hierarchy of integration windows, from sensory to high-order areas, shown by loss of reproducibility when temporal context is disrupted. Wilting & Priesemann cite it as evidence that cortical areas need different, hierarchically increasing timescales, which a reverberating (tunable m) regime could provide.

## Limitations and criticisms
- Authors: only areas driven by silent films can be assessed; fast (< 1 s) timescales not resolvable with fMRI; non-time-reversibility could come from asymmetric short windows (scrambling partly addresses this); three scales only; TRW may depend on context, attention, pacing.
- Own: TRW is a stimulus-driven integration window, not an intrinsic timescale of spontaneous activity; n is small; BOLD (2-s sampling) cannot be mapped onto ms-scale branching dynamics.

## Relevance to this project
- Conceptual support for reporting a timescale (τ = −Δt/ln m, or autocorrelation time) rather than "σ ≈ 1", and for expecting regional differences (occipital vs frontal) in the IPS paradigm.
- Not usable methodologically for scalp EEG avalanches. Inter-repetition reliability could be adapted to repeated IPS trains (trial-to-trial reproducibility per frequency), but EEG volume conduction and 19 channels prevent fine areal mapping.

## Key equations / definitions
- TRW: the time before a response during which sensory input can affect it.
- C(r1,r2) = r1·r2 / sqrt[(r1·r1)(r2·r2)].
- Coherence c(f) = |⟨R1 R2*⟩| / (⟨|R1|⟩⟨|R2|⟩).

## Related papers cited that we should know
- Hasson et al. 2004 — intersubject synchronization of cortical activity during natural vision.
- Mainen & Sejnowski 1995 — reliability of spike timing.
- Honey et al. 2012 — ECoG follow-up on long timescales (see honey_2012 note).
