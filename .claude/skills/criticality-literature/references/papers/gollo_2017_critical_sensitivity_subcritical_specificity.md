# Coexistence of critical sensitivity and subcritical specificity can yield optimal population coding
- Leonardo L. Gollo, 2017, Journal of the Royal Society Interface 14:20170207. DOI: 10.1098/rsif.2017.0207. PMID 28954848, PMC5636266
- Drive: not on Drive (full text via Undermind, cite key Gol17)
- Type: model
- Read: full (via Undermind)

## Question
Criticality maximises sensitivity (dynamic range) but also variability; can a population mixing critical and subcritical subgroups achieve both sensitivity and specificity?

## Data and methods
- Excitable cellular automaton: 5,000 nodes, Erdős–Rényi, mean degree K = 50, 1 ms steps; external Poisson input p_h = 1 − e^(−hδt); transmission probability p; refractory 1 step, recovery probability q = 0.5; firing if ≥ θ active inputs.
- Homogeneous θ = 1; heterogeneous θ uniformly 1…6 (θ = 1 most excitable; higher θ = integrators).
- σ = ρ(t+1)/ρ(t) (geometric mean over initial conditions).
- Sensitivity: dynamic range Δ = 10 log10(h90/h10), F_max = 250 Hz. Specificity: inverse of "noise" = area between mean response and ±1 SD; **DNR = Δ/noise**.

## Main results
- Homogeneous: Δ max at criticality p_c = 1/K = 0.02 (Δ = 26 dB), but noise also max → DNR minimal near criticality; subcritical networks have higher DNR.
- Heterogeneous: at p_1c = 0.14 the θ = 1 subgroup is critical (σ ≈ 1 over a broad range), higher-θ groups subcritical (σ < 1).
- Combining sensitivity from the critical subgroup with low noise of subcritical groups (hybrid DNR) is best at the critical coupling of the most excitable subgroup — only a minority of critical units needed.

## Claims and evidence
Optimal population coding by coexistence of critical (sensitive) and subcritical (specific, reliable) populations — a sensitivity/specificity trade-off argument cited by Wilting & Priesemann for "not exactly critical".

## Limitations and criticisms
- Stated: simplified model; read-out mechanism unspecified; DNR is a particular summary.
- Own: no data; the "hybrid" requires a downstream decoder that knows the subgroups.

## Relevance to this project
- Conceptual: a global (scalp) index averages over heterogeneous subpopulations; mixtures of critical and subcritical parts yield intermediate σ/exponents. Supports reporting region- or component-specific indices (e.g. occipital vs frontal in IPS) rather than one global σ.

## Key equations
σ = ρ(t+1)/ρ(t); Δ = 10 log10(h90/h10); DNR = Δ/noise.

## Related papers cited that we should know
Kinouchi & Copelli 2006; Shew 2009; Gollo, Kinouchi & Copelli 2013 (single-neuron dendritic criticality); Wilting & Priesemann 2018.
