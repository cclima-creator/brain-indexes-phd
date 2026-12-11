# Spontaneous cortical activity is transiently poised close to criticality
- Gerald Hahn, Adrián Ponce-Alvarez, Cyril Monier, Giacomo Benvenuti, Arvind Kumar, Frédéric Chavane, Gustavo Deco, Yves Frégnac, 2017, PLoS Computational Biology 13(5):e1005543. DOI: 10.1371/journal.pcbi.1005543. PMID 28542191, PMC5464673
- Drive: not on Drive (full text via Undermind, cite key Hah17)
- Type: empirical (cat and monkey V1 spikes/LFP) + model
- Read: full (via Undermind)

## Question
Are criticality signatures in spontaneous cortical spiking stationary, or do they vary with cortical state (synchronised vs desynchronised) and vigilance?

## Data and methods
- V1 spontaneous activity in darkness. 4 isoflurane-anaesthetised (~0.8%), paralysed cats, 32-channel silicon probes, ~1 h each; 1 awake monkey, 96-electrode Utah array, 4 × 10 min. Multi-unit spikes pooled per site; sites used 21.5 ± 6.7 (cats), 8.75 ± 1.9 (monkey). LFP recorded.
- State classification: 1-s segments, LFP spectra → PCA + k-means → 5 states (cats), 4 (monkey): desynchronised (little slow power) vs synchronised (high slow power, or high faster power).
- Avalanches per state: Δt = **mean population inter-spike interval of that state** (≈ 14–56 ms); avalanche = consecutive bins with spike count ≥ threshold (cats 1–5, monkey 1–3; main 3 and 2). Size = spikes; lifetime = bins.
- Fits: power law vs **lognormal** by LLR; shape collapse. No branching ratio.
- Pairwise maximum-entropy models; heat capacity C(T) = var[E]/T², peak T_max ≈ 1 → proximity to (statistical) criticality; entropy.
- Model: 2,500 conductance-based LIF neurons on 50 × 50 grid (70% E / 30% I), Gaussian distance-dependent connectivity (decay 100 µm, spacing 25 µm); Poisson drive 6,000 Hz (synchronised) vs 9,000 Hz (desynchronised); C = 200 pF, τ_m = 20 ms, V_rest −60, V_th −50 mV, τ_syn 5/10 ms, g 0.7/50 nS. Subsampling tested.

## Main results
- LLR generally negative (lognormal preferred, p < 0.001) — power laws not statistically preferred; but less negative in synchronised states.
- Exponents similar across states: size cats −1.62 ± 0.05, monkey −1.58 ± 0.03; lifetime cats −1.84 ± 0.06, monkey −1.74 ± 0.04.
- Shape collapse better in synchronised cat states (p = 0.027).
- MEM: T_max highest in the most desynchronised state, approaching 1 in the most synchronised; entropy higher in synchronised (0.428 bits for N = 6, ≈ 6-fold repertoire).
- Synchronised states fluctuate slowly in cats (0.001–0.002 Hz); in the monkey eye closures (8 ± 4.8 s) ↔ synchronised states (p < 0.001).
- Model: synchronised (low drive) → power laws + collapse; desynchronised (high drive) → not; severe subsampling weakens discrimination.

## Claims and evidence
Criticality is transient and state-dependent: synchronised states closer to criticality; desynchronised (alert) states more subcritical. High external drive desynchronises and moves away from criticality — consistent with the driven, slightly subcritical view (Priesemann 2014).

## Limitations and criticisms
- Stated: lognormal beats power law; few sites; one monkey; spontaneous activity only.
- Own: bin = state-specific mean ISI means Δt differs across states (bin confound); synchronised up/down states produce power-law-like avalanches from slow rate modulation (Priesemann & Shriki 2018 time-varying drive) — "closer to criticality" during synchrony may be this artefact.

## Relevance to this project
- Strong caution for EEG: states with more slow-wave synchrony (drowsiness, eyes closed, ayahuasca alpha changes) will look "more critical" in avalanche statistics. Classify state (spectral k-means on 1-s segments) and compare indices within state; control for slow power. LLR vs lognormal should be reported (as in `power_law.py`).

## Key equations
C(T) = var[E]/T²; P(σ) = e^(−E)/Z, E = −Σ h_i σ_i − ½ Σ J_ij σ_i σ_j; S = ∫_0^1 C(T)/T dT.

## Related papers cited that we should know
Priesemann et al. 2014; Tkačik et al. 2015 (thermodynamic criticality); Hahn et al. 2010; Fontenele et al. (later, 2019).
