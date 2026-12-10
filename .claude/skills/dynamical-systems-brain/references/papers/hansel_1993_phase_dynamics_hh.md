# Phase Dynamics for Weakly Coupled Hodgkin-Huxley Neurons
- Authors: D. Hansel, G. Mato, C. Meunier. Year: 1993. Journal: Europhysics Letters 23(5): 367-372. DOI: 10.1209/0295-5075/23/5/011. Drive: https://drive.google.com/file/d/1rs0y4j3Y7omZQuVGWMSaxKC0rrrNGtqO/view
- Type: model (theory + simulation)
- Read: full (6-page letter; equation block of the HH model partly scrambled by OCR, parameter values legible)

## Question
How do two HH neurons coupled by weak excitatory (alpha-function) synapses or electrical coupling lock in phase, and can phase reduction explain their behaviour?

## Data and methods
- Model: standard HH (modern sign): gNa = 120, gK = 36, gl = 0.3 mS/cm2; VNa = 50, VK = -77, Vl = -54.4 mV; C = 1 uF/cm2 (6.3 deg C). Single cell: stable rest (V = -65 mV at I = 0); inverted (subcritical) Hopf to spiking at I1 = 9.78 uA/cm2; spiking ends at I2 = 154.5 uA/cm2 by a normal (supercritical) Hopf.
- Synapse: I_syn = -g alpha(t - t0)(V - V_syn), alpha(t) = (t/tau) exp(-t/tau); V_syn = 30 mV in all runs (checked that results are qualitatively the same between 0 mV and VNa); tau = 2 ms (also 1 ms).
- Phase reduction (Kuramoto/Winfree; Ermentrout-Kopell): isochrons, phase response dPhi/dV computed numerically by the dephasing at long times of small perturbations; effective interaction Gamma(psi) = (1/T) integral over the cycle of Z(t+psi_i) p(t+psi_i, t+psi_j) dt. Stability of locked states from the antisymmetric part Gamma_-; common frequency from the symmetric part Gamma_+.
- Comparison with full simulations of the two coupled HH neurons (second-order integration scheme).

## Main results (with numbers)
- For I = 10 uA/cm2, tau = 2 ms, V_syn = 30 mV: Gamma(psi) needs several Fourier modes (0.383 + 1.379 sin(2 pi psi/T + 3.93) + 0.568 sin(4 pi psi/T + 0.11) + 0.154 sin(6 pi psi/T + 2.387)), unlike the single-sine form expected near a normal Hopf.
- Bifurcation of the phase dynamics: for small I only in-phase locking is stable; above a critical I* the in-phase state loses stability and two out-of-phase locked states (+/- psi*) appear via a pitchfork bifurcation. With tau = 1 ms in-phase never loses stability.
- Excitatory coupling reduces the common firing rate: f(g) = f(0)(1 + g Gamma_+(psi*)), with Gamma_+(psi*) < 0 in all cases tested; phase reduction matches full simulations up to g = 0.5 mS/cm2, where the rate reduction reaches 20% and amplitude effects break the approximation.
- Mechanism: the phase response dPhi/dV has a negative lobe (in the relative refractory period), so a depolarizing input there delays the next spike ("effective inhibition").
- Electrical coupling: no rate reduction, but bistability: in-phase and anti-phase locking coexist and are both stable.
- Locking is reached after 10-20 spikes; qualitative conclusions hold even when coupling current exceeds 10% of total current.

## Claims about criticality / dynamics and the evidence behind them
- Multistability of locking modes (in-phase vs. anti-phase) in 2 coupled neurons; the authors predict a "wealth of dynamical states" (clustering) in networks. Evidence: analytical phase model + direct simulation of 2 cells, not networks.
- The sign of coupling seen in the data (excitatory synapse) does not determine the sign of the effective interaction; it depends on the phase response curve (PRC) shape and synaptic time constant.

## Limitations and criticisms
- Stated: valid for weak coupling (limit cycle shape only weakly changed); breaks at about 20% rate change.
- Own: only 2 identical neurons, no noise, no heterogeneity, no delays. Phase reduction requires a stable limit cycle in each unit; cortical neurons in vivo fire irregularly, and scalp EEG oscillations are population rhythms, so the PRC of a single HH cell is not what we can estimate from EEG.

## Relevance to this project
- Axis: Synchrony. Our Kuramoto-type indices (`synchrony_criticality/kuramoto.py`: `kuramoto_order_parameter`, `metastability`; `plv.py`; `phase_coherence.py`) implicitly use a phase-oscillator picture. This paper is the classic warning that (i) coupling sign and phase-locking sign can differ, (ii) multiple locked states can coexist, and (iii) the single-harmonic (sin) Kuramoto coupling is not generic for spiking neurons.
- Detection in data: multistable locking would appear as a multimodal distribution of relative phase (e.g. peaks at 0 and pi) or switching between them; check the histogram of phase differences instead of only PLV/R magnitude. With 19 scalp channels and volume conduction, zero-lag peaks are confounded; use lag-insensitive measures (`lag_insensitive.py`, imaginary coherency/wPLI) and ICA source phases.
- For photic stimulation (IPS): the cortex is a forced oscillator; the PRC view predicts Arnold tongues (n:m entrainment depending on flash frequency and intrinsic alpha). This paper gives the theory for the interaction function; a data analogue is the phase-locking of EEG to flash phase as a function of flash rate.

## Key equations / definitions
- Phase on and near the limit cycle via isochrons: dPhi/dt = 1 unperturbed; with coupling dPhi_i/dt = 1 + Z(Phi_i) p(Phi_i, Phi_j).
- Averaged phase model: dpsi_i/dt = Gamma(psi_i - psi_j); Gamma(psi) = (1/T) int_0^T Z(t+psi_i) p(t+psi_i, t+psi_j) dt.
- Locked state psi* stable iff dGamma_-/dpsi < 0 at psi*; common frequency f(g) = f(0)(1 + g Gamma_+(psi*)).

## Related papers cited that we should know
- Kuramoto 1984 (book): Chemical Oscillations, Waves and Turbulence - phase reduction.
- Winfree 1980 (book): The Geometry of Biological Time - isochrons, phase resetting.
- Ermentrout & Kopell 1990/1991: phase models for neural oscillators.
- Sherman & Rinzel 1992: anti-phase locking of electrically coupled model neurons.
- Golomb, Hansel, Shraiman & Sompolinsky 1992: clustering in globally coupled phase oscillators.
- Gray, Konig, Engel & Singer 1989: synchronized gamma in cat visual cortex (motivation).
