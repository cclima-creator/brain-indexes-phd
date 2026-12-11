# A large-scale circuit mechanism for hierarchical dynamical processing in the primate cortex
- Rishidev Chaudhuri, Kenneth Knoblauch, Marie-Alice Gariel, Henry Kennedy, Xiao-Jing Wang, 2015, Neuron 88(2):419–431. DOI: 10.1016/j.neuron.2015.09.008 (version read: bioRxiv preprint, DOI 10.1101/017137). PMID 26439530, PMC4630024
- Drive: not on Drive (full text via Undermind, cite key Cha15)
- Type: model (starred in Wilting & Priesemann 2019: hierarchical processing near a phase transition)
- Read: full (preprint version; page numbers refer to it)

## Question
How does a hierarchy of intrinsic timescales (fast sensory, slow association areas) arise from a large-scale circuit model built on measured macaque connectivity?

## Data and methods
- 29 macaque cortical areas; directed weighted tract-tracing connectivity (Markov et al.): 536 connections (66% density), strength = FLN; hierarchy h_i from laminar SLN data.
- Each area: E and I firing-rate populations, threshold-linear. Excitatory inputs (local + long-range) scaled by (1 + η h_i), **η = 0.68** — gradient of excitation, motivated by spine counts increasing along the hierarchy.
- Parameters: τ_E = 20 ms, τ_I = 10 ms; β_E = 0.066, β_I = 0.351 Hz/pA; w_EE = 24.3, w_IE = 12.2, w_EI = 19.7, w_II = 12.5 pA/Hz; μ_EE = 33.7, μ_IE = 25.3 pA/Hz.
- Nonlinear variant with NMDA: τ_N = 60 ms, γ = 0.641, w_EE = 250.2 pA, w_EI = 8.110 pA/Hz, w_IE = 303.9 pA, w_II = 12.5 pA/Hz.
- Timescale: autocorrelation of area activity, fitted with 1 or 2 exponentials over the range from 1 to 0.05 (double used only if single-fit error ≥ 8× worse; then amplitude-weighted). Some tests: time to return within 5% of baseline after a pulse.
- Lesions: remove the excitation gradient, remove/scramble long-range projections; visual vs somatosensory input.

## Main results
- Timescales from **~20 ms (sensory) to seconds (association; up to ~4 s in Fig. 3)**; ordering not strictly monotonic; depends on input site (somatosensory input → different hierarchy).
- Removing the gradient collapses the range; removing or scrambling long-range connections disrupts it → both local heterogeneity and specific long-range wiring needed.
- Nonlinear model: increasing recurrent excitation approaches a bifurcation to bistability (persistent activity); slowest timescale around the low state grows from ~60 ms to ~0.4 s (critical slowing down near the transition).

## Claims about criticality / dynamics
Areas higher in the hierarchy sit closer to a dynamical instability (bifurcation), which lengthens intrinsic timescales (critical slowing down) and enables persistent activity. The paper does not claim the cortex is at a critical point; it is a distance-to-bifurcation account of a timescale hierarchy (which Wilting & Priesemann reinterpret as a hierarchy of distances to criticality, m closer to 1 in higher areas).

## Limitations and criticisms
- Stated: two populations per area; threshold-linear main model cannot show multistability; 29 areas, no delays, no subcortex/neuromodulation; simplified inputs.
- Own: timescale ∝ proximity to an instability is generic for linearised dynamics (τ = 1/|λ_max|) — the same logic as τ = −Δt/ln m in a branching process.

## Relevance to this project
- Links "distance to criticality" to a measurable **intrinsic timescale per region**. For EEG we can estimate autocorrelation timescales per channel/ICA component (and MR m) and test whether they differ front-to-back, between PS/NPS, or under ayahuasca. Edge-of-chaos axis (`edge_of_chaos/`): λ_max near 0 ↔ long timescale.

## Key equations
τ_E dv_E/dt = −v_E + β_E[(1 + η h_i)(w_EE v_E + μ_EE Σ FLN_ij v_E^j) − w_EI v_I + I_ext]_+.

## Related papers cited that we should know
Murray et al. 2014 Nat Neurosci (hierarchy of intrinsic timescales); Markov et al. 2014 (connectivity); Chen, Hasson & Honey 2015; Wang 2002 (NMDA-based persistent activity).
