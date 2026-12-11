# Adaptation towards scale-free dynamics improves cortical stimulus discrimination at the cost of reduced detection
- Wesley P. Clawson, Nathaniel C. Wright, Ralf Wessel, Woodrow L. Shew, 2017, PLoS Computational Biology 13(5):e1005574. DOI: 10.1371/journal.pcbi.1005574. PMID 28557985, PMC5469508
- Drive: not on Drive (full text via Undermind, cite key Cla17)
- Type: empirical (turtle ex vivo LFP/MUA) + model. Starred in Wilting & Priesemann 2019 (detection vs discrimination trade-off).
- Read: full (via Undermind)

## Question
After a visual stimulus onset, cortex adapts; does adaptation change avalanche dynamics, and how does that trade off stimulus detection vs discrimination?

## Data and methods
- Ex vivo eye-attached whole-brain preparation, adult red-eared turtles, visual cortex, **14 turtles**. 48 channels of a 3-D microelectrode array; LFP 5–100 Hz, MUA 100–1000 Hz; 30 kHz.
- Stimuli: darkness → 5-s movie (motion-enhanced grayscale, or phase-shuffled, or static grey). Discrimination probe: red dot at 4 levels, 30 ms, 300 ms after onset (transient) or 4 s after onset (steady state). 80 repeats. Transient 0–1 s; baseline 2–5 s; steady 4–5 s.
- Events: LFP peaks beyond **±3 SD** (both polarities). Avalanche = cluster of consecutive peaks with inter-peak interval ≤ **ΔT = mean inter-peak interval of the population (19.3 ± 7.3 ms)** — no fixed bins. Size = number of peaks.
- Fit: MLE truncated power law; fit criterion q (> 0.1 accepted). Deviation measure **δ** = mean of 10 log-spaced differences between the cumulative size distribution and the baseline/reference (δ = 0 scale-free-like; δ > 0 excess large avalanches). No κ, no branching ratio.
- Information: mutual information I(R;S), bias-corrected with 100 stimulus shuffles; responses in 4 bins; detection = movie on/off from 1-s counts; discrimination = 4 dot levels.
- Model: 1000 binary probabilistic neurons, all-to-all, 20% inhibitory, largest eigenvalue of W = 1.03, input strength 0.02, synaptic depression τ_d = 40 steps, recovery τ_r = 400 steps (1 step ≈ 1 ms).

## Main results
- Baseline (adapted) sizes: power law, q = 0.20 ± 0.26, exponent −1.8 ± 0.3. Transient: bimodal, excess of large avalanches; δ = 0.32 ± 0.12 (transient) vs −0.02 ± 0.04 (steady).
- LFP: detection 0.9 ± 0.1 → 0.7 ± 0.2 bits; discrimination −0.01 ± 0.1 → 0.2 ± 0.3 bits. MUA: detection 0.8 ± 0.2 → 0.2 ± 0.2; discrimination 0.001 ± 0.1 → 0.1 ± 0.2.
- Detection ↑ with δ (LFP ρ = 0.6, p < 1e−5; MUA ρ = 0.8, p < 1e−13); discrimination ↓ with δ (LFP ρ = −0.6; MUA ρ = −0.38, p < 0.004).
- Model reproduces: detection 0.57 → 0.17 bits, discrimination 0.25 → 0.46 bits; stronger depression → subcritical, lower discrimination.

## Claims and evidence
Adaptation moves cortex from a supercritical-like transient (large avalanches, good detection) to scale-free-like dynamics (better discrimination). Short-term depression is sufficient to explain it. Discrimination may be best slightly subcritical.

## Limitations and criticisms
- Stated: ex vivo turtle; abrupt strong onset; retinal/thalamic adaptation possible; ideal-observer information, not behaviour.
- Own: "near criticality" inferred only from avalanche-size shape (δ); large SD of information values; δ is relative to a baseline that is assumed critical.

## Relevance to this project
- Very close to our IPS design: a stimulus onset transiently produces excess large avalanches; our photic trains could be analysed in transient vs adapted windows. Their avalanche definition (±3 SD, IEI ≤ mean inter-peak interval) is the same family as our `detect_avalanches(max_iei_s)`. δ is a simple, fit-free index of departure from a reference distribution — useful for PS vs NPS comparisons where fits on 19 channels are fragile. In PPR, loss of adaptation (persistent δ > 0) is a candidate marker.

## Key equations
p_i(t+1) = Ω_i σ_i + Σ_j W_ij s_j; W_ij(t+1) = W_ij + (W°_ij − W_ij)/τ_r − W_ij s_j/τ_d.

## Related papers cited that we should know
Shew 2009/2011 (dynamic range, information capacity); Shew et al. 2015 Nat Phys (adaptation to criticality in turtle); Gautam 2015; Kinouchi & Copelli 2006.
