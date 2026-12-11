# The simplest maximum entropy model for collective behavior in a neural network
- Gašper Tkačik, Olivier Marre, Thierry Mora, Dario Amodei, Michael J. Berry II, William Bialek, 2013, Journal of Statistical Mechanics: Theory and Experiment P03011. DOI 10.1088/1742-5468/2013/03/P03011 (from Undermind metadata; text read was arXiv:1207.6319v1). Not on Drive (Undermind, cite key Tka12).
- Type: empirical + model (maximum entropy)
- Read: full (arXiv version)
- Reading-list entry #86.

## Question
What does the simplest maximum-entropy model that matches only the distribution of the number of simultaneously spiking neurons, P_N(K), reveal about collective behaviour, and does it point to criticality?

## Data and methods
- Salamander retina, 19 s naturalistic movie (swimming fish, plants) repeated 297 times; 160 of ≈ 200 ganglion cells in a patch; 20 ms binary bins; random subsets N = 20, 40, 80, 160.
- Model: P_N(σ) = Z^(−1) exp[−V_N(K)], K = ½ Σ(σ_i + 1); constraint P_N(K) (all moments of K). V_N(K) = −ln P_N^exp(K) + S_N(K) + ln Z_N with S_N(K) = ln C(N, K). Errors from random halves of the recording.
- "Temperature" β: P ∝ exp(−β V_N(K)); β = 1 = data; s = ∂… relations: ∂s/∂ε = β, C = k_B β² (−∂²s/∂ε²)^(−1).
- Silence probability P_silence = 1/Z → free energy.

## Main results
- P_40(K) differs strongly from independence although pairwise correlations are weak (|C| mostly small; significance threshold ≈ 0.01).
- Extensive scaling V_N → N ε(K/N), S_N → N s(K/N); extrapolated s ≈ β0 ε with β0 = 0.999 ± 0.004.
- If s = ε exactly, s'' = 0 → diverging specific heat at β = 1 (unusual critical point) — inferred, not measured.
- Free energy per neuron f∞ = −0.0051 ± 0.00003; total entropy ≈ 0.2 per neuron; energy–entropy cancellation to ≈ 5%.

## Claims about criticality / dynamics and the evidence
- The network is near an unusual critical point in the statistical sense (s ≈ ε). Presented as a suggestion; small free energy could have other explanations (phase coexistence, near-zero-entropy state).

## Limitations and criticisms
- Authors: model discards cell identity; extrapolation from ≤ 160 cells; minimal model.
- Own: static statistics only; common input (Macke et al. 2011) and latent variables can generate such P(K) shapes; no dynamics.

## Relevance to this project
- Axis: conceptual. Thermodynamic (statistical) criticality ≠ avalanche/branching criticality. The P(K) idea (distribution of how many channels are simultaneously active) is however directly computable on our binarized EEG per sample/bin and is what our avalanche sizes are built from; comparing P(K) to an independent-channel binomial with the same rates is a simple, interpretable check of co-activation beyond rates (with the caveat that volume conduction inflates co-activation).

## Key equations / definitions
- K = ½ Σ(σ_i + 1); P_N(σ) = Z^(−1) e^(−V_N(K))
- S_N(K) = ln C(N,K); V_N(K) = −ln P_N(K) + S_N(K) + ln Z_N
- ∂s/∂ε = β; C = k_B β² (−∂²s/∂ε²)^(−1)

## Related papers cited that we should know
- Jaynes 1957; Schneidman et al. 2006: weak pairwise correlations imply strongly correlated states.
- Mora & Bialek 2011: are biological systems poised at criticality?
- Macke, Opper & Bethge 2011: common input explains higher-order correlations.
- Derrida 1981: random energy model.
