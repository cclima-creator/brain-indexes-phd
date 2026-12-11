# Spike avalanches in vivo suggest a driven, slightly subcritical brain state
- Viola Priesemann, Michael Wibral, Mario Valderrama, Robert Pröpper, Michel Le Van Quyen, Theo Geisel, Jochen Triesch, Danko Nikolić, Matthias H. J. Munk, 2014, Frontiers in Systems Neuroscience 8:108. DOI 10.3389/fnsys.2014.00108. Not on Drive (Undermind, cite key Pri14).
- Type: empirical + model
- Read: full
- Reading-list entry #69.

## Question
Are in vivo spike avalanches consistent with self-organized criticality (SOC), with independent Poisson firing, or with something in between? Can subsampling plus external drive (no separation of time scales, STS) plus slight subcriticality explain the in vivo statistics?

## Data and methods
- Rat CA1 (awake, open field): 5 datasets, 4 rats; single/multi-unit counts 37/4, 77/8, 32/8, 58/8, 58/8.
- Cat area 18, anesthetized, spontaneous: 50 single units.
- Monkey lateral PFC, awake, visual short-term memory task: 3 monkeys, 11 sessions, ≈ 12,000 trials, up to 16 electrodes.
- Total 17 spike experiments; population rates R = 37–1,560 Hz.
- Human intracranial LFP (5 epilepsy patients, 248 contacts, 9–20 days, pooled over wake to deep sleep): 400 Hz, low-pass 40 Hz; event = positive deflection lobe whose area exceeds a threshold set per site to give r = 1/4 Hz; population ⟨IEI⟩ ≈ 80 ms.
- Avalanche: consecutive non-empty bins bounded by empty bins; size = number of events. Bins: spikes 0.5–128 ms; LFP 2.5–2,560 ms; bin often expressed in units of ⟨IEI⟩ = 1/R.
- Measures: f(s), mean size ⟨s⟩ vs bin, frequency of size-one avalanches f(s=1, bs) vs bin, estimated branching parameter σ* vs bin (ratio of events in successive bins), DFA exponent β.
- Models (2,500 units): (1) modified BTW on a 50×50 lattice of non-leaky integrate-and-fire units, coupling α, drive h (α = 1, h → 0 = SOC; α = 0 Poisson; rate kept ≈ 5 Hz; e.g. driven SOC α = 1, h = 0.02 Hz; driven subcritical α = 0.95, h = 0.5 Hz); (2) stochastic branching, k = 4 random targets, p = α/k, p_diss = 0.001. Subsampling 100 of 2,500 units (also 64 random, 4×4 and 8×8 grids).
- Fitting: lognormal, power law with cutoff, stretched exponential compared by likelihood.

## Main results
- Fully sampled SOC: bin-independent power law, τ ≈ 1, cutoff ≈ 1,000; critical branching τ = 1.5. Subsampling makes f(s) bin-dependent; drive plus subsampling makes it change across all bins, like the data.
- In vivo spikes: no consistent power law, not exponential; lognormal best in 16/17 experiments at bs = 1 ⟨IEI⟩ (μ = 0.89 ± 0.25, σ² = 1.2 ± 0.1); power law with cutoff and stretched exponential ≈ 1% worse in likelihood. Some rat distributions look like power laws at one bin only.
- Best matching coupling: ⟨s⟩ and f(s=1) → α ≈ 0.99; σ*(bin) curves → α ≈ 0.98; DFA β = 0.55–0.9 in vivo ↔ 0.98 ≤ α < 0.999 (critical β ≈ 1, Poisson 0.5). Distance from criticality ≈ 0.01–0.02 (not a precise biological estimate).
- σ* is strongly bin-dependent: in driven models < 1 at small bins, > 1 at intermediate, ≈ 1 at large bins, regardless of state; in vivo max ≈ 1.4 vs ≈ 3 for driven critical model.
- Human LFP: f(s) approximately power law but slope changes with bin; ⟨s⟩ and f(s=1) not power laws; σ* without critical peak; mean DFA β ≈ 0.6 → also driven slightly subcritical.
- Distributions similar across species despite ≈ 50-fold rate difference.

## Claims about criticality / dynamics and the evidence
- Not SOC (no STS, bin-dependent statistics, no consistent power law); not Poisson (not exponential); best described as driven, slightly subcritical with overlapping cascades ("mélange of avalanches"). Evidence: convergence of five measures and two model classes under matched subsampling.
- Subcriticality could give a safety margin; drive allows parallel processing (proposed).

## Limitations and criticisms
- Authors: simplified models (no inhibition or leak, homogeneous couplings); Poisson drive; analytical scaling of new measures not derived; no formal model-selection p-values; finite size.
- Own: the coupling α is a model parameter, not a direct estimate of m (later replaced by the MR estimator); LFP thresholding chosen to fix event rate, which itself affects avalanche statistics.

## Relevance to this project
- Axis: Avalanches. The single most relevant methods paper for thresholded field-potential avalanches: (i) an approximate power law at one bin size is not evidence of criticality; check how the slope changes with bin; (ii) σ* from ratios of successive bins (our `branching_ratio_bins`) is not an estimate of m and can exceed 1 in driven subcritical systems; (iii) normalise bins by ⟨IEI⟩ of the summed event train (our binarization code already uses IEI-based avalanche detection, `detect_avalanches(max_iei_s=...)`).
- What to copy: plot ⟨s⟩(bin), f(s=1)(bin), σ*(bin) and DFA of event counts, and compare with driven branching models subsampled to our channel count; fix event rate per channel when comparing groups (PS vs NPS, ayahuasca vs placebo), since rate changes alter all bin-dependent statistics.
- EEG caveat: scalp EEG adds volume conduction; the paper's LFP threshold on lobe area is a concrete alternative to peak amplitude thresholds.

## Key equations / definitions
- f(s) ∼ s^(−τ); avalanche = non-empty bins between empty bins
- σ*_i = n(t_i)/n(t_{i−1}), σ* = mean over defined ratios
- Branching model p = α/k, k = 4; ⟨IEI⟩ = 1/R

## Related papers cited that we should know
- Bak, Tang & Wiesenfeld 1987: SOC.
- Beggs & Plenz 2003: neuronal avalanches.
- Haldeman & Beggs 2005: critical branching maximizes metastable states.
- Priesemann, Munk & Wibral 2009: subsampling effects.
- Priesemann et al. 2013: avalanches from wake to deep sleep (human LFP).
- Ribeiro et al. 2010: spike avalanches across sleep-wake.
- Hahn et al. 2010: avalanches in spontaneous LFP in vivo.
- Harris 1963: branching processes.
