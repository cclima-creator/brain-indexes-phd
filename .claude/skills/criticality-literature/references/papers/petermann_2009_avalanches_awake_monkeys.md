# Spontaneous cortical activity in awake monkeys composed of neuronal avalanches
- Thomas Petermann, Tara C. Thiagarajan, Mikhail A. Lebedev, Miguel A. L. Nicolelis, Dante R. Chialvo, Dietmar Plenz, 2009, PNAS 106(37):15921-15926. DOI: 10.1073/pnas.0904089106
- Source: open-access PDF via Undermind (cite key Pet09)
- Type: empirical (LFP, awake monkey)
- Read: main article incl. Methods and captions via Undermind full-text reader; SI not available
- Reading list: Wilting & Priesemann 2019, ref #62

## Question
Is spontaneous LFP activity in awake monkeys organized as neuronal avalanches with scale invariance consistent with criticality?

## Data and methods
- 2 rhesus monkeys, ~40 min each, no task, sleep-like slow-wave periods excluded. Monkey A: M1 array, 32 channels; monkey B: 4 arrays (bilateral M1, PMd), 16 channels each (5 arrays analysed).
- LFP 500 Hz, 1-100 Hz, notch 60 Hz, z-scored per channel. nLFP = negative peaks beyond threshold −1.5 to −4.5 SD (main −2 SD).
- Avalanches: events from all channels in bins Δt = 4 ms (2-32 ms tested); avalanche = contiguous occupied bins; size = number of nLFPs, lifetime = occupied bins × Δt. Mean IEI not reported.
- Fit: linear regression on log-binned distributions, s = 1 to array size (16 or 32); 10⁴-10⁵ avalanches per distribution. Controls: per-electrode time shuffling (up to 80), random event removal, phase-shuffled LFP. KS tests.

## Main results
- nLFP amplitude correlates with local firing (R = 0.55-0.70); 88-92% of units locked to nLFPs.
- Size distributions power law up to an array-size cutoff; exponent between −1 and −2; α depends on bin as α ∼ Δt^β with β = −0.04 to −0.16 (e.g. −0.15 ± 0.01 monkey A).
- Threshold −1.5 to −4.5 SD (events drop ~100×): distributions statistically unchanged (KS p > 0.05; slope change 0.07 ± 0.06 per SD). Random event removal does not preserve this.
- Time shuffling → exponential sizes; lifetimes scale-invariant across bin and threshold.
- σ = 1 cited from earlier slice work, not estimated here.

## Claims about criticality / dynamics and the evidence behind them
Awake cortex shows avalanches with scale invariance in space (cutoff follows array size), time (bin) and amplitude (threshold), most likely reflecting a critical state. Evidence: distributional shape and invariances; no branching estimate or formal fit.

## Limitations and criticisms
- Authors: rest ≠ controlled idle; 2 monkeys; depth uncertain.
- Own: LS fits on log-binned data within ≤ 1.5 decades (cutoff at 16-32 electrodes) cannot distinguish power law from alternatives; bin-dependent exponent is exactly what coarse sampling produces in subcritical and reverberating models (Pinheiro Neto 2022: β ≈ 0.14-0.23); LFP overlap between electrodes inflates co-activation. In the same animals, spike avalanches look subcritical (Priesemann 2014).

## Relevance to this project
- Reference protocol for thresholded field-potential avalanches: z-score, negative peaks, threshold sweep −1.5 to −4.5 SD, bin sweep 2-32 ms, time-shuffled surrogates. Our `avalanche_criticality/` should reproduce the threshold and bin sweeps and report α(Δt) and its slope β.
- With 19 scalp channels the cutoff is at most 19 (or 5 ICs): less than 1.3 decades — exponent fitting is essentially uninformative; emphasize shape changes, shuffle controls and m/τ instead.

## Key equations / definitions
- P(s) ∼ s^α; α ∼ Δt^β; σ = descendants/ancestors.

## Related papers cited that we should know
- Beggs & Plenz 2003; Gireesh & Plenz 2008 — avalanches and nested oscillations.
- Stewart & Plenz 2006 — inverted-U dopamine dependence of avalanches.
- Priesemann, Munk & Wibral 2009 — subsampling effects in vivo.
- Pinheiro Neto et al. 2022 — coarse sampling bias (note pinheironeto_2022).
