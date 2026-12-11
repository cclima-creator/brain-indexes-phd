# Spike avalanches exhibit universal dynamics across the sleep-wake cycle
- Tiago L. Ribeiro, Mauro Copelli, Fábio Caixeta, Hindiael Belchior, Dante R. Chialvo, Miguel A. L. Nicolelis, Sidarta Ribeiro, 2010, PLoS ONE 5(11):e14129. DOI 10.1371/journal.pone.0014129. Not on Drive (Undermind, cite key Rib10).
- Type: empirical + model
- Read: full
- Reading-list entry #71.

## Question
Do spike avalanches in freely behaving rats keep the same statistics across waking, slow-wave sleep (SWS) and REM, and how do they differ under anesthesia?

## Data and methods
- 14 adult male Long-Evans rats: 7 freely behaving (FB), 7 anesthetized (AN, ketamine–xylazine, recorded 4–6 h until recovery).
- Areas: V1, S1, hippocampus (HP); chronic multielectrode arrays, up to 4 neurons/electrode, 45–126 neurons per rat; spikes 40 kHz, LFP 500 Hz.
- FB states: WK, SWS, REM; experiment stages PRE, EXP (20 min novel objects), POST; 27 FB size distributions. Pooled times WK 62,500 s, SWS 39,690 s, REM 5,530 s.
- Bin Δt = mean IEI of the pooled spike train, per rat/area/state/stage (2–50 ms). Avalanche between empty bins; size = spikes; duration = bins × Δt.
- Fits: lognormal, power law, exponential; KS at p = 0.05; normalised squared residuals N²_red. Waiting-time distributions for avalanches with s ≥ s_c rescaled by mean waiting time; fits with double power law (DPL) and gamma. Spectra and DFA of the avalanche-size series. Surrogate: shuffling each neuron's ISIs.
- Model: 2D excitable cellular automaton at its critical point (p_c ≈ 0.38) sampled like an MEA; variant with weak sparse periodic drive for anesthesia.

## Main results
- FB size distributions: heavy-tailed but not power law; lognormal accepted in 23/27 (KS), none compatible with power law or exponential; similar across states, stages and regions.
- AN: truncated power laws with exponents 0.9–1.8 across animals.
- Waiting-time collapse across natural states but not anesthesia; DPL exponents pooled α = 0.76 ± 0.07, β = 3.0 ± 0.4 (surrogate α = 0.5 ± 0.2, β = 4.8 ± 1.3); per area/state e.g. V1 α = 0.73/0.81/0.85 (WK/SWS/REM).
- 1/f-like spectra of size series (WK); DFA ≈ 0.86–1.14 in FB vs ≈ 0.64 (poor fit) under anesthesia.
- Model: critical automaton fully sampled gives a power law; MEA-like undersampling gives lognormal-like distributions like FB data.
- No empirical branching ratio reported.

## Claims about criticality / dynamics and the evidence
- A common (critical-like) regime persists across WK, SWS, REM: evidence from similar size distributions, waiting-time collapse, 1/f and DFA.
- Anesthesia breaks the temporal organization (rhythmic activity, characteristic inter-avalanche time) even though sizes look power-law.
- Lognormal FB sizes are compatible with a subsampled critical system.

## Limitations and criticisms
- Authors: strong MEA undersampling; indirect evidence; the model does not reproduce waiting-time scaling; only ketamine–xylazine; male rats.
- Own: "compatible with a subsampled critical model" is not evidence for criticality (a subcritical model may fit equally; see Priesemann 2014, Wilting & Priesemann 2019). Opposite conclusion on state-dependence to Priesemann 2013 (states differ) — methodological choices (rate normalisation, size measure) matter.

## Relevance to this project
- Axis: Avalanches and Synchrony (DFA). Shows that a power law can appear under anesthesia while temporal signatures (DFA, waiting-time collapse) disappear: report both distribution exponents and temporal measures (DFA of event-size series, waiting times) for ayahuasca and IPS.
- Bin = mean IEI per condition is the standard our `detect_avalanches` follows; note that when IEI differs by group the bin differs too.
- Waiting-time collapse is an extra index we do not compute (could live in `iei.py`).

## Key equations / definitions
- Lognormal P(s) ∝ (1/(sσ)) exp[−(ln s − μ)²/(2σ²)]
- Waiting-time scaling D(t; s_c) = t_avg^(−1) F(t/t_avg)

## Related papers cited that we should know
- Beggs & Plenz 2003; Petermann et al. 2009 (avalanches in awake monkeys).
- Kinouchi & Copelli 2006: maximal dynamic range at criticality.
- Linkenkaer-Hansen et al. 2001: LRTC in oscillations.
- Bédard, Kröger & Destexhe 2006: 1/f not SOC.
- Priesemann, Munk & Wibral 2009: subsampling.
- Peng et al. 1995: DFA.
