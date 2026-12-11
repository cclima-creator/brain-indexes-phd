# Maintained avalanche dynamics during task-induced changes of neuronal activity in nonhuman primates
- Shan Yu, Tiago L. Ribeiro, Christian Meisel, Samantha Chou, Andrew Mitz, Richard Saunders, Dietmar Plenz, 2017, eLife 6:e27119. DOI 10.7554/eLife.27119. Not on Drive (Undermind, cite key Yu17).
- Type: empirical + model + method (adaptive binning)
- Read: full
- Reading-list entry #94.

## Question
Do LFP avalanches change during task-evoked increases of activity, or does the change in apparent avalanche statistics merely reflect changes in event rate with a fixed time bin?

## Data and methods
- 2 rhesus macaques: monkey A left PFC (area 46), cue-triggered visuomotor mapping task (left/right reach), 322 trials; monkey B left premotor arm area, self-initiated reach to a pad, 663 trials. Two ≈ 1 h sessions per animal on consecutive days. One animal per task/area.
- 96-channel Utah-type arrays (10×10, corners missing, 400 µm). LFP 1–100 Hz at 2 kHz; units 0.3–3 kHz at 30 kHz (29 and 43 sorted units).
- Events: negative LFP peaks (nLFP) below −2 SD (A) or −2.5 SD (B), timestamp at minimum.
- Avalanche: occupied bins between empty bins; size = number of nLFPs.
- Fixed binning: Δt = 1/(mean nLFP rate over whole recording) = 4.75 ms (A), 10.3 ms (B). Adaptive binning: Δt recomputed per trial and epoch (≈ 400 ms epochs) from local mean rate. Adaptive thresholding (A): threshold = local mean − 2 SD in 100 ms windows.
- Fit: p(s) = C s^(−α) exp[−(s/s0)^γ] by MLE; LLR vs exponential; bootstrap CIs. Control: trial shuffling per electrode (keeps mean evoked rate, destroys trial-wise correlations). Phase synchrony 50–100 Hz.
- Simulation: critical branching network, k = 16, P = 1/k, with avalanche-triggering external input, supercritical switch, or added Poisson noise.
- No empirical σ, no size–duration scaling, no shape collapse.

## Main results
- Whole recordings: size distributions near exponent −1.5 with cutoff at ≈ 96 electrodes; vs exponential p < 10^-5; trial shuffling abolishes the power law.
- Task: nLFP rate ≈ 8-fold increase ≈ 0.5 s after cue (A, left trials); ≈ 4-fold ≈ 200 ms before touch (B). Fixed binning: excess of large avalanches in high-rate epochs, deficit in low-rate epochs.
- Adaptive binning: epoch distributions become similar, exponent ≈ −1.3 (≈ −1.2 for rate-separated trials in B); epoch comparisons p = 0.05–0.177 (not rejected).
- Phase synchrony unchanged across epochs (≈ 0.55–0.56 A; ≈ 0.450–0.455 B).
- Simulation: adaptive binning restores distributions when rate increase comes from input to a critical network, but not when dynamics become supercritical, and not fully with added uncorrelated noise.

## Claims about criticality / dynamics and the evidence
- Avalanche dynamics are maintained during task-induced activity changes; apparent changes come from rate–bin mismatch. Evidence: adaptive binning/thresholding, shuffle control, stable synchrony, simulations.

## Limitations and criticisms
- Authors: 2 monkeys with task/area confounded; choice of adaptive window; very high/low rates limit binning; not proof of criticality.
- Own: adaptive binning equalises expected events per bin, which by construction normalises much of the rate effect; a driven subcritical system could also look "maintained". No branching or τ estimate.

## Relevance to this project
- Axis: Avalanches. Directly relevant to IPS: photic stimulation changes event rates in occipital channels by large factors. Our pipeline uses a fixed bin (or IEI from the whole recording); we should (i) compute avalanches per condition/epoch with Δt = 1/rate of that epoch (or equivalently fixed-rate thresholds, as in Priesemann 2013), (ii) compare fixed vs adaptive, (iii) add the trial/epoch-shuffle control per electrode. Without this, PS vs NPS differences under IPS may be rate artefacts.

## Key equations / definitions
- Δt = 1/⟨event rate⟩ (fixed: whole recording; adaptive: per trial/epoch)
- p(s) = C s^(−α) exp[−(s/s0)^γ]

## Related papers cited that we should know
- Beggs & Plenz 2003; Petermann et al. 2009; Klaus et al. 2011; Clauset et al. 2009.
- Priesemann et al. 2014: driven slightly subcritical.
- Arviv, Goldstein & Shriki 2015: near-critical stimulus-evoked MEG.
- Fagerholm et al. 2015: focused attention → subcritical dynamics.
