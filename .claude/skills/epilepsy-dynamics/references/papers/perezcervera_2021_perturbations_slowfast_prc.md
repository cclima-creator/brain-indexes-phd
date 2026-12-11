# Perturbations both trigger and delay seizures due to generic properties of slow-fast relaxation oscillators
- Pérez-Cervera A, Hlinka J. 2021. PLoS Computational Biology 17(3):e1008521. DOI: 10.1371/journal.pcbi.1008521. Source: PubMed Central PMC8032201 (full text XML)
- Type: model / theory (phase reduction of planar relaxation oscillators)
- Read: full (equations partly garbled in XML but reconstructable; figures only via captions)

## Question
Why can the same kind of perturbation (an interictal epileptiform discharge, IED, or a stimulation pulse) either trigger a seizure or delay/prevent it? Which generic property of slow-fast (relaxation-oscillator) seizure models determines the outcome?

## Data and methods
- No data. Planar slow-fast systems x' = f(x,y), y' = ε g(x,y) with cubic (S-shaped) fast nullcline (slow manifold), two attracting branches (low activity = interictal; high = seizure) and a repelling middle branch; folds give relaxation oscillations (periodic seizure/interictal switching).
- Model 1 ("phenomenor", from Chang et al. 2018): v' = -τx (v^3 + v^2 - a), a' = τa (tanh(c(h - v)) - a0), h = hm·a - hn; parameters τx = 1, τa = 0.001, c = 1000, hn = 0.86, hm = 1.6, a0 = 0.5; period T ≈ 508.42. v = firing rate, a = excitability.
- Model 2: 2-D reduced Epileptor v' = 1 + I_app - v^3 - 2v^2 - z, z' = (τz/s)(c(v - v0) + z), τz = 1/2857, I_app = 3.1, three parameter sets that change only the slow nullcline slope: P+ (v0 = -2, c = -4, s = -1, T ≈ 2181.6), P0 (v0 = -1.5, c = -16, s = -1, T ≈ 695.7), P- (v0 = -0.1, c = 2.4, s = 1, T ≈ 7333.3).
- Tools: isochrons (sets of equal asymptotic phase), phase response curves PRC(A, θ) for delta pulses of amplitude A in the fast (v) direction, computed by a Newton continuation method; isochrons via the infinitesimal PRC and backward integration; Tikhonov's theorem for convergence time t_h = O(ε |log ε|); phase map θ_{i+1} = θ_i + PRC(A, θ_i) + Ts/T for periodic pulse trains; fixed points PRC = -Ts/T give phase locking. RK78 integration, tolerance 1e-14.
- Seizure counting: upward crossing of v = 0; Δ = (perturbed seizure count)/(unperturbed count); pulse trains periodic N(Ts, 0) or jittered N(Ts, (0.05 Ts)^2); amplitudes up to 0.8 (phenomenor) and 1.8 (reduced Epileptor).

## Main results
- In the singular limit isochrons are lines of constant slow variable, so small pulses on the low branch produce no phase shift; at finite ε isochrons tilt by O(ε) and the sign of the tilt is set by how the slow vector field g varies along the fast direction (monotonic g -> constant sign).
- Consequence: a positive pulse on the interictal branch that does not cross the repelling branch DELAYS the next seizure (negative PRC); one that crosses it ADVANCES (triggers) the seizure. The PRC has a discontinuity at the critical phase θ* where the pulse reaches the repelling branch; largest delays occur just before θ*.
- Phenomenor: distance between the lower branch and the slow nullcline ≈ 0.1 -> pulses with A < 0.1 have nearly zero effect except near the fold; A > 0.1 can delay. Example: A = 0.25 with intervals N(50, 3^2) -> seizures; A = 0.5 with N(30, 2^2) -> seizures avoided.
- Seizure prevention = phase locking of the oscillator on the low branch: requires A large enough to push the trajectory above the slow nullcline (net backward slow displacement) and inter-pulse interval Ts < Ts* = T·|Δθ*| (Δθ* = maximal delay). The bifurcation curve of the phase map bounds the seizure-suppression region in (A, Ts) space. Jitter in Ts reduces robustness of locking (probability of t_s > Ts*).
- Reduced Epileptor: three parameter sets with nearly identical unperturbed oscillations respond very differently to the same pulse trains; P- (slow nullcline closest to lower branch) locks at the smallest amplitudes and over the widest Ts range. Slow-variable polarity is opposite in phenomenor (excitability) and Epileptor (permittivity), but the prevalent effect of positive pulses on the low branch is delay in both.
- General message: models fitted only to unperturbed seizure dynamics may give wrong predictions for stimulation; the slow nullcline position must be constrained (e.g., by stimulation data).

## Claims about criticality / dynamics and the evidence behind them
- Claim: the dual (pro- and anti-ictal) role of IEDs and stimulation is a generic property of slow-fast relaxation oscillators, not of specific biology. Evidence: analytic geometric argument (isochron tilt from slow vector field) + numerics on two models. Restricted to planar models; higher-dimensional extension only suggested (Epileptor simulations in Chang 2018).
- Seizure onset here = fold (saddle-node) of the fast subsystem driven by slow variable; no stochastic criticality.

## Limitations and criticisms
- Stated: planar models only, monotonic slow field, positive pulses on lower branch; generalization to higher dimensions pending; how to estimate slow nullcline from data is open.
- Own: assumes the epileptic tissue behaves as a self-sustained relaxation oscillator with deterministic periodic seizures (realistic in high-K+ slices, less so in human epilepsy where interseizure intervals are highly irregular and noise-driven transitions may dominate); pulses only in the fast direction; "seizure" defined by a single threshold crossing.

## Relevance to this project
- Axes: Synchrony (phase response, phase locking to a periodic drive) and Chaos/dynamics (slow-fast structure).
- PPR: IPS is literally a periodic pulse train of amplitude A (luminance/contrast) and interval Ts (1/flash frequency) applied to cortex. This paper gives a formal reason why the PPR depends jointly on flash frequency and intensity and why a stimulus can be either provocative or protective: in a slow-fast picture, trains in some (A, Ts) regions trigger transitions, in others lock the system on the "normal" branch. It predicts a non-monotonic, two-parameter sensitivity map, analogous to the clinical photosensitivity range (lower/upper frequency limits). Caveat: PPR is generally modelled as a resonance/entrainment or bistable switch in visual cortex, not a periodic seizure oscillator; the analogy holds only if a slow variable (e.g., excitability rising during the train) exists.
- What to compute/check: phase-locking of EEG to flashes (`synchrony_criticality/plv.py`, `phase.py`) as function of flash frequency, and whether PPR onset is preceded by changes in the per-flash response (empirical PRC-like analysis: does the response to each flash shift the phase of ongoing alpha differently in PS vs NPS?). With ~19 scalp channels and a 5-ICA-component reconstruction, phase estimates are spatially smeared; use component-level phases rather than channel pairs.

## Key equations / definitions
- Slow-fast: x' = f(x,y), y' = ε g(x,y); slow manifold S = {f = 0}; folds at ∂x f = 0.
- PRC(A, θ) = θ̄ - θ (phase after pulse minus before).
- Pulse-train phase map: θ_{i+1} = θ_i + PRC(A, θ_i) + Ts/T; locking when PRC(θ, A) = -Ts/T.
- Locking boundary Ts* = T·|Δθ*|.

## Related papers cited that we should know
(The reference list was not in the retrieved text; the first two are named in the text, the others are inferred from context and should be checked.)
- Chang et al. 2018 (Nat Neurosci) - experimental and model basis (phenomenor).
- Jirsa et al. 2014 (Brain) - Epileptor.
- Proix et al. 2014 (J Math Neurosci) - permittivity coupling, reduced 2-D Epileptor.
- Kuehn 2015 (Multiple Time Scale Dynamics, book) - slow-fast theory.
- Ermentrout & Terman 2010 - phase reduction, PRCs in neuroscience.
- Pérez-Cervera, Seara & Huguet 2020 (SIAM / J Math Neurosci) - computing PRCs beyond weak perturbations (continuation method).
- Izhikevich 2007 - PRCs of relaxation oscillators.
