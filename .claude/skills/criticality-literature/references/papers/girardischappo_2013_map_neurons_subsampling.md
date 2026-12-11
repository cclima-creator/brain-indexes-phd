# Critical avalanches and subsampling in map-based neural networks coupled with noisy synapses
- Mauricio Girardi-Schappo, Osame Kinouchi, Marcelo H. R. Tragtenberg, 2013, Physical Review E 88:024701. DOI: 10.1103/PhysRevE.88.024701 (version read: arXiv:1209.3271v2, "Critical avalanches and subsampling in map-based neural networks")
- Drive: not on Drive (full text via Undermind, cite key Gir12)
- Type: model
- Read: full (preprint version)

## Question
Can noisy (annealed) synapses produce critical avalanches in a lattice of map-based (KTz) neurons, and what does subsampling do to the observed avalanche distributions?

## Data and methods
- KTz map neurons: x(t+1) = tanh[(x − K y + z + v)/T], y(t+1) = x(t), z(t+1) = (1 − δ) z − λ(x − x_R). Regime I (rebound-capable): x_R = −0.7, λ = 0.008, K = 0.6, T = 0.35, δ = 0.001.
- Synapses: double-exponential-like maps, τ1 = τ2 = 2 steps; couplings J_ij(t) = J + ε_ij(t) (uniform noise, amplitude R, probability p of exceeding the activation threshold).
- Square lattice L × L (L = 15, 20, 30), free boundaries, nearest neighbours.
- Driving: one-step pulse to a random site; next pulse only after the avalanche ends (separation of timescales). Spikes counted in 20-step windows; size = number of spikes; duration = number of windows.
- Subsampling: sampled fractions f = 1, 0.3, 0.1 (L = 20: 400, 120, 40 neurons).

## Main results
- At p = 0.3, critical J_c = −0.15 (homogeneous threshold −0.173875); small avalanches for J > J_c, large for J < J_c.
- Critical exponents: size α = 1.35, duration τ = 1.50; cutoff Z_s ∝ L^γ, γ = 2.46 ± 0.02 (> 2: spiral waves, neurons fire more than once per avalanche).
- **Subsampling**: at f ≤ 0.1 the cumulative size distribution is fit by an error function, i.e. a **lognormal**, rather than the full-network power law. No branching ratio reported.
- Critical avalanches required rebound neurons and fast synapses; other regimes non-critical.

## Claims and evidence
Synaptic noise can produce critical avalanches (proposed dynamical-percolation class); subsampled critical networks can look lognormal — so lognormal-looking in-vivo spike avalanches do not exclude criticality.

## Limitations and criticisms
- Stated: tuned, not self-organised; homogeneous regular lattice.
- Own: separation of timescales imposed by driving (absent in vivo/EEG); exponents differ from mean field; subsampling result based on visual fit to erf. Contrast with Levina & Priesemann 2017 / Wilting & Priesemann 2019, who argue that random subsampling of a critical system preserves an approximate power law in sizes (with modified scaling) — the outcome depends on topology (lattice, local) and on how avalanches are binned.

## Relevance to this project
- Subsampling axis: our 19 EEG channels are an extreme spatial subsample; lognormal vs power-law comparisons (our `power_law.py` LLR) cannot by themselves decide criticality. Map-based models are also a cheap way to simulate tuned criticality to validate our pipeline under subsampling.

## Key equations
See KTz map above; synaptic I(t+1) = (1 − 1/τ1) I + h, h(t+1) = (1 − 1/τ2) h + J_ij Θ(x_j).

## Related papers cited that we should know
Priesemann, Munk & Wibral 2009 (subsampling); Kinouchi & Copelli 2006; Beggs & Plenz 2003; Ribeiro et al. 2010 (spike avalanches in vivo, lognormal).
