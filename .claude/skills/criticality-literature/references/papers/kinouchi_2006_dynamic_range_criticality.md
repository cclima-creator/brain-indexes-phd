# Optimal dynamical range of excitable networks at criticality
- Osame Kinouchi, Mauro Copelli, 2006, Nature Physics 2:348-351. DOI: 10.1038/nphys289
- Source: PDF via Undermind (cite key Kin06). The full-text reader labelled the text it read as a Physical Review E version; content (model, figures, equations) matches the Nature Physics paper — check page numbers against the published version before quoting.
- Type: model / theory
- Read: full (6 pages incl. figure captions) via Undermind full-text reader
- Reading list: Wilting & Priesemann 2019, ref #40

## Question
Does collective activity in an excitable network widen the range of stimulus intensities it can encode, and is that dynamic range maximal at the critical point of activity propagation?

## Data and methods
- No data. Erdős-Rényi random graph, N = 10⁵, mean degree K = 10; cyclic excitable units with n states (resting, excited, refractory; n = 10 or 5). Symmetric weights p_ij uniform in [0, p_max], p_max = 2σ/K, so σ = mean branching ratio; σ_c = 1.
- External Poisson input rate r per unit, λ = 1 − exp(−rΔt), Δt = 1 ms; response F = density of excited sites averaged over T = 10³ ms.
- Dynamic range Δ = 10 log10(r_0.9/r_0.1) over the 10-90% response range. Mean-field map for the stationary response.

## Main results
- Δ grows with σ on the subcritical side, is maximal at σ = 1 (~25-26 dB in the figure), and drops supercritically, where self-sustained activity masks weak inputs.
- Low-input response F ∝ r^m with m = 1 subcritical and m = 1/2 at criticality (Stevens-like psychophysical exponent); order parameter F ∝ (σ−1)^β, β = 1; δ_h = 2. Critical avalanche sizes ~ s^−3/2 (data not shown).
- Supercritical networks above a second threshold show spontaneous 30-60 Hz oscillations.

## Claims about criticality / dynamics and the evidence behind them
Criticality (σ = 1) maximizes sensitivity and dynamic range. Evidence: simulations + mean-field; no experimental test (proposed: connexin-36 knockout in olfactory glomeruli).

## Limitations and criticisms
- Authors: random graph is a lower bound; finite-size effects shift apparent exponents; biological mapping is hypothetical.
- Own: the gain in Δ near σ = 1 is smooth — a network at σ ≈ 0.95-0.99 keeps most of the benefit, which is the argument Wilting & Priesemann use for the reverberating regime (most benefits without the risk of runaway activity). Optimality refers to one function; other tasks are optimized away from criticality (Gollo 2017, Clawson 2017, Wilting 2018).

## Relevance to this project
- Theoretical basis for linking criticality to stimulus responsiveness: in the IPS paradigm, response gain vs flash frequency/intensity could be read as a dynamic-range curve; photosensitive patients with higher effective m (closer to 1 or above) should show amplified responses and, above threshold, self-sustained oscillations (PPR) — consistent with the supercritical oscillatory regime of the model. This is a hypothesis, not tested here.
- Use σ (our `branching_ratio.py`) only as a coarse proxy; the model σ is the true mean branching ratio, not the subsampled thresholded-EEG estimate.

## Key equations / definitions
- σ = mean local branching ratio Σ_i p_ij; σ_c = 1.
- Δ = 10 log10(r_0.9/r_0.1).
- Mean field: F = [1 − (n−1)F][1 − (1 − σF/K)^K (1 − λ(r))].

## Related papers cited that we should know
- Beggs & Plenz 2003 — neuronal avalanches.
- Haldeman & Beggs 2005 — critical branching maximizes metastable states.
- Copelli et al. 2002 — amplification in excitable media.
- Shew et al. 2009 (follow-up, not cited here) — experimental test of dynamic range at criticality in cultures.
