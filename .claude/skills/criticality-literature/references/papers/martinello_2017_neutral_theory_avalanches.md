# Neutral theory and scale-free neural dynamics
- Matteo Martinello, Jorge Hidalgo, Amos Maritan, Serena di Santo, Dietmar Plenz, Miguel A. Muñoz, 2017, Physical Review X 7:041071. DOI: 10.1103/PhysRevX.7.041071
- Source: Undermind (cite key Mar17). The PDF read is the arXiv preprint arXiv:1703.05079v1 (author order as in that version: Martinello, Hidalgo, di Santo, Maritan, Plenz, Muñoz); check numbers against the PRX version.
- Type: model / theory
- Read: full preprint incl. Methods and SI S1-S4 via Undermind full-text reader
- Reading list: Wilting & Priesemann 2019, ref #50

## Question
Can scale-free avalanches arise from neutral dynamics (many statistically equivalent, overlapping cascades) rather than from tuning to a critical point?

## Data and methods
- No data. (i) Millman et al. 2010 model: N = 3000 LIF excitatory neurons, Erdős-Rényi, K = 7.5; n_r = 6 release sites, p_r = 0.25, τ_s = 5 ms, resource recovery τ_R = 0.1 s, refractory 1 ms, external rates f_e = 0.1-5 Hz; inhibitory extension 20%.
- Two avalanche definitions: causal (each spike assigned to the cascade that triggered it; cascades may overlap in time) vs time-binned (occupied bins between empty bins), bin = mean IEI and other widths.
- (ii) Minimal neutral contact process: N = 10⁴, labelled avalanches, spontaneous activation ε, propagation λ, deactivation μ (λ = 2, μ = 1, ε = 10⁻¹-10⁻⁴); Gillespie simulation.

## Main results
- Millman model Up state: causal avalanches power law with τ ≈ 3/2 (size), α ≈ 2 (duration) for all tested external rates and not only near the Up/Down transition (which is discontinuous). Down state: characteristic scales.
- Time-binned avalanches in the same model: exponential, not scale-free, for all tested bins including IEI.
- Minimal model: causal avalanches scale-free throughout the active phase (λ > λ_c = μ) as ε → 0; one-at-a-time avalanches are scale-free only at λ = μ.

## Claims about criticality / dynamics and the evidence behind them
Scale-free causal avalanches do not imply criticality: neutrality (zero drift of each labelled cascade) plus demographic noise gives τ = 3/2, α = 2 far from a critical point. Each causal avalanche has branching ratio 1 even when the network is in an active (supercritical-like) phase.

## Limitations and criticisms
- Authors: the model lacks temporal clustering seen in data; empirical binned power laws remain unexplained; causal relations not accessible experimentally.
- Own: the paper does NOT show that time-binned scale-free avalanches arise without criticality (in its own model they do not). Its lesson is the reverse warning: the avalanche definition (causal vs binned) changes the statistics, and overlapping cascades make binned avalanches ambiguous.

## Relevance to this project
- Our EEG avalanches are time-binned on thresholded events across channels: overlapping, independent cascades merge in a bin, so binned sizes and "branching ratios" are not those of single cascades. Report results over several bins; do not equate σ ≈ 1 with criticality.
- A causal-tracking alternative is impossible at scalp level; this is one more reason to prefer MR estimation on continuous activity (Wilting & Priesemann 2018) over binned-avalanche σ.

## Key equations / definitions
- Reactions: I →(ε) A_{M+1}; A_k + I →(λ) 2A_k; A_k →(μ) I.
- Label density: dρ_k/dt = [λ(1−ρ) − μ]ρ_k + sqrt(ρ_k/N) ξ_k; in the active phase with ε → 0 the drift vanishes → dρ_k/dt = sqrt(ρ_k) ξ_k (neutral random walk → τ = 3/2, α = 2).

## Related papers cited that we should know
- Millman et al. 2010 — SOC in non-conservative networks during Up states.
- Pinto & Muñoz 2011 — quasi-neutral theory of epidemic outbreaks.
- Harris 2002 — branching processes.
- Beggs & Plenz 2003.
