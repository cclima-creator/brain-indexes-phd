# Marginally subcritical dynamics explain enhanced stimulus discriminability under attention
- Nergis Tomen, David Rotermund, Udo Ernst, 2014, Frontiers in Systems Neuroscience 8:151. DOI 10.3389/fnsys.2014.00151. Not on Drive (Undermind, cite key Tom14).
- Type: model (compared with macaque V4 LFP results)
- Read: full
- Reading-list entry #88.

## Question
Can the attention-related increase of gamma synchrony and of stimulus discriminability in macaque V4 field potentials be explained by a network operating close to the transition to synchrony, and on which side?

## Data and methods
- Network: 2,500 integrate-and-fire neurons (80% E, 20% I), Erdős–Rényi p = 0.02, homogeneous couplings J_exc, J_inh; Poisson external drive; each of 6 stimuli activates a different subset of 1,000 neurons (reduced runs: 1,000 neurons, 20 stimuli).
- Attention = global excitability increase (e.g. inhibitory efficacy −10%, j_inh 0.80 → 0.72); weak extra input tested as alternative.
- LFP proxy: low-pass summed V4 + external activity.
- Discriminability: linear SVM on LFP spectra; discriminability index (overlap of spectral distributions).
- Avalanches: size s, duration T, ⟨s⟩(T); classification sub/critical/supercritical; γ indicator = presence of large-event bump; transition region 0 < ⟨γ⟩ < 1. Spike-pattern entropy H(X) at observation scale K (1 to N).
- Experimental reference: macaque V4 epidural LFP (Rotermund et al. 2009): 35.5% six-class decoding without attention, +6.7 points with attention.
- No branching ratio, no numeric distance to criticality, no mutual information.

## Main results
- Model reproduces 1/f-like background and gamma peaks; attention sharpens gamma and separability. Model decoding 24.2% → 32.8% (chance ≈ 17%, p < 0.005 vs chance for the unattended case).
- Enhanced discriminability confined to a narrow band of coupling space at the onset of synchrony; beyond it, epileptic-like synchrony and lower discriminability.
- The sub-to-supercritical transition is stimulus-dependent; peak discriminability lies in/near the transition where some stimuli already drive supercritical bursts.
- Entropy: at K = 1 maximal in asynchronous subcritical states; at coarse K maxima move toward the transition.

## Claims about criticality / dynamics and the evidence
- Cortex operates marginally subcritical; attention pushes it slightly toward the transition, boosting synchrony and discriminability without crossing into pathological supercriticality. Evidence is model-based only.

## Limitations and criticisms
- Authors: random homogeneous connectivity; idealized stimuli; attention as a global coupling change; simplified LFP; avalanches with instantaneous propagation; no direct experimental avalanche test.
- Own: decoding gain is from one electrode/dataset; the transition here is a synchronization (oscillatory) transition, which conflates avalanche and synchrony criticality.

## Relevance to this project
- Axes: Synchrony and Avalanches; directly relevant to photosensitivity. The picture "small excitability increase near the onset of synchrony → large gamma/synchrony increase; slightly more → epileptic-like synchrony" is a mechanistic hypothesis for PPR: PS patients may sit closer to the transition so that flicker (external drive at gamma-relevant frequencies) pushes some responses over. Test: compare PS vs NPS on stimulus-frequency-specific increases in synchrony and on the appearance of a large-event bump in avalanche-size distributions (γ indicator) during IPS.
- Scale dependence (K) warns that scalp EEG (very coarse K) may see optima at different places than spikes.

## Key equations / definitions
- P(s) ∝ s^(−τ); P(T) ∝ T^(−α); ⟨s⟩(T) ∝ T^(1/σνz); (α − 1)/(τ − 1) = 1/σνz
- H(X) = −Σ P(x_i) log2 P(x_i)

## Related papers cited that we should know
- Rotermund et al. 2009: attention improves object representation in V4 field potentials.
- Fries et al. 2001; Taylor et al. 2005: attention and gamma synchrony.
- Friedman et al. 2012: crackling-noise relation in avalanches.
- Poil et al. 2012: E/I balance and joint emergence of avalanches and oscillations.
- Shew et al. 2009: dynamic range at criticality.
