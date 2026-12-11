# Dynamical criticality: overview and open questions
- Andrea Roli, Marco Villani, Alessandro Filisetti, Roberto Serra, 2018, Journal of Systems Science and Complexity 31:647–663 (journal/pages per reading list; DOI 10.1007/s11424-017-6117-5 from Undermind metadata). Text read: arXiv:1512.05259v2 (16 Sep 2016). Not on Drive (Undermind, cite key Rol15).
- Type: review
- Read: full (arXiv version)
- Reading-list entry #73.

## Question
What is the evidence that systems at the edge of chaos (dynamical criticality, between ordered and disordered dynamics) have computational or evolutionary advantages, and what remains open?

## Data and methods
- Narrative review: cellular automata, random Boolean networks (RBNs), neural models, optimization, gene regulatory data, evolutionary models. SOC mentioned but not reviewed.
- Definitions: ordered regime (perturbations die out), disordered/chaotic (they grow), critical (remain on average constant initially). Derrida parameter ζ: average number of nodes affected one step after a one-node perturbation (ζ = 1 critical). RBN: K inputs per node, bias p, synchronous update; critical line 2p(1 − p)K = 1. Elementary CA transition near Langton λ ≈ 0.5.

## Main results
- In RBNs, many information measures peak at or near criticality: entropy of perturbation sizes, pairwise mutual information across time, basin-size entropy, set-based complexity, Fisher information. Lizier et al.: information storage peaks at the edge, transfer just inside chaos.
- Biology: gene-knockout expression avalanches in S. cerevisiae best matched by critical or slightly subcritical RBNs; macrophage expression dynamics critical; neural avalanche power laws cited as support.
- "Extended critical situation": living systems may occupy a region rather than a point.

## Claims about criticality / dynamics and the evidence
- Criticality often balances robustness and flexibility, storage and transfer, but evidence is model- and task-dependent; biological evidence not conclusive.

## Limitations and criticisms
- Open questions: inconsistent definitions and averaging (initial states vs attractors vs ensembles); when evolution favours criticality (task-, fitness-, environment-dependent); role of openness; design of artificial systems; internal organization of critical systems.
- Own: no Lyapunov formulas; mostly discrete Boolean systems; neural evidence summarised briefly.

## Relevance to this project
- Axis: Chaos/edge of chaos. Gives the vocabulary for our `edge_of_chaos/` axis and separates it from avalanche criticality: the Derrida parameter (perturbation spread after one step) is the discrete analogue of λ_max and of the branching ratio (spreading of a perturbation vs of activity). The definitional/averaging caveat applies to our chaos estimates from EEG (which initial conditions, which segments). The "slightly subcritical" best fit for gene data parallels the reverberating regime in neural data.

## Key equations / definitions
- M ∼ (T − Tc)^(−β), Γ ∼ (T − Tc)^(−ξ) (as printed in the review)
- RBN: 2p(1 − p)K < 1 ordered, > 1 chaotic, = 1 critical
- Derrida parameter ζ: ζ < 1 ordered, ζ = 1 critical, ζ > 1 chaotic

## Related papers cited that we should know
- Langton 1990; Packard 1988; Crutchfield & Young 1990: computation at the edge of chaos.
- Derrida & Pomeau 1986: annealed approximation for random automata.
- Kauffman 1969: random genetic nets.
- Shmulevich, Kauffman & Aldana 2005: cells are ordered or critical, not chaotic.
- Kinouchi & Copelli 2006: optimal dynamic range.
- Lizier, Prokopenko & Zomaya 2008: information dynamics at RBN transitions.
- Friedman et al. 2012: critical neuronal avalanche dynamics.
- Hidalgo et al. 2014: information-based fitness and emergence of criticality.
