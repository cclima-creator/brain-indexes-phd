# Dynamical synapses causing self-organized criticality in neural networks
- Anna Levina, J. Michael Herrmann, Theo Geisel, 2007, Nature Physics 3:857-860. DOI: 10.1038/nphys758
- Source: PDF via Undermind (cite key Lev07)
- Type: model / theory
- Read: full (main text, methods, captions) via Undermind full-text reader; no supplement
- Reading list: Wilting & Priesemann 2019, ref #45

## Question
Can activity-dependent depressing synapses make critical avalanches a robust self-organized state, without fine tuning of connection strength?

## Data and methods
- No data. Fully connected non-leaky integrate-and-fire neurons (threshold θ = 1); external input I_ext to random neurons; spike delivered after delay τ_d; avalanche = cascade triggered by one input, size L = number of neurons firing. Separation of timescales (no input during avalanches).
- Depressing synapses (Tsodyks-Markram type): each spike uses fraction u of J_ij, recovery to α/u with time constant τ_J = τνN; ν = 10, u = 0.2. N = 100-1000; α = 1.3-2.0.
- Power-law quality = mean-squared deviation Δγ from best power law; criterion Δγ < 0.005 (ad hoc). No goodness-of-fit tests.

## Main results
- With N = 300: α < 1.3 subcritical, α ≈ 1.4 critical-looking, α > 1.6 supercritical.
- The α range giving power laws widens with N for dynamic synapses, while static synapses need tuning to a narrow range; mean-field: effective coupling u⟨J⟩ → 1 for any α ≥ 1 in the thermodynamic limit.
- Size distributions ~ L^−3/2 with system-size cutoff.

## Claims about criticality / dynamics and the evidence behind them
Short-term synaptic depression is a negative feedback that self-organizes the network to criticality (SOC by a biologically plausible mechanism). Evidence: simulations plus mean-field self-consistency.

## Limitations and criticisms
- Authors: full connectivity and no leak for tractability (numerics with leak up to ~40 ms OK).
- Own: the 2009 PRL (Levina et al., #44) showed the mechanism yields a first-order transition and hysteresis in parts of parameter space; Bonachela et al. 2010 argued that such models are only "self-organized quasi-critical" (hovering around the critical point) because the drive/dissipation are not infinitely separated. In vivo the separation of timescales assumed here does not hold (Priesemann 2014).

## Relevance to this project
- Mechanistic background for avalanche axis: synaptic depression as homeostatic regulator; relevant to arousal/drug manipulations (ayahuasca) that alter short-term plasticity. No direct method for EEG.

## Key equations / definitions
- dJ_ij/dt = (α/u − J_ij)/τ_J − u J_ij δ(t − t_j^sp).
- Critical effective coupling: u⟨J_ij⟩ = 1.

## Related papers cited that we should know
- Beggs & Plenz 2003, 2004 — avalanches in slices.
- Eurich, Herrmann & Ernst 2002 — finite-size effects of avalanche dynamics.
- Tsodyks, Pawelzik & Markram 1998 — dynamic synapses.
- Levina, Herrmann & Geisel 2009 — phase transitions towards criticality (reading list #44).
