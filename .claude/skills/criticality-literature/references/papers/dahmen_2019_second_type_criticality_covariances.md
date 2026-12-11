# Second type of criticality in the brain uncovers rich multiple-neuron dynamics
- David Dahmen, Sonja Grün, Markus Diesmann, Moritz Helias, 2019, PNAS 116(26):13051–13060. DOI: 10.1073/pnas.1818972116. PMID 31189590, PMC6600928. (Published version of the preprint cited by Wilting & Priesemann 2019: Dahmen, Diesmann & Helias 2016, arXiv:1605.04153, "Distributions of covariances as a window into the operational regime of neuronal networks"; arXiv is blocked here, so the PNAS version was read.)
- Drive: not on Drive (full text via PubMed Central)
- Type: theory + empirical (macaque motor cortex spikes)
- Read: full main text (results, figures, discussion; methods/SI equations only as quoted in the main text; the last ~10k characters — rest of discussion, methods — were skimmed)

## Question
Macaque motor cortex spiking shows weak, fast population fluctuations and near-zero mean pairwise correlations — no avalanche signatures. Is the network therefore far from criticality, or can it be critical in another way?

## Data and methods
- Utah array 10 × 10, 400 µm spacing, 4 × 4 mm motor cortex (between arcuate and central sulcus), reach-to-grasp task; 155 neurons; spike counts in T = 400 ms after trial start, 141 trials; population activity binned at 5 ms.
- Theory: linear-response relation between time-lag-integrated covariances c and effective connectivity W (independent of neuron model, delays, time constants); dynamical mean-field + disordered-systems (spin-glass) methods give the mean and width of the covariance distribution as functions of the spectral radius (largest bulk eigenvalue) λ_max of W.
- Robustness: E–I (Dale) networks, distance-dependent connectivity, log-normal weights/rates, correlated input; spiking LIF simulations (synaptic strengths 0.1–1.1 mV → λ_max 0.1 to ≈1).
- Statistic: normalised width Δ = δc_ij / c_ii (SD of cross-covariances over mean variance), bias-corrected for finite data.
- PCA of spike counts, participation ratio, autocovariances of PC projections.

## Main results
- Measured Δ = 0.15. With N ≥ 10^4 neurons below the array, λ_max = sqrt(1 − sqrt(1/(1 + NΔ²))) ≲ 1 → **close to the critical value 1** (instability of the linearised dynamics).
- Mean covariance ≈ 0 → population (mean) mode strongly stabilised by inhibition (negative outlier eigenvalue): inhibition-dominated, balanced, asynchronous-irregular.
- PCA: continuous PC spectrum, dimensionality (participation ratio) **21.2**, and timescale of PC projections decreases gradually with PC index, as predicted.
- Mode timescale τ_mode = τ_nrn / (1 − λ); variance ∝ 1/(1 − λ)².

## Claims about criticality / dynamics
Two types of criticality (Table 1):
- **Case 1, dynamically balanced criticality** (edge of chaos-like): many bulk eigenvalues near Re(λ) = 1 from heterogeneous connectivity; population activity fast and weak; covariances with low mean and large width; gradual PCA spectrum, 1 < dim ≪ N; invisible in population averages. Found in motor cortex.
- **Case 2, avalanche criticality**: single population eigenvalue near 1 (E ≈ I feedback); slow strong population fluctuations, positive mean covariance, one dominant PC — visible in coarse-grained measures (LFP, EEG).
The two can coexist; the branching-parameter view covers only Case 2 (in inhibition-dominated networks the effective population branching parameter is negative).

## Limitations and criticisms
- Stated: linear-response theory; inference depends on assumed N; homogeneous-random-network derivation (checked numerically for other topologies); modes cannot be identified directly from subsampled data.
- Own: λ_max depends on N, which is not measured; one area, one task epoch.

## Relevance to this project
- **Axis Chaos / edge of chaos** (`edge_of_chaos/`): this is the "λmax of Dahmen et al." referred to in the skill — a covariance-width estimator of distance to instability that does not use avalanches. It needs many single neurons; **not applicable to 19-channel scalp EEG** (volume conduction makes covariances positive and broad for other reasons). Conceptual lesson: scalp EEG (a population/coarse projection) can only see Case 2 (avalanche/population-mode) criticality; absence of avalanche signatures in EEG does not rule out edge-of-chaos criticality in the microcircuit, and vice versa (cf. Kanders 2017, "avalanche and edge-of-chaos criticality do not necessarily co-occur").
- PCA dimensionality and PC timescales of our ICA/channel data are a cheap analogue to report.

## Key equations
λ_max = sqrt(1 − sqrt(1/(1 + N Δ²))); Δ = δc_ij / c_ii; τ_mode = τ_nrn / (1 − λ).

## Related papers cited that we should know
van Vreeswijk & Sompolinsky 1996 (balanced state); Renart 2010 (asynchronous state); Sompolinsky, Crisanti & Sommers 1988 (transition to chaos); Toyoizumi & Abbott 2011 (noise-driven networks, memory at edge of stability); Hennequin 2014 (stability-optimised circuits); Mora & Bialek 2011.
