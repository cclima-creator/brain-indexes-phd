# Thermodynamics and signatures of criticality in a network of neurons
- Gašper Tkačik, Thierry Mora, Olivier Marre, Dario Amodei, Stephanie E. Palmer, Michael J. Berry II, William Bialek, 2015, PNAS 112(37):11508–11513. DOI 10.1073/pnas.1514188112. Not on Drive (Undermind, cite key Tka15).
- Type: empirical + model (maximum entropy, statistical criticality)
- Read: full main text (Supporting Information only as cited in main text)
- Reading-list entry #87.

## Question
Does the probability distribution of population spike patterns of a retinal network show thermodynamic signatures of a critical point (entropy ≈ energy, diverging specific heat at the operating point)?

## Data and methods
- Larval tiger salamander retina; naturalistic movies (fish swimming); 160 stable RGCs over ≈ 2 h (≈ 2×10^6 spikes); binary patterns in 20 ms bins (10 and 40 ms similar).
- Direct counting: energy E = −ln P(σ); S(E) = ln N(E). Maximum-entropy "K-pairwise" model: E = −Σ h_i σ_i − ½ Σ J_ij σ_i σ_j − V(K), matching rates, pairwise correlations and P(K); subnetworks up to N = 120.
- Fictitious temperature T: P(σ; T) ∝ exp(−E/T); T = 1 = data. Heat capacity C(T) vs N. Correlation-strength scan α at fixed rates (α = 0 independent, 1 data).

## Main results
- Entropy ≈ 0.15 bits/neuron (N = 160 → ≈ 1.67×10^7 accessible patterns).
- S/N = (0.974 ± 0.021) E/N − 0.005 ± 0.003 (direct counts, extrapolated): close to S = E.
- C(T) peaks near T = 1; peak moves toward T = 1 and C/N grows with N (superlinear C). Specific heat per neuron also peaks near α = 1.
- Independent heterogeneous-rate model fails: predicted repeat probability < 10^-9 vs measured ≈ 0.04; extensive C only. Model learned on 1/10 of the data still shows the peak (few % variation).

## Claims about criticality / dynamics and the evidence
- The retinal population code is poised near a (statistical) critical point. Evidence: S ≈ E, specific heat peak at the data point growing with N, specificity to α = 1. Tuning possibly via adaptation (hypothesis).

## Limitations and criticisms
- Authors: finite N and extrapolation; inference from finite data; fluctuating latent inputs can be rewritten as interactions; stimulus-driven correlations considered but cause not identified.
- Own/critics: Schwab, Nemenman & Mehta 2014 and Aitchison, Corradi & Latham 2016 show that latent fluctuating variables generate Zipf/thermodynamic criticality without fine-tuning; this is static (equal-time) statistics, not dynamical or avalanche criticality.

## Relevance to this project
- Axis: Avalanches (conceptual distinction only). Thermodynamic criticality is a different notion from avalanche/branching criticality and edge of chaos; it should not be conflated in the thesis. Not applicable to 19-channel scalp EEG (needs many binary units). Useful as a cautionary example of latent-variable explanations (relevant to EEG, where common sources/volume conduction are strong latent drivers).

## Key equations / definitions
- E(σ) = −ln P(σ); S(E) = ln N(E); dS/dE = 1 at typical energy
- E = −Σ h_i σ_i − ½ Σ J_ij σ_i σ_j − V(K), K = Σ σ_i
- P(σ; T) = Z(T)^(−1) exp[−E(σ)/T]

## Related papers cited that we should know
- Tkačik et al. 2013 (J Stat Mech): simplest maximum entropy model.
- Tkačik et al. 2014: collective behavior in large sensory networks.
- Schwab, Nemenman & Mehta 2014: Zipf's law and criticality without fine-tuning.
- Mora, Deny & Marre 2015: dynamical criticality in retina.
- Beggs & Plenz 2003; Friedman et al. 2012.
- Jaynes 1957: maximum entropy.
