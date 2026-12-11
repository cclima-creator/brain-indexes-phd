# Criticality meets learning: Criticality signatures in a self-organizing recurrent neural network
- Bruno Del Papa, Viola Priesemann, Jochen Triesch, 2017, PLoS ONE 12(5):e0178683. DOI: 10.1371/journal.pone.0178683. PMID 28552964, PMC5446191
- Drive: not on Drive (full text via Undermind, cite key Pap17)
- Type: model
- Read: full (via Undermind)

## Question
Does a recurrent network whose plasticity supports learning (SORN) also show avalanche criticality signatures, and what do input and noise do to them?

## Data and methods
- SORN: 200 excitatory + 40 inhibitory binary neurons; E→E, E→I, I→E; no I→I or autapses.
- Plasticity: STDP (η = 0.004), iSTDP (η_inh = 0.001), synaptic normalisation, structural plasticity (p_SP = 0.1 for N_E = 200, new weight 0.001), intrinsic plasticity toward target rate μ_IP = 0.1 (η_IP = 0.01). 1 step ≈ 10–20 ms.
- Noise: Gaussian membrane noise σ² = 0.05 (varied; also random spikes; noise on subsets only).
- Inputs: 10 random "letters" each activating 2% of E neurons; counting task and random-sequence task.
- Avalanches: population activity a(t) thresholded at θ = half mean activity (integer); avalanche = run above θ; S = Σ (a − θ), T = run length.
- Fit: `powerlaw` package, MLE; T in [6, 60], S in [10, 1500]; compared to power law with cutoff.

## Main results
- After self-organisation with noise: power laws, duration α ≈ 1.45, size τ ≈ 1.28 (≈1 decade in T, 2 in S); not the mean-field branching values (2, 3/2).
- Scaling relation predicts ⟨S⟩(T) exponent (α−1)/(τ−1) ≈ 1.6, measured ≈ 1.3 → mismatch.
- Signatures only at intermediate noise; too low/high noise or noise on a subset abolish them. Plasticity needed to reach the regime, not to maintain it.
- Input onset flattens distributions transiently; readaptation restores power laws. During structured learning tasks power laws are absent; task performance > 90% (counting, no noise) and ~> 88% (random sequences, L ≤ 100); noise harms performance.

## Claims and evidence
Learning-capable networks can show criticality signatures in spontaneous activity, but these are disrupted by structured input; power laws alone do not prove a critical point.

## Limitations and criticisms
- Stated: power laws are only signatures; short ranges; scaling-relation mismatch.
- Own: avalanche definition by thresholding a continuously active population signal (no silent pauses) — exponents depend on θ (cf. Villegas 2019; Priesemann & Shriki 2018).

## Relevance to this project
- Our scalp EEG is also a continuously active signal; this paper's thresholded-population avalanche definition is the analogue, and shows exponents far from 3/2 with a failing scaling relation can still be called "signatures". Stimulus/task input disrupts signatures — expect IPS to change avalanche statistics independently of any change in "criticality". Report the scaling relation and its mismatch.

## Key equations
a(t) = Σ x_i(t); S = Σ (a(t) − θ); ⟨S⟩(T) ~ T^((α−1)/(τ−1)).

## Related papers cited that we should know
Lazar, Pipa & Triesch 2009 (SORN); Priesemann 2014; Levina 2007; Zierenberg 2018.
