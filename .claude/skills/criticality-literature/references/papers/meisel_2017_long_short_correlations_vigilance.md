# The Interplay between Long- and Short-Range Temporal Correlations Shapes Cortex Dynamics across Vigilance States
- Christian Meisel, Andreas Klaus, Vladyslav V. Vyazovskiy, Dietmar Plenz, 2017, J Neurosci 37(42):10114-10124 (pages as listed in the reading list). DOI: 10.1523/JNEUROSCI.0448-17.2017
- Source: Undermind (cite key Mei17b); the PDF read is the arXiv preprint arXiv:1706.03836v1 — check numbers against the published version
- Type: empirical (rat LFP + units) + model
- Read: full preprint via Undermind full-text reader
- Reading list: Wilting & Priesemann 2019, ref #53

## Question
How do neuronal timescales (spike autocorrelation decay) change across wake, REM and NREM sleep, and with sleep deprivation and recovery?

## Data and methods
- Rats. Dataset 1: 7 animals, frontal LFP + MUA (30 kHz; LFP 1-40 Hz), 6 h sleep deprivation then 5-6 h recovery. Dataset 2: 13 WKY rats, frontal/parietal LFP + single units + epidural EEG, 4 h deprivation + 6 h recovery; 4-s scoring epochs (quiet wake Q, REM, NREM).
- Spike-count autocorrelation: 100-ms bins, Pearson correlation across 4-s intervals; units ≥ 8 spikes/interval, ≥ 10 intervals/hour; fit R(kΔ) = A(e^{−λkΔ} + B), accepted if R² ≥ 0.5.
- Large-amplitude LFP events: positive 2-6 Hz half-waves above median + 1 SD; LFP recovery after negative events ≤ −2 SD (≥ 200 ms apart), exponential recovery fit 30-100 ms after trough.
- Model: 100 all-to-all binary neurons at K = 1 (critical), with probability of neurons going "offline".

## Main results
- Autocorrelation decays slowly in quiet wake and REM, significantly faster in NREM (n = 13; with matched 3-5 Hz rates, ANOVA F = 29, p = 4·10⁻¹³). Quiet-wake decay rates 0.0017 ± 0.0002 (frontal) and 0.0015 ± 0.0002 (parietal), which the authors state correspond to ~400 ms timescales.
- During 6 h deprivation, decay rate increased (F = 2.91, p = 0.015; SD0 vs SD6 p = 0.002; recovery p = 0.01), but only in segments containing large-amplitude LFP events (local sleep-like OFF periods); segments without them unchanged.
- LFP recovery rates increased with deprivation and reverted after sleep (F = 3.5, p = 0.004).
- Model: increasing offline probability at K = 1 speeds autocorrelation decay and recovery.

## Claims about criticality / dynamics and the evidence behind them
Wake/REM cortex has long timescales (consistent with near-critical dynamics); NREM and sleep pressure introduce intermittent OFF periods that shorten timescales, i.e. move dynamics away from criticality. Experimental evidence is timescales, not branching or avalanches.

## Limitations and criticisms
- Authors: coexisting states require high spatiotemporal resolution; subcortical control not tested.
- Own: the ~400 ms wake timescale corresponds to m ≈ 0.99 for 4-ms steps (τ = −Δt/ln m) — consistent with the reverberating regime of Wilting & Priesemann, not with m = 1. The "average" shortening with sleep pressure is a mixture of two states, a warning against averaging timescales over heterogeneous epochs.

## Relevance to this project
- Supports computing intrinsic timescales (exponential fit with offset) as a criticality-distance proxy, but per homogeneous segment: IPS blocks, eyes-closed alpha, drowsiness and photoparoxysmal epochs must be separated before averaging. Detect large-amplitude slow events (e.g. median + 1 SD threshold) and analyse with/without them.
- The R(kΔ) = A(e^{−kΔ/τ} + B) form (also Murray 2014) is what the MR estimator generalizes (r_k = b m^k).

## Key equations / definitions
- R(kΔ) = A(e^{−λkΔ} + B), Δ = 100 ms; τ = 1/λ.
- LFP recovery S(t) = A e^{−λt} + B.
- Model: K = 1 critical, K < 1 subcritical, K > 1 supercritical.

## Related papers cited that we should know
- Vyazovskiy et al. 2011 — local sleep in awake rats.
- Murray et al. 2014 — intrinsic timescale hierarchy (note murray_2014).
- Massimini et al. 2005 — breakdown of effective connectivity in sleep.
- Tagliazucchi et al. 2013 — loss of LRTC in deep sleep (fMRI).
- Shew et al. 2009 — dynamic range at criticality.
