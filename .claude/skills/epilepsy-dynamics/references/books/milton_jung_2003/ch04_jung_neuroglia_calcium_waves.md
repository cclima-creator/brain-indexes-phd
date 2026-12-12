# Ch. 4 - Neuroglia, the Other Brain Cells (P. Jung, A.H. Cornell-Bell, A. deGrauw, R. Strawsburg), pp. 37-49

- Read status: FULL.

## Sections
4.0.1 Voltage-gated Na+ channels in astrocytes - 4.0.2 Ca2+ signalling in glia - 4.1 Cluster decomposition and cluster entropy of Ca2+ waves - 4.2 Ca2+ signalling in hyperexcitable tissue (4.2.1 human cultures) - 4.3 Neuron-glia signalling - 4.4 Conclusions.

## Main ideas (own words)
- Astrocytes regulate extracellular K+ (spatial buffering via gap junctions), recycle glutamate -> glutamine, carry glutamate/GABA/kainate receptors, and can depolarize nearby neurons through Ca2+ waves (glutamate release or gap junctions).
- In TLE foci astrocytes have ~100x more voltage-gated Na+ channels, depolarized resting potential (~-55 vs ~-80 mV), larger Na+ currents and action-potential-like responses; increased gap-junction coupling, altered K+ channels, possibly impaired glutamate transport. Since foci are depleted of neurons, glia may help maintain foci.
- Intracellular Ca2+ dynamics: IP3 receptor with Ca2+-induced Ca2+ release (autocatalytic rise, then inactivation), pumps and Na+/Ca2+ exchanger couple Ca2+ to Na+ and K+; intercellular waves ride on IP3 diffusion through gap junctions and can involve thousands of cells.
- **Method: space-time cluster decomposition** (event-based). Stack frames into a space-time cube; small cubes around active pixels; overlapping cubes forward in time form coherent clusters; rules for merging, branching and break-up. Cluster size s = space-time volume.
  - Cluster-size distribution p(s) = n(s)/sum n(s); in rat cultures small clusters follow a power law (attributed to noise-triggered clusterlets or spatiotemporal chaos).
  - Coverage distribution v(s) = s n(s) / sum s n(s) (probability a random active site belongs to a cluster of size s).
  - **Cluster entropy** S = -sum v(s) ln v(s) = ln<s> - (1/<s>) sum s p(s) ln(s p(s)). S = 0 if one cluster class covers everything; increases with generation of new, incoherent clusters.
- Results: healthy rat astrocyte cultures S ~ 4.3 (target waves with finite lifetime, random sites). Tuberous-sclerosis (human epileptic) astrocytes: mostly local islands (S ~ 2.9) interrupted by rare culture-wide fast waves (S ~ 3.3 including them). Wave speed higher in epileptic cells. Conclusion is mixed: rare global hypersynchronous events but **less** coherent activity most of the time; the editors' roadmap describes it as reduced entropy and increased synchrony, which is only partly what the chapter's own data show.

## Key equations
p(s) = n(s)/Z; v(s) = s n(s)/sum_s' s' n(s'); S = -sum_s v(s) ln v(s).

## Evidence type
In vitro Ca2+ imaging (rat hippocampal cultures ~500 astrocytes, kainate; one human TS case, 32 coverslips, 1.7 s frames), literature review.

## Limits
Comparison across species (rat healthy vs human TS) and preparations; n = 1 patient; no statistics; power-law claim over one decade without fitting tests; entropy depends on image-gap choice.

## Relevance to our project
- **Avalanches axis, methodologically**: this is an avalanche-like analysis before neuronal avalanches were popular in epilepsy. Same steps as ours (`avalanche_criticality/`): binarize, define contiguity in space-time, measure size distributions. Two useful additions: (1) the **coverage distribution** v(s) (size-weighted) is less dominated by many tiny events than p(s); (2) **cluster entropy** S is a single-number summary of repertoire heterogeneity that could complement `avalanche_criticality/repertoire.py`. Caveat: one-decade "power laws" are not evidence of criticality (see criticality-literature skill).
- **Intermittent hypersynchrony**: a regime of mostly local activity with rare system-wide events is exactly what a PPR looks like during IPS (mostly normal photic driving, occasional generalized discharge). Size distributions in PS trains may become bimodal (local events + rare huge ones) rather than "more critical"; test bimodality / heavy tail cut-off rather than slope only.
- Glial K+ buffering is a slow variable candidate (seconds) for the build-up of excitability across a flash train; scalp EEG cannot measure it, but slow DC/infraslow drifts (filtered out in our pipeline) would be its closest correlate.
