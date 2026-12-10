# Avalanche and edge-of-chaos criticality do not necessarily co-occur in neural networks
- Karlis Kanders, Tom Lorimer, Ruedi Stoop, 2017, Chaos 27: 047408 (received 26 Sep 2016, published 7 Apr 2017). DOI: 10.1063/1.4978998. Drive: https://drive.google.com/file/d/1O5kO4kiD3LB-4JI5f8wnJfRhinVBmEPa/view
- Type: model
- Read: full (main text, appendix on fitting, avalanche shapes and Lyapunov spectra, references).

## Question
Are avalanche criticality (scale-free avalanches, branching-type transition) and edge-of-chaos criticality (largest Lyapunov exponent λ1 = 0) the same phenomenon? Previous evidence for co-occurrence used networks of binary or rate units without intrinsic node dynamics (Haldeman & Beggs 2005; Magnasco et al. 2009). Here: a recurrent spiking network of Rulkov map neurons.

## Data and methods
- Network: N = 128 Rulkov neurons (102 excitatory, 26 inhibitory), directed sparse graph, connection probability ≈ 4% (4 excitatory + 1 inhibitory presynaptic partners each, in-degree 4-5), inhibitory weights 3x excitatory (w = 1.8 vs 0.6), global coupling scale W is the control parameter.
- Rulkov map parameters: α = 3.6, μ = 0.001, σ = 0.09 (silent), β = 0.133; subcritical Neimark-Sacker bifurcation at σ = 0.101684 (class II). One "leader" excitatory neuron set to σ = 0.103 (intrinsically, weakly chaotic spiking). Synaptic current: decay γ = 0.75, reversal potentials 0 and −1.1, external Poisson input per neuron with p_ext = 6e−4 per step, w_ext = 0.6.
- Simulations: 5e5 steps, first 5000 discarded; for each W, 50 runs selected whose mean inter-event interval ⟨IEI⟩ lies within μ ± σ/1.5 of its distribution.
- Avalanches: Δt = ⟨IEI⟩ of the network; avalanche = maximal run of non-empty bins; size S = number of spikes; lifetime T = number of bins. Fits: discrete truncated power law and truncated exponential by MLE (Deluca & Corral 2013), 1000 surrogate datasets, KS-based p-value; lower bound a = lowest value with p > 0.05; upper bound b "conveniently chosen".
- Criticality tests: insensitivity of P(S) to bin width Δt' = m⟨IEI⟩, m ∈ {0.25, 0.5, 1, 1.5, 2}; ⟨S⟩(T) ~ T^γ; avalanche shape collapse V(t/T) = T^(1−γ)⟨V⟩(T, t/T); crackling-noise relation (τ_T − 1)/(τ_S − 1) = γ.
- Dynamics: full Lyapunov spectrum from the 3N × 3N block-diagonal Jacobian along the trajectory with Gram-Schmidt reorthonormalisation (not perturbation/two-trajectory method); 10 of 50 configurations, 7.5e4 steps, averaged over last 5000 steps. Kolmogorov-Sinai entropy upper bound H = Σ positive λd.

## Main results
- W ∈ (0.13, 0.139): subcritical (exponential sizes, decay constant 0.21, p = 0.18); W = 0.139: "critical"; W ∈ (0.139, 0.15): supercritical (hump of large avalanches). ⟨IEI⟩ = 110, 48 and 8 steps.
- Critical network: P(S) power law for S ∈ {7,...,100} with exponent 2.45 (p = 0.107); P(T) exponent ≈ 3.0 for T ∈ {7,...,60} (less secure); γ ≈ 1.37; crackling relation satisfied ((3.0−1)/(2.45−1) ≈ 1.38); noisy shape collapse for T ≥ 25 (short avalanches dominated by the leader neuron's ~240-step period, visible as peaks in mean shapes); P(S) only mildly affected by bin width at criticality, strongly in sub/supercritical cases.
- λ1 > 0 in all three regimes and essentially constant: 0.0089 (sub and critical), 0.0082 (supercritical); ≈ 17 s^−1 if one iteration = 0.5 ms. Number of positive exponents and H increase with W: H = 0.014 ± 0.003, 0.023 ± 0.006, 0.044 ± 0.027.
- Isolated leader neuron has λ1 ≈ 0.01, ≈ 0.009 when embedded; 3-4 extra positive exponents ≈ number of neurons it drives. So network chaos likely originates from that single neuron.
- Conclusion: avalanche criticality can occur without edge-of-chaos criticality; there may be two separate transitions in networks with non-trivial node dynamics.

## Claims about criticality / dynamics and the evidence behind them
- Main claim (avalanche criticality does not entail λ1 ≈ 0) rests on one small network model with a chaotic pacemaker; it is an existence proof, not a general result.
- Paradox noted: stronger coupling increases entropy production (more positive exponents) while λ1 slightly decreases; an entropy-production maximum appears near but distinct from avalanche criticality.
- They argue reservoir "computation" at the edge of chaos (transmit/store/modify information) differs from computation as complexity reduction.

## Limitations and criticisms
- Stated: N = 128 gives cutoff at S ≈ 100 (barely 1 decade of scaling); lifetime fits not statistically secured; short avalanches do not collapse.
- Own: the chaos is essentially imported by one intrinsically chaotic neuron, so λ1 > 0 everywhere is almost built in; whether the collective (network-generated) part of the dynamics crosses an edge of chaos is not tested (e.g. λ1 of the network without the leader, or conditional Lyapunov exponents). τ_S = 2.45 is far from 3/2, so this "critical" point is not mean-field branching criticality; scaling range is ~1 decade. "Critical" W is chosen among only three values; no finite-size scaling. Deterministic Jacobian ignores the stochastic Poisson input in the Lyapunov definition (inputs enter only through H).

## Relevance to this project
- Directly supports keeping Avalanche and Chaos as separate axes: an avalanche index near criticality does not imply λ ≈ 0 in `edge_of_chaos/chaos_indexes.compute_lyapunov_exponent` (Dahmen covariance-width estimate) or 0-1 chaos test (`z1_chaos_test_fast`). We should test empirically whether the two axes correlate across subjects rather than assume it.
- Their entropy production H (sum of positive Lyapunov exponents) is conceptually different from our `compute_entropy_production` (state-transition irreversibility); do not conflate the names.
- Methods to copy: MLE with surrogate GOF and lower-bound selection (we do this in `power_law.fit_power_law`/`find_xmin`); bin-width insensitivity test (cf. `branching_ratio_sweep`, and we could add a size-distribution sweep); shape collapse and crackling relation (`power_law.third_exponent`, `dcc`).
- Bin width = mean IEI over the whole network is the same convention as ours (`iei.robust_iei`).
- EEG caveat: we cannot compute a full Lyapunov spectrum from 19 scalp channels; their Jacobian method needs the model. Our chaos indices are indirect, which makes the dissociation question an empirical one for us.

## Key equations / definitions
- Rulkov map: x_{n+1} = α/(1 − x_n) + u_n (x ≤ 0); α + u_n (0 < x < α + u, x_{n−1} ≤ 0); −1 otherwise; y_{n+1} = y_n − μ(1 + x_n) + μσ + μI_n; u_n = y_n + βI_n.
- Synapse: I_{n+1} = γI_n − W(Σ w_ij (x_rp − x_n) ν_j + w_ext (...) ν_ext).
- Lyapunov exponents λd = lim (1/n) Σ ln||y_t^(d)|| after Gram-Schmidt.
- Crackling noise: (τ_T − 1)/(τ_S − 1) = γ, with ⟨S⟩(T) ~ T^γ.
- Discrete truncated power-law likelihood: ℓ(α) = −α Σ ln o_m − M ln Σ_{l=a}^{b} l^−α.

## Related papers cited that we should know
- Beggs & Plenz 2003: neuronal avalanches.
- Haldeman & Beggs 2005: critical branching maximises metastable states (co-occurrence with dynamical criticality in binary units).
- Magnasco, Piro & Cecchi 2009: self-tuned critical anti-Hebbian networks (edge of stability).
- Bertschinger & Natschläger 2004; Legenstein & Maass 2007: edge of chaos and computation in recurrent networks.
- Langton 1990: computation at the edge of chaos.
- Shew et al. 2011: information capacity and transmission maximised in balanced networks with avalanches.
- Friedman et al. 2012: universal critical dynamics, shape collapse.
- Sethna, Dahmen & Myers 2001: crackling noise.
- Deluca & Corral 2013: fitting truncated power laws with GOF.
- Priesemann et al. 2014: slightly subcritical driven brain; bin-size dependence.
- Touboul & Destexhe 2017: power laws without criticality.
- Dehghani et al. 2012: avalanche analysis questioned in cat, monkey and human recordings.
- Monteforte & Wolf 2012: stable chaos / flux tubes; perturbation-based λ1 may differ from Jacobian-based.
- Levina, Herrmann & Geisel 2007: SOC via dynamical synapses.
- Stoop & Gomez 2016: auditory avalanches.
