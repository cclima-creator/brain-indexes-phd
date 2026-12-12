# Ch. 7 - Synchronization of Synaptically-Coupled Neural Oscillators (P.C. Bressloff, S. Coombes), pp. 83-114

- Read status: FULL (equations partly garbled by OCR; reconstructed from context and standard theory).

## Sections
7.1 Neural oscillator models (conductance-based; Class I/II excitability; phase resetting curves; periodic forcing; integrate-and-fire) - 7.2 Mutual synchronization (network model; weak coupling; strong coupling) - 7.3 Synaptically generated travelling waves - Appendix (HH and Morris-Lecar parameters).

## Main ideas (own words)
- Seizure = initiation of synchronous discharge (a few thousand layer-V intrinsically bursting pyramidal cells as pacemakers) + propagation (vertical then horizontal, 6-9 cm/s in disinhibited slices). Douglas-Martin canonical microcircuit. Bicuculline (GABA_A block) simplifies to purely excitatory networks, with caution. Bursting = fast spiking subsystem modulated by a slow variable that sweeps the fast system through bifurcations (slow-fast; precursor of the Epileptor logic).
- **Single cell**: Hodgkin-Huxley reduced to 2-D (V, U) by equivalent potentials; Morris-Lecar as planar model.
- **Class I excitability**: oscillations start at arbitrarily low frequency via saddle-node on invariant circle (SNIC). **Class II**: start at non-zero frequency via Hopf. Morris-Lecar can do both.
- **PRC** R(theta): Type I (always positive, near SNIC R ~ 1 + cos theta) vs Type II (negative region, HH and Class II ML). Phase model: dtheta/dt = Omega + Delta I(t) R(theta).
- **Periodic forcing**: frequency-locking (p:q), phase-locking, Arnold tongues, devil's staircase. For IF neurons with sinusoidal forcing the firing-time map gives mode-locking almost everywhere when non-invertible; dominant locks 1:1, 3:4, 2:3, 3:5; low-order ratios dominate. Averaging gives dphi/dt = DeltaOmega + eps H(phi), H = convolution of PRC with forcing; synchrony exists if DeltaOmega + eps H(0) = 0 and is stable if H'(0) < 0 (sign convention as in chapter).
- **Weak coupling network**: phase-difference model, H = PRC convolved with synaptic waveform (alpha function, rise rate alpha, axonal delay tau_a). Results: two Type I neurons with fast excitatory synapses relative to refractoriness do **not** synchronize (excitation desynchronizes); inhibition synchronizes; Type II PRCs allow excitatory synchrony; delays create alternating stable/unstable bands and multistability. Mirollo-Strogatz: pulse-coupled IF with instantaneous excitation synchronize. Global networks: splay (asynchronous) state, clusters; splay loses stability through a Hopf bifurcation at critical alpha, then a global heteroclinic bifurcation to near-synchrony (order parameter <r^2> from 0 to ~1, Fig. 7.15).
- **Strong coupling**: slow synapses reduce IF networks to a Wilson-Cowan-like rate model; phase-locked states can desynchronize via discrete Hopf bifurcations in firing times (quasiperiodic ISIs), inhibitory networks show oscillator death (finite N, slow synapses), mixed E/I networks produce bursting; deterministic fluctuations grow with faster synapses.
- **Travelling pulses** in 1-D IF networks with exponential kernel W(x): pulses exist only above a critical coupling g; fast branch stable, slow unstable; with large axonal delays the fast branch can lose stability by Hopf -> "lurching" waves (thalamic spindles, ~1 cm/s, effective delay ~100 ms from T-current rebound) vs smooth cortical waves (~10 cm/s). Velocity scales as a power of g (c ~ alpha sqrt(g/2) for tau_a = 0, OCR uncertain).

## Key equations
- C dV/dt = -F(V,...) + I_s + I (7.1)
- dtheta/dt = Omega + Delta I(t) R(theta) (7.13)
- H(phi) = (1/2pi) integral R(theta) P(theta + phi) dtheta (7.37); synchrony stability from sign of H'(0)
- alpha synapse J(t) = alpha^2 t e^(-alpha t) Theta(t), shifted by tau_a (7.30)
- Firing-time synchrony order parameter r^2 (7.45), averaged <r^2>.

## Evidence type
Mathematical analysis and simulation; links to slice data (Golomb-Ermentrout, Traub).

## Limits
Identical oscillators, all-to-all coupling, regular spikers (bursters only conjectured), weak-coupling assumption likely violated in hippocampus (few inputs fire a cell, gap junctions). No noise, no heterogeneity beyond brief mentions.

## Relevance to our project
- **Excitability class and the PPR**: a Hopf (Class II) route means oscillation appears at a finite frequency with growing amplitude (finite-frequency resonance, possible critical slowing), a SNIC route means arbitrarily slow onset. Photic driving resonances and the PPR's frequency window (typically most provocative around 15-20 Hz) fit a resonant, Hopf-like picture near the alpha/beta generator.
- **Synchrony axis**: Kuramoto-type order parameters (`synchrony_criticality/kuramoto.py`) are the population analogue of r^2 here. Key theoretical point: excitation does not automatically synchronize; inhibition and delays matter. So an increase of synchrony in PS under IPS is not by itself evidence of "more excitation".
- **Periodic forcing theory (with Ch. 8)**: IPS is periodic forcing of a population oscillator. Expect Arnold-tongue structure: 1:1 and 1:2/2:1 locking (fundamental and harmonic/subharmonic photic driving), irregular dynamics between tongues. PS may have wider tongues (stronger effective coupling to the stimulus, or lower damping). Index idea: locking width = range of flash frequencies with significant 1:1 or n:m phase locking, per subject.
- **Bifurcation in firing times -> quasiperiodicity**: Chaos-axis indices (0-1 test, LZ) may pick up quasiperiodic or irregular states between tongues; do not interpret any irregularity as chaos without surrogates.
- **Scalp constraint**: single-neuron PRCs cannot be measured on scalp; but a macroscopic PRC can be estimated from how flash phase relative to ongoing alpha changes the response (phase-dependent responses).
