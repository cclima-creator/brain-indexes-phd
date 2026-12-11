# Voltage imaging of waking mouse cortex reveals emergence of critical neuronal dynamics
- Gregory Scott, Erik D. Fagerholm, Hiroki Mutoh, Robert Leech, David J. Sharp, Woodrow L. Shew, Thomas Knöpfel, 2014, Journal of Neuroscience 34(50):16611–16620. DOI 10.1523/JNEUROSCI.3474-14.2014. Not on Drive (Undermind, cite key Sco14). Listed as "Sharp et al." in the review.
- Type: empirical
- Read: full
- Reading-list entry #76.

## Question
Do signatures of criticality emerge as mouse cortex recovers from anesthesia to quiet wakefulness, and is cortical activity scale-invariant across spatial resolutions?

## Data and methods
- 3 mice, genetically encoded voltage indicator Butterfly 1.2 in layer 2/3 pyramidal cells (in utero electroporation), one hemisphere imaged transcranially, 50 frames/s (20 ms), 320×240 px, ≈ 33×33 µm/pixel; 60 s sequences ≈ once per minute for up to 200 min during recovery from pentobarbital (80 mg/kg i.p.). Contralateral EEG.
- Events: per-pixel z-score; active when crossing upward through +1 SD (robust 0.5–1.5 SD). Cascades: spatially contiguous (first-neighbour) active clusters followed in time; size z = number of active pixels. No branching ratio, no size-duration relation.
- κ: distance of the cascade-size distribution from a reference power law with exponent 1.5 (x_min = 5% of largest cascade, 5–50; checked 1–10%).
- Formal fit: truncated power law by MLE (τ, x0, xM; xM by KS), log bins 20/decade, 100 surrogates for goodness of fit (Clauset).
- Controls: pixel-wise circular shuffle; spectrum-matched noise. Spatial coarse-graining over four orders of magnitude. Largest cluster vs number of active pixels (order vs control parameter).

## Main results
- Anesthesia: frequent very large cascades (interpreted as supercritical), poor power law; recovery: κ → ≈ 1; anesthesia vs rest differences P < 10^-8, 2.9×10^-6, 1.9×10^-7 (each mouse).
- Rest: power law over 2.8 ± 0.2 decades then exponential cutoff; > 50,000 cascades; deviation < 2.6% ± 0.6% (also 10,000-cascade subsets); anesthesia deviates 13% ± 3%.
- Shuffled and noise controls show no state change.
- Regional κ heterogeneous under anesthesia, homogeneous ≈ 1 in rest; resting κ invariant across spatial resolution with collapse; not under anesthesia.
- Rest: sharp transition in largest cluster between ≈ 10^2 and 10^3 active sites, system dwells near it; anesthesia mostly in large-cluster regime.

## Claims about criticality / dynamics and the evidence
- Waking resting cortex shows multiple criticality signatures (power law, κ ≈ 1, scale invariance, fluctuations near a boundary); pentobarbital anesthesia is supercritical-like.

## Limitations and criticisms
- Authors: one anesthetic; quiet wake only; 3 mice; L2/3 population voltage only.
- Own: low threshold (+1 SD) on a slow (20 ms) mesoscale signal; κ assumes exponent 1.5 as reference; no branching or crackling-noise relation; "supercritical under anesthesia" conflicts with other reports of subcriticality under anesthesia (e.g. Tagliazucchi 2016; Fagerholm 2016 reports other agents) — anesthetic-specific.

## Relevance to this project
- Axis: Avalanches. Mesoscale, spatially contiguous cascade definition is an alternative to our temporal-only avalanches; with scalp EEG a neighbour-graph definition (channel adjacency) is possible but low resolution. κ (Shew 2009) is a simple, robust index for few-channel data; we could compute κ alongside exponents. Spatial coarse-graining invariance is a check we can do with channel subsets/ICA components.

## Key equations / definitions
- P(z) ∼ z^(−k), k = 1.5 reference
- κ: deviation from reference CDF (κ = 1 at reference)

## Related papers cited that we should know
- Beggs & Plenz 2003; Clauset et al. 2009; Klaus et al. 2011.
- Shew et al. 2009: κ and maximum dynamic range.
- Tagliazucchi et al. 2012: fMRI point process criticality.
- Shew & Plenz 2013: functional benefits.
