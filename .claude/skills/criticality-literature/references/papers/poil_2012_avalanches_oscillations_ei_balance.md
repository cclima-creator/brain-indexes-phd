# Critical-State Dynamics of Avalanches and Oscillations Jointly Emerge from Balanced Excitation/Inhibition in Neuronal Networks
- Simon-Shlomo Poil, Richard Hardstone, Huibert D. Mansvelder, Klaus Linkenkaer-Hansen, 2012, J Neurosci 32(29):9817-9823. DOI: 10.1523/JNEUROSCI.5990-11.2012
- Source: open-access PDF via Undermind (cite key Poi12)
- Type: model (+ MEG comparison)
- Read: full (7 pages) via Undermind full-text reader
- Reading list: Wilting & Priesemann 2019, ref #64

## Question
Can scale-free avalanches (short timescale) and long-range temporal correlations of oscillation amplitude (long timescale) emerge together from the same E/I balance?

## Data and methods
- Model ("CROS" in later papers, not named here): 2,500 probabilistic spiking neurons on an open 2D grid, 75% E / 25% I, local connections within a 7 × 7 square, P(r) = C e^{−r}. Excitatory connectivity 10-70%, inhibitory 30-90%; 5 networks × 1000 s per combination; dt = 1 ms. W_IE = 0.011, W_EE = 0.02, W_EI = −2, W_II = −2; τ_I = 9 ms; τ_P = 6 ms (E), 12 ms (I); P_0 = 10⁻⁶/ms (E), 0 (I); spike reset −2 (E), −20 (I).
- Avalanches: spatially integrated activity crossing a threshold of 50% of median activity (start/end); size = spikes in the event.
- κ index: mean difference between empirical cumulative size distribution and a −1.5 power law at 10 log-spaced points, +1 (κ < 1 sub, ≈ 1 critical, > 1 super). LS and Clauset MLE where linear.
- Oscillations: Welch peak (Gaussian fit); 8-16 Hz band envelope; DFA over 2-10 s with 50% overlapping windows.
- MEG comparison: alpha DFA from resting MEG (Methods: 8 subjects; Results: n = 9 — inconsistent in paper).

## Main results
- Transition region of E/I connectivity: avalanche sizes ~ s^−1.5 up to system size (κ ≈ 1); subcritical exponential, supercritical bump.
- Most configurations produce 8-16 Hz oscillations; DFA α reaches ~1.0 where κ ≈ 1 and drops to ~0.6 away from it.
- Human MEG alpha DFA α = 0.82 ± 0.09.
- Reported κ = 1.02-1.14 in data would correspond in the model to α ≈ 0.9-0.65 (slightly supercritical).

## Claims about criticality / dynamics and the evidence behind them
"Multi-level criticality": balanced E/I produces critical avalanches (< 100 ms) and LRTC of oscillation envelopes (> 2 s) together. Evidence: co-location of κ ≈ 1 and DFA peak in parameter space. No branching ratio.

## Limitations and criticisms
- Authors: no dataset yet with both measures; κ-DFA relation nonlinear; restricted parameters; call for larger networks and dynamic synapses.
- Own: avalanches defined by a threshold on the integrated (fully sampled) activity — EEG has neither full sampling nor a clean separation; κ compares to a fixed −1.5 exponent, so it measures similarity to mean-field branching, not criticality in general. Since α peaks at the transition but drops gradually, a slightly subcritical network still shows α ≈ 0.7-0.8 — compatible with the reverberating regime.

## Relevance to this project
- Theoretical bridge between our Avalanche and Synchrony/LRTC axes (and fE/I, Bruining 2020 builds on this model): predicts positive covariation of κ and DFA across subjects/conditions — testable in PS vs NPS and aya vs placebo.
- Our DFA range (1-10 s) is close to their 2-10 s; κ could be added to `avalanche_criticality/` as a secondary index.
- Do not adopt the 50%-median threshold on scalp EEG without validation; it is a model-specific choice.

## Key equations / definitions
- I_i ← I_i + Σ W_ij S_j, τ_I dI/dt = I_0 − I; P_si ← P_si + I_i, τ_P dP/dt = P_0 − P.
- κ = 1 + mean_k [F_PL(s_k) − F_emp(s_k)] at 10 log-spaced sizes (reference exponent −1.5).

## Related papers cited that we should know
- Poil, van Ooyen & Linkenkaer-Hansen 2008 — alpha-burst avalanches (note poil_2008).
- Shew et al. 2009, 2011 — dynamic range and information capacity at E/I balance (κ index).
- Linkenkaer-Hansen et al. 2001 — LRTC.
- Levina et al. 2007 — dynamical synapses SOC.
