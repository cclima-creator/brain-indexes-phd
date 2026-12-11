# Optimal information representation and criticality in an adaptive sensory recurrent neuronal network
- Oren Shriki, Dovi Yellin, 2016, PLoS Computational Biology 12(2):e1004698. DOI 10.1371/journal.pcbi.1004698. Not on Drive (Undermind, cite key Shr16).
- Type: model
- Read: full
- Reading-list entry #79.

## Question
If recurrent connections in a sensory network are learned to maximise information about inputs, where does the network end up relative to the transition from input amplification to self-generated attractor patterns?

## Data and methods
- Deterministic rate network, logistic transfer g; N inputs, M ≥ N outputs; feedforward W (fixed), recurrent K (learned); τ ds_i/dt = −s_i + g(Σ W_ij x_j + Σ K_ik s_k), steady state as output.
- Objective: ε = −½ ⟨log det(χᵀχ)⟩, χ_ij = ∂s_i/∂x_j (equivalent to maximizing output entropy/mutual information); gradient descent ΔK = −η ∂ε/∂K.
- Toy hypercolumn: orientation and contrast inputs, 141 output neurons on a ring; mean contrast ⟨r⟩ = 0.1 (low) and 0.9. Natural images: 25×25 patches → PCA 100 whitened dimensions, 380 outputs with fixed Gabor filters.
- Indicators: objective, convergence time (critical slowing down), population-vector magnitude (order parameter); no avalanches, no branching ratio.

## Main results
- Analytic low contrast: first harmonic k1 → k1^c = 2/γ0 = 8 (γ0 = g'(0) = 1/4); objective diverges at threshold; optimal K = (2/(Mγ0)) cos(θi − θj).
- Low contrast: learned profile matches theory; objective minimum at scale 1 where convergence time peaks and population vector starts rising (onset of attractor "hills").
- Intermediate contrast: lower amplitude (≈ 5 vs ≈ 8), no sharp transition, faster convergence.
- Natural images: Mexican-hat interaction; learned scale near transition to pattern formation.
- Trade-off: sensitivity vs settling time near criticality → real systems might sit somewhat below.

## Claims about criticality / dynamics and the evidence
- Infomax learning drives recurrent sensory networks near the critical boundary between amplification and attractor formation, especially for weak/narrow input statistics. Evidence: analytics and simulations of objective, slowing down, order parameter. Authors note this transition differs from branching criticality (branching parameter could be 1 on both sides).

## Limitations and criticisms
- Authors: rate model without spiking dynamics (no avalanches); fixed feedforward filters; non-biological learning rule; analytic result assumes low contrast and translation invariance; attractor states may break the invertibility assumption. Links to hallucinations, drugs, tinnitus are proposals.

## Relevance to this project
- Axes: Chaos/Synchrony, and ayahuasca/photosensitivity interpretation. Provides a Turing-like pattern-formation transition in visual cortex: beyond the critical coupling the network forms self-sustained orientation patterns — the mechanism behind geometric hallucinations (Bressloff et al. 2001), relevant to psychedelic visual imagery and to flicker-induced patterns (IPS). Distinguish this "pattern-formation criticality" from avalanche criticality in the thesis text.

## Key equations / definitions
- τ ds_i/dt = −s_i + g(Σ_j W_ij x_j + Σ_k K_ik s_k)
- ε = −½ ⟨log det(χᵀχ)⟩_x
- k1^c = 2/γ0; K(Δθ) = (2/(Mγ0)) cos Δθ

## Related papers cited that we should know
- Ben-Yishai, Bar-Or & Sompolinsky 1995: ring model of orientation tuning.
- Tanaka, Kaneko & Aoyagi 2009: recurrent infomax and avalanches.
- Beggs & Plenz 2003, 2004; Shew et al. 2009.
- Bressloff et al. 2001: geometric visual hallucinations and V1 architecture.
