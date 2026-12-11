# Large-scale signatures of unconsciousness are consistent with a departure from critical dynamics
- Enzo Tagliazucchi, Dante R. Chialvo, Michael Siniatchkin, et al., 2016, Journal of the Royal Society Interface 13:20151027. DOI 10.1098/rsif.2015.1027. Not on Drive (Undermind, cite key Tag15).
- Type: empirical (fMRI) + model
- Read: full main text; acquisition and preprocessing details are in the electronic supplement, not read.
- Reading-list entry #83.

## Question
Does propofol-induced loss of consciousness (LOC) show the changes expected when a system moves away from criticality: weaker long-range temporal correlations, weaker anatomy–function correspondence, narrower repertoire of functional configurations?

## Data and methods
- 20 volunteers, 8 excluded for > 3 mm motion → 12 (18–31 y). Conditions: wake (W), sedation (S, Ramsay 3), LOC (Ramsay 5–6), recovery (R, Ramsay 2). First 150 BOLD volumes per condition. Mean motion < 1 mm, no condition effect.
- Hurst exponent H by DFA (windows 10, 15, 25, 30 volumes) and wavelet method; power 0.01–0.1 Hz; AR(1) coefficient as check.
- Anatomy (DTI 401 nodes, DSI 998 nodes) vs function at link densities 0.01–0.30: node-neighbourhood Hamming distance.
- Dynamic connectivity variance (executive control network); transient network similarity (TNS) with 20-volume windows (densities 0.01–0.4).
- Model: three-state (inactive/active/refractory) excitable model on DSI connectome; spontaneous activation 10^-3, recovery 10^-1, threshold T (critical T_c ≈ 0.05); HRF convolution; perturbation activating 60% of nodes.

## Main results
- LOC: lower H and lower low-frequency power (thalamus, medial/orbitofrontal, ACC, operculum, insula); grey matter H > 0.65 in wake. No significant effects in sedation.
- LOC: functional connectivity less similar to anatomy (thalamus, frontal).
- Anatomy–function distance correlates with lower H at density 0.15: DTI DFA R = −0.71, p = 0.0086; wavelet R = −0.63, p = 0.026; DSI DFA R = −0.58, p = 0.044; wavelet R = −0.72, p = 0.0082.
- LOC: lower connectivity-fluctuation variance, higher TNS (narrower repertoire).
- Model: anatomy–function coupling and perturbation decay time maximal near T_c.

## Claims about criticality / dynamics and the evidence
- Propofol LOC is consistent with a departure from criticality towards more stable dynamics. Evidence is convergent but indirect (H, coupling, repertoire, model). The side of the transition (sub vs supercritical) is not determined.

## Limitations and criticisms
- Authors: fMRI indirect; propofol physiological confounds (blood pressure, CBF, neurovascular coupling) considered unlikely but possible; n = 12; recovery incomplete.
- Own: no avalanche or branching measures; reduced H could result from slower/hemodynamic changes or from shorter effective timescale of a subcritical regime — the same observation fits "lower m" in the reverberating framework (shorter τ). The model is a generic excitable model, not fitted.

## Relevance to this project
- Axes: Synchrony (LRTC/DFA) and Avalanches. Supports using H/DFA as a "distance to criticality" proxy, consistent with τ in MR terms: decreased H ↔ shorter intrinsic timescale. For ayahuasca (opposite direction to anesthesia in the entropic-brain view) we would predict increased H/τ; for IPS, stimulus-driven entrainment can reduce H while raising synchrony — keep LRTC and synchrony indices separate.
- Anatomy–function coupling and repertoire (TNS) have EEG analogues (microstates, dynamic FC) but low spatial resolution.

## Key equations / definitions
- H = 0.5 uncorrelated; H > 0.5 LRTC (DFA fluctuation F(n) ∼ n^H)
- Model: node active if weighted active input > T; T_c ≈ 0.05

## Related papers cited that we should know
- Tagliazucchi et al. 2012: fMRI point process.
- Haimovici et al. 2013: RSNs emerge at criticality on connectome model.
- Kantelhardt et al. 2001: DFA.
- Tagliazucchi et al. 2013: loss of LRTC in deep sleep.
- Massimini et al. 2005: breakdown of effective connectivity in sleep.
