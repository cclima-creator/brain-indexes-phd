# A hierarchy of intrinsic timescales across primate cortex
- John D. Murray, Alberto Bernacchia, David J. Freedman, Ranulfo Romo, Jonathan D. Wallis, Xinying Cai, Camillo Padoa-Schioppa, Tatiana Pasternak, Hyojung Seo, Daeyeol Lee, Xiao-Jing Wang, 2014, Nature Neuroscience 17(12):1661-1663. DOI: 10.1038/nn.3862
- Source: PDF via Undermind (cite key Mur14)
- Type: empirical (meta-dataset of single units)
- Read: main article + Online Methods via Undermind full-text reader; Supplementary Note and figures not available
- Reading list: Wilting & Priesemann 2019, ref #57

## Question
Do spontaneous spike-count fluctuations decay with area-specific intrinsic timescales, and do these follow the cortical hierarchy?

## Data and methods
- Macaques: 6 labs, 26 monkeys, 7 areas (MT 544, LIP 414, LPFC 3148, OFC 2249, ACC 1974, S1 711, S2 928 neuron-task counts).
- Pre-stimulus foreperiod (fixation / lever hold; 500-1500 ms). Spike counts in 50-ms bins (±20% gives similar results); across-trial Pearson correlation between bins at lag kΔ (removes time-varying mean).
- Population fit per area/dataset: R(kΔ) = A[exp(−kΔ/τ) + B]; fit starts at the lag of maximal decrease in mean autocorrelation (excludes refractoriness/adaptation at short lags). Stationary trial blocks only. Jackknife SE; Spearman, regression.

## Main results
- τ ≈ 50-350 ms; consistent ordering across datasets (r_s = 0.89, p < 10⁻⁵): MT 64-77, S1 65, LIP 91-138, S2 149, LPFC 127-195, OFC 176-188, ACC 257-340 ms.
- Ordering matches anatomical hierarchy (r_s = 0.97, p = 0.002; OFC exception). Offset B increases with τ. Reward-memory timescales ~10× longer, same ordering. Firing-rate differences do not explain τ.

## Claims about criticality / dynamics and the evidence behind them
Cortex has a hierarchy of intrinsic timescales: short in sensory areas (tracking input), long in prefrontal (integration). Mechanisms (recurrent excitation, NMDA, short-term plasticity, neuromodulation) not determined. No claim about criticality; Wilting & Priesemann reinterpret τ in terms of branching parameter: τ = −Δt/ln m, so areas differ in m (e.g., τ = 300 ms with Δt = 4 ms gives m ≈ 0.987).

## Limitations and criticisms
- Authors: mechanism open; finite foreperiod pushes long timescales into the offset B; "intrinsic" is condition-dependent.
- Own: population fit gives one τ per area; neuron-level heterogeneity is ignored. The across-trial correlation design needs trials; resting EEG lacks this, so one must use within-segment autocorrelation and control nonstationarity.

## Relevance to this project
- Template for estimating an intrinsic timescale: exponential with offset, starting the fit after the short-lag transient — the same logic as the MR estimator (r_k = b·m^k), which also tolerates subsampling (b < 1). For EEG, apply to event counts or continuous amplitude per region; expect longer τ frontally than occipitally; IPS may entrain/shorten occipital τ.
- Report τ (ms) next to m, as the skill requires.

## Key equations / definitions
- R(kΔ) = A[exp(−kΔ/τ) + B]; τ = intrinsic timescale; B = contributions slower than the window.

## Related papers cited that we should know
- Felleman & Van Essen 1991 — cortical hierarchy.
- Bernacchia et al. 2011 — reservoir of time constants for memory traces.
- Wang 2002 — synaptic reverberation and persistent activity.
- Chaudhuri et al. 2015 — large-scale model of timescale hierarchy (reading list #13).
