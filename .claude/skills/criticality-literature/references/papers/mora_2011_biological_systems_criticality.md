# Are biological systems poised at criticality?
- Thierry Mora, William Bialek, 2011, Journal of Statistical Physics 144:268-302. DOI: 10.1007/s10955-011-0229-4 (DOI from Undermind metadata; the full-text reader reported 10.1007/s10955-011-0220-6 — verify)
- Source: Undermind (cite key Mor10); PDF read is the arXiv version arXiv:1012.2242
- Type: review / theory
- Read: full (sections I-VIII, figures, references) via Undermind full-text reader
- Reading list: Wilting & Priesemann 2019, ref #55

## Question
Do biological systems — neural populations, protein families, antibody repertoires, bird flocks — operate near critical points, and can maximum-entropy models inferred from data reveal it?

## Data and methods
- Maximum-entropy (Ising/Potts) models fitted to measured statistics; criticality assessed by Zipf's law (rank-frequency of states), heat-capacity peak vs a fictitious temperature, and correlation length scaling with system size.
- Systems: salamander and macaque retina (20-ms binary words), cultured cortex and slices; WW domains, sensor kinases, serine proteases; zebrafish antibody D regions; starling flocks (3D velocities).
- Dynamical criticality discussed through neuronal avalanches and branching parameter.

## Main results
- Pairwise models capture ~90% of multi-information in small retinal networks (98-99% of correlations for 3-7 macaque cells; 88-95% for cortical cultures/slices). For N = 40 retinal cells, heat-capacity peak sharpens with N and sits close to the operating temperature T = 1; rank-frequency approaches Zipf (slope −1).
- Antibody D regions: entropy ~15 → 9 bits under the model; Zipf-like repertoire.
- Flocks: velocity-fluctuation correlation length scales with flock size (e.g. 1,246 birds; polarization 0.96); correlations scale-free.
- Zipf with exponent 1 implies S(E) = E: the system sits at a critical point of the inferred model.

## Claims about criticality / dynamics and the evidence behind them
Many biological systems sit near critical points of their statistical models, possibly because criticality maximizes responsiveness or representational capacity. Clear distinction between statistical (thermodynamic) criticality of the state distribution and dynamical criticality (avalanches, branching β = 1); their relation is not established.

## Limitations and criticisms
- Authors: a hypothesis; finite N and finite data; inference hard near criticality; external inputs can create correlations; power laws hard to establish; Zipf can arise from other processes (Yule).
- Own (and later work): Zipf/heat-capacity signatures arise generically from latent common inputs (Schwab 2014, Aitchison 2016) and from subsampling (Nonnenmacher 2017, note nonnenmacher_2017). Thermodynamic criticality is not the same as avalanche criticality.

## Relevance to this project
- Conceptual: in the thesis, define which criticality each axis refers to — our Avalanche axis is dynamical (branching), not statistical (Zipf/specific heat). Do not cite Mora & Bialek as evidence for avalanche criticality.
- Hopf-bifurcation gain argument (response r = F^{1/3} at μ = 0) is relevant to the Synchrony axis and to resonance under IPS.

## Key equations / definitions
- E(σ) = −log P(σ); Zipf P ∝ r^{−α}; α = 1 ⇒ S(E) ≈ E.
- Ising: P(σ) = Z⁻¹ exp(Σ h_i σ_i + Σ J_ij σ_i σ_j).
- Branching β = 1 ⇒ P(s) ∝ s^{−3/2}.
- Hopf at μ = 0: r = F^{1/3}, gain r/F = F^{−2/3}.

## Related papers cited that we should know
- Schneidman et al. 2006 — weak pairwise correlations imply strongly correlated states.
- Tkačik et al. 2015 — thermodynamic signatures in retina (reading list #87).
- Cavagna et al. 2010 — scale-free correlations in starling flocks.
- Haldeman & Beggs 2005; Beggs & Plenz 2003.
