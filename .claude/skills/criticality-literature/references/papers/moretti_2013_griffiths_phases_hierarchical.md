# Griffiths phases and the stretching of criticality in brain networks
- Paolo Moretti, Miguel A. Muñoz, 2013, Nature Communications 4: 2521 (received 15 Apr 2013, published 3 Oct 2013). DOI: 10.1038/ncomms3521. Drive file name: ncomms3521.pdf. Drive: https://drive.google.com/file/d/1cDSpyZENYesafCN4wTgkCjk_X9JMYX32/view
- Type: model (computational + spectral-graph analysis)
- Read: full main text, Methods and figure captions; reference list skimmed. Supplementary Figures S1-S5 not in the file.

## Question
Critical behaviour normally needs fine tuning. Does the hierarchical-modular (HM) architecture of brain networks turn the critical point of simple activity-propagation models into an extended critical-like region (a Griffiths phase, GP), removing the need for precise tuning?

## Data and methods
- Synthetic hierarchical-modular networks: HMN-1 (fully connected modules of size M0, recursively paired over s levels, inter-block links with probability α p^l) and HMN-2 (fixed number α of links between blocks at each level). Topological dimension D from N_r ~ r^D: small world (D → ∞) for large p, disconnected (D → 0) for small p, finite D around p = 1/4. Typical size N = 2^14 = 16,384 (up to 2^20), s = 13, M0 = 2, α = 1. Degree distributions have fast exponential tails.
- Empirical networks: human connectome (Hagmann/Sporns diffusion imaging, N = 998 regions; run unweighted, weights checked) and C. elegans (~300 neurons).
- Dynamics: Model A = contact process (active node deactivates with rate μ = 1 or activates one random neighbour at rate λ); Model B = SIS-like (active node tries all neighbours). Control parameter λ.
- Protocols: (i) decay from fully active state, ρ(t); (ii) single-seed spreading, survival probability and avalanche size S = number of activation events; (iii) seed kept active, dynamic susceptibility S(λ) = N[ρf(λ) − ρs(λ)]; (iv) Poisson re-stimulation of the seed with p = 1 − exp(−rΔt), dynamic range Δ = 10 log10(p0.9/p0.1).
- Fits for connectome avalanches: nonlinear least-squares fits of truncated power law S^−τ exp(−S/ξ), pure power law and exponential; model choice by smallest KS distance; Smin chosen by KS minimisation following Clauset et al. (Smin ≈ 6). More than 10^9 avalanches on the single connectome.
- Spectral analysis: mean-field Model B, dq_i/dt = −q_i + λ(1 − q_i) Σ_j A_ij q_j, giving λc = 1/Λmax if a spectral gap exists. Localisation measured with the inverse participation ratio IPR(Λ) = Σ f_i^4; Lifshitz tail of the Laplacian eigenvalue cumulative distribution.

## Main results
- Erdős-Rényi control (10^6 nodes, mean degree 20): standard single critical point.
- HMNs with finite D: power-law decay ρ(t) ~ t^−θ and power-law avalanche sizes with continuously varying exponents across a broad λ interval (e.g. GP for HMN-2 at 2.60 ≤ λ ≤ 2.79, λc ≈ 2.79). Robust to size up to N = 2^20, both HMN types and both dynamics.
- Dynamic susceptibility grows as a power of N (S ~ N^η, λ-dependent η) throughout the GP; dynamic range is large across the whole GP and asymmetric around λc, instead of a sharp cusp at λc.
- Human connectome (Model B, 0.016 ≤ λ ≤ 0.020): truncated power laws with λ-dependent τ best by KS; τ (least squares) converges to ≈ 1.7 at λc ≈ 0.020. C. elegans (0.08 ≤ λ ≤ 0.12): similar, with stronger size effects.
- Spectral fingerprints: no spectral gap; many top eigenvectors localised (IPR finite and size-independent, decreasing when inter-module density increases); λc ≈ 0.41 > 1/Λmax ≈ 0.33, interval defines the GP; Lifshitz tail f(Λ) ~ exp[−1/(Λmax − Λ)^a] with a ≈ 1.00. The connectome principal eigenvector (weighted and unweighted) is localised.
- Plain modular networks without hierarchy do not support GPs; small-world shortcuts reduce localisation.
- Finite-size signature differs from a critical point: in a GP, apparent exponents drift with N while cutoffs are not visible; at a critical point exponents are fixed and cutoffs scale with L^z.

## Claims about criticality / dynamics and the evidence behind them
- Claim: structural disorder of HM brain networks stretches criticality into a GP, so critical-like features (power laws, large susceptibility, large dynamic range) appear without fine tuning; this explains why fMRI shows the brain wandering around a broad region near criticality (Tagliazucchi et al. 2012). Evidence: simulations on synthetic networks plus a 998-node connectome; spectral analysis.
- Claim: a paradigm change from "edge of chaos" point to extended Griffiths regions. Evidence is theoretical; no neural data are analysed.

## Limitations and criticisms
- Stated: connectome is small (N < 1000), so power laws are strongly cut off; undirected links; only structural disorder considered.
- Own: dynamics are toy absorbing-state models (no inhibition, no oscillations, no refractoriness); exponents are not universal in a GP, so in data a GP and a slightly off-critical system with finite-size effects are hard to tell apart. Fits use least squares and KS-distance comparison, not MLE with likelihood-ratio tests or a GOF p-value. In a GP the system is formally subcritical, which is close to the "reverberating / slightly subcritical" reading of Priesemann's group, though the mechanism differs.

## Relevance to this project
- Avalanche axis: warns against interpreting a non-universal τ (e.g. our EEG τ far from 3/2) as "not critical" or a difference in τ between groups as a shift in distance to criticality; in a GP τ varies continuously with the control parameter. Also, exponent drifting with system size is the GP signature: we could compute exponents with increasing numbers of channels/components (a crude finite-size analysis) in `avalanche_criticality/power_law.py`.
- Fitting: their use of truncated power laws as the preferred description of finite systems supports keeping `fit_truncated_power_law` in `compare_all_distributions`; our pipeline uses MLE and LR tests, which is more rigorous than their least squares + KS.
- Dynamic range and susceptibility under stimulation: for the PS vs NPS dataset, IPS is an external drive; the protocol (iv) logic (response vs stimulus rate) is a model-side analogue of photic driving. EEG cannot measure Δ directly, but response amplitude vs flash frequency curves are conceptually related.
- Spectral localisation (IPR of eigenvectors) is a structural, not a dynamical, measure; our ~19-channel scalp networks are dominated by volume conduction, so we should not import GP arguments to sensor-space functional networks.
- Not a dynamical-systems-specific paper, but sits between criticality and network theory; filed here as criticality.

## Key equations / definitions
- Topological dimension: N_r ~ r^D.
- Rare-region argument: ρ(t) ~ ∫ dz P(z) z exp[−t/(t0 e^{A(λ) z})] → t^−θ(λ).
- λc = 1/Λmax (only with a spectral gap).
- IPR(Λ) = Σ_i f_i(Λ)^4 (O(1) if localised, ~1/N otherwise; the paper writes ~1/√N in the extracted text).
- Lifshitz tail: f(Λ) ~ exp[−1/(Λmax − Λ)^a].
- Dynamic susceptibility S(λ) = N[ρf − ρs]; dynamic range Δ = 10 log10(p0.9/p0.1).

## Related papers cited that we should know
- Muñoz, Juhász, Castellano & Ódor 2010 (PRL): Griffiths phases on complex networks (ref. 23).
- Vojta 2006: review of rare-region effects.
- Tagliazucchi et al. 2012: fMRI hovering around criticality.
- Haimovici et al. 2013: connectome model at criticality reproduces RSNs.
- Kinouchi & Copelli 2006: dynamic range maximal at criticality.
- Rubinov, Sporns, Thivierge & Breakspear 2011: neurobiologically realistic determinants of SOC in spiking networks (HM structure).
- Wang & Zhou 2012: hierarchical modular structure makes SOC more robust.
- Gallos, Makse & Sigman 2012: brain functional networks are fractal large worlds plus weak ties.
- Hagmann et al. 2008: human connectome.
- Clauset, Shalizi & Newman 2009: power-law fitting.
- Kitzbichler et al. 2009: broadband criticality of synchronization (ref. 5).
- Johnson, Marro & Torres 2013: robust short-term memory without synaptic learning (heterogeneous clusters).
