# Quasicritical brain dynamics on a nonequilibrium Widom line
- Rashid V. Williams-García, Mark Moore, John M. Beggs, Gerardo Ortiz, 2014, Physical Review E 90:062714. DOI 10.1103/PhysRevE.90.062714 (from Undermind metadata; text read was arXiv:1405.6232v2). Not on Drive (Undermind, cite key Wil14).
- Type: model (mean field + simulation)
- Read: full (arXiv version)
- Reading-list entry #90.

## Question
Since cortex is constantly driven by spontaneous/external input, can it be truly critical? If not, where is "optimal" near-critical behaviour located in a driven network?

## Data and methods
- Cortical branching model (CBM): stochastic cellular automaton on random directed, strongly connected networks; N nodes, fixed in-degree k_in; transmission P_ij = κ p_{n_ij} with connection-rank bias B; branching parameter κ = Perron–Frobenius eigenvalue of P (≤ κ_max(B, k_in)).
- States 0 (quiescent), 1 (active, one step), 2…τ_r (refractory). Spontaneous activation probability p_s (Poisson intervals).
- Mean-field maps for state densities (Eqs. 4–9 for k_in = 1, 2). Activity density ρ1 = (1/N)Σ δ(z_i,1); susceptibility χ = N[⟨ρ1²⟩ − ⟨ρ1⟩²]; mean-field χ via ∂ρ̄1/∂p_s.
- Simulations: N = 128, k_in = 3, B = 1.4, τ_r = 1, p_s = 10^-3, 10^-4, 10^-5; mutual information with N = 64, stimulus/response subsets n = 4, 6, 8, delays 60–120 steps.

## Main results
- Undriven mean field: transition at κ_c = 1, β = 1, γ = γ' = 1.
- Drive p_s ≠ 0 removes the singularity: crossover with a finite susceptibility peak (Widom line). Simulated peak at κ_w = 1.10, 1.12, 1.17 for p_s = 10^-3, 10^-4, 10^-5: more drive → peak at lower κ.
- Avalanche sizes quasi-power-law near κ_w (reference slope 1.6, N = 128, p_s = 10^-4).
- Mutual-information peak approaches the susceptibility peak as n grows (discrepancy ≈ 0.026, κ_w ≈ 1.22 for N = 64).
- Large refractory periods: quasiperiodic/oscillatory regime (k_in = 2, B = 0.5, κ = κ_max ≈ 1.607, unstable for τ_r ≥ 9; vanishes at p_s ≈ 7×10^-3); speculative link to epileptic synchronization.
- No dynamic range computation; no empirical σ.

## Claims about criticality / dynamics and the evidence
- Driven cortex cannot be exactly critical; it can be quasicritical, near the Widom line where susceptibility, correlation length and mutual information are maximal; the optimal coupling shifts with drive. Evidence: mean-field analysis and small simulations.

## Limitations and criticisms
- Authors: mean field lacks fluctuations; finite-size small networks; only irreducible random graphs; only Poisson spontaneous activity; epilepsy link speculative.
- Own: κ (eigenvalue) is not the measured σ or m; the paper gives no mapping to data. Small N.

## Relevance to this project
- Axis: Avalanches; interpretation. Provides the theoretical reason why stimulus-driven (IPS) or strongly driven states should not be expected to show exact critical signatures: drive rounds the transition and moves the optimum. "Quasicritical" is the alternative to "reverberating/subcritical" readings (Wilting & Priesemann 2018 cite it as compatible). For PS vs NPS: the Widom-line picture predicts that response amplitude/susceptibility to flashes peaks at a coupling that depends on drive level — a dose–response over flash frequency/intensity is the relevant test, not a single exponent.
- The oscillatory regime at long refractoriness is a conceptual bridge to photoparoxysmal (periodic) responses.

## Key equations / definitions
- ρ1(t) = (1/N) Σ_i δ(z_i(t),1)
- χ = N[⟨ρ1²⟩_t − ⟨ρ1⟩_t²]
- κ = largest eigenvalue of P; κ_c = 1 at p_s = 0
- Widom line: locus of maximal χ in (κ, p_s)

## Related papers cited that we should know
- Beggs & Plenz 2003; Haldeman & Beggs 2005.
- Chen et al. 2010: CBM / avalanches in cultures.
- Shew et al. 2011: information capacity at criticality.
- Pajevic & Plenz 2009: efficient network reconstruction of avalanches.
- Henkel, Hinrichsen & Lübeck 2008: non-equilibrium phase transitions.
- Xu et al. 2005: Widom line in supercooled water (origin of the concept).
