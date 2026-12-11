# Homeostatic plasticity and external input shape neural network dynamics
- Johannes Zierenberg, Jens Wilting, Viola Priesemann, 2018, Physical Review X 8:031018. DOI 10.1103/PhysRevX.8.031018. Not on Drive (full text via Undermind, cite key Zie18).
- Type: model (analytical mean-field + simulation) with comparison to recordings
- Read: full (main text, figure captions, Appendix B.4 fits)
- Reading-list entry #95 (starred in the review).

## Question
Why do cultures in vitro show silence interrupted by large bursts (and near-critical-looking avalanches), while cortex in vivo shows continuous fluctuating, slightly subcritical activity? Proposal: the difference is the amount of external input, with homeostatic plasticity setting the recurrent coupling to keep a target rate.

## Data and methods
- Branching network, N = 10^4 excitatory binary neurons, discrete time Δt = 1 ms (4 ms bins discussed for experiments). Topologies: directed Erdős–Rényi, spatially clustered, annealed average (k = 4 redrawn connections).
- External input: independent Poisson per neuron at rate h (activation probability ≈ hΔt per step) – afferent, sensory and spontaneous activity.
- Homeostasis (synaptic scaling): Δα_j = (Δt r* − s_j,t)·Δt/τ_hp, α ≥ 0. Target r* = 1 Hz, τ_hp = 10^3 s in simulations; τ_hp = 10^5 s for fits to data.
- Data for comparison: in vitro cultures (bursting) and in vivo rat CA1 and cat V1 spiking (subsampled avalanche-size distributions).
- Model fitted to in vivo data by matching measured rate r and autocorrelation time τ.

## Main results
- Stationary subcritical branching: r = h/(1 − m) (Eq. 4), τ = −Δt/ln m (Eq. 5).
- With slow homeostasis: m = 1 − h/r* and τ = −Δt/ln(1 − h/r*) (Eq. 7). Less input → m closer to 1 → longer τ. ε = 1 − m = h/r*.
- Three regimes: input-driven/irregular (m ≲ 0.5, τ ≈ Δt); fluctuating/reverberating (0.5 < m < 1); bursting at very low input, where homeostatic feedback makes m > 1 between bursts, mean field fails and τ saturates at τ' = τ_hp/k; transition at h/r* ≈ Δt/τ'.
- In vivo fits: cat V1 r ≈ 7 Hz, τ ≈ 0.2 s, h = 3.5×10^-2 Hz/neuron; rat CA1 r ≈ 11 Hz, τ ≈ 1.6–2 s, h = 5.5×10^-3 Hz/neuron. Input-generated fraction of activity is of order 1% (≈2% for cat V1 with Δt ≈ 4 ms; ≈0.5% with Δt = 1 ms) – the number depends on the bin convention.
- In vitro avalanche distributions: partial s^(−3/2) plus a bump at large sizes (bursts); in vivo: decaying tail (slightly subcritical). Mean rates are similar across preparations, so rate alone does not identify the state.
- Prediction (not tested): weak sustained stimulation of cultures, h ≈ 0.01 Hz/neuron, should abolish bursting.

## Claims about criticality / dynamics and the evidence
- Input strength plus homeostasis sets the distance to criticality: evidence from mean-field theory and simulations on three topologies (Figs. 3–5).
- In vitro "criticality" and bursting reflect lack of input; in vivo reverberation reflects continuous input: evidence from qualitative match of avalanche distributions and quantitative fit of in vivo distributions from r and τ.
- h/r = 1 − e^(−Δt/τ) gives an estimate of the input fraction; consistent with a thalamic-silencing experiment (Reinhold et al. 2015).
- Lowest input is not "most critical": it is bursting; the near-critical avalanche statistics are at the transition region.

## Limitations and criticisms
- Authors: mean field requires slow homeostasis; burst regime depends on size, topology, τ_hp and cannot be matched quantitatively; single dominant timescale assumed (hippocampal theta causes deviations); uncorrelated input and self-averaging networks assumed.
- Own: excitatory-only, linear homeostatic rule; input is uncorrelated Poisson, unlike a strong, spatially correlated, periodic drive such as photic stimulation. Homeostasis acts over hours–days (τ_hp = 10^3–10^5 s), so it cannot retune m within a single IPS train; on short timescales a stronger input should simply lower m (at fixed coupling) rather than be compensated.

## Relevance to this project
- Axis: Avalanches/criticality (and interpretation of Power/LRTC). Gives the conceptual frame for our two datasets: IPS is a strong external drive h; ayahuasca may change both effective coupling and input gain. Within this model, an increase of h with fixed coupling raises r and reduces τ; with homeostasis it moves m away from 1. So a stimulus-locked decrease of avalanche "criticality" in PS vs NPS could just be a difference in effective input, not in intrinsic excitability.
- What to copy: report τ (or m via MR, see wilting_2018_mr_estimator_subsampling.md) together with event rate r; derive the input fraction h/r = 1 − e^(−Δt/τ) for comparison between conditions; when comparing avalanche distributions, expect a bump at large sizes in burst-like (paroxysmal) activity and a decaying tail in driven reverberating activity.
- What to avoid: equating "power law" with "optimal"; the paper shows near-power-law avalanches can come from the low-input transition to bursting. A photoparoxysmal response is closer to the bursting regime than to criticality.

## Key equations / definitions
- r = h/(1 − m); τ = −Δt/ln m
- m = 1 − h/r* (slow homeostasis); τ = −Δt/ln(1 − h/r*)
- Δα_j,t = (Δt r_j* − s_j,t) Δt/τ_hp
- Burst regime: τ saturates at τ' = τ_hp/k; transition h/r* ≈ Δt/τ'

## Related papers cited that we should know
- Beggs & Plenz 2003: neuronal avalanches in vitro.
- Turrigiano et al. 1998: synaptic scaling.
- Murray et al. 2014: hierarchy of intrinsic timescales across primate cortex.
- Wilting & Priesemann 2018 Nat Commun: MR estimator.
- Priesemann et al. 2014: driven slightly subcritical spike avalanches in vivo.
- Reinhold, Lien & Scanziani 2015: recurrent vs afferent contributions in visual cortex.
