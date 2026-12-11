# Cascades and Cognitive State: Focused Attention Incurs Subcritical Dynamics
- Erik D. Fagerholm, Romy Lorenz, Gregory Scott, Martin Dinov, Peter J. Hellyer, Nazanin Mirzaei, Clare Leeson, David W. Carmichael, David J. Sharp, Woodrow L. Shew, Robert Leech, 2015, Journal of Neuroscience 35(11):4626–4634. DOI: 10.1523/JNEUROSCI.3694-14.2015. PMID 25788679, PMC4363389
- Drive: not on Drive (full text via Undermind, cite key Fag15)
- Type: empirical (simultaneous scalp EEG–fMRI, humans)
- Read: full (via Undermind)

## Question
Do scalp-EEG cascades differ between rest and focused attention, do they map onto BOLD activity, and do they relate to reaction time?

## Data and methods
- 18 recruited, **16 analysed**; simultaneous EEG–fMRI. 480-s eyes-open rest; 520-s choice reaction task (arrows → left/right hand) in alternating 49-s task / intermittent-rest blocks.
- **30 scalp channels** (extended 10–20), 5 kHz, low-pass 40 Hz, downsampled to **250 Hz**. fMRI TR = 2 s.
- Preprocessing: gradient template subtraction, ICA-based cardioballistic removal (ECG-guided), blink/movement ICs removed, bad segments/channels rejected, high-pass 0.1 Hz, per-channel z-score.
- Events: |z| > **2 SD** (both polarities), binarised; summed across the 30 channels → count series. **8-ms bins**; cascade = run of non-empty bins bounded by empty bins; size = sum of counts; duration = number of bins. Robustness: thresholds 1–2.5 SD, bins 4–12 ms.
- No MLE exponent, no branching ratio: **κ** against a reference P(s) ∝ s^−1.5 (xmax = largest cascade, xmin = 0.1% of max; references −1.2 to −1.8 also tested). κ = 1 reference, < 1 subcritical, > 1 supercritical.
- Shape collapse overlap; temporally shuffled control. EEG-informed fMRI: cascade timings convolved with double-gamma HRF.

## Main results
- Continuous rest κ ≈ 1; task κ < 1; task vs continuous rest F(1,117) > 7.97, p < 0.01 across parameters. Intermittent rest in between. Number of cascades not different (t(15) < 0.74, p > 0.52). No mean κ values given in text.
- Shape collapse overlap: rest 95.8 ± 1.1%, task 88.0 ± 1.9%, intermittent rest 89.7 ± 1.4%, shuffled < 71.3 ± 4.7%.
- Within task, faster RT with κ closer to 1 (κ ≈ 0.9 → 1; t(68) < −3.19, p < 0.02).
- Cascades ↔ BOLD in auditory, visual, somatosensory, motor cortex.

## Claims and evidence
Focused attention makes whole-scalp dynamics subcritical (κ < 1), but better performance when closer to the resting near-critical value; authors speculate an optimum slightly below 1 (U-shape not shown).

## Limitations and criticisms
- Stated: scalp cascades aggregate the whole brain, not microscopic avalanches; poor localisation; modest n; regional criticality not tested.
- Own: κ with a fixed −1.5 reference conflates "exponent different from 1.5" with "subcritical"; with 30 channels, sizes span ≈ 1–2 decades; volume conduction and EEG-in-scanner artefacts; no LLR/GOF. In the Wilting–Priesemann reading, κ < 1 during task = moving further into the reverberating/subcritical band — consistent with task-dependent m.

## Relevance to this project
- The closest published template for our scalp pipeline: ~30 channels, z-score, |z| > threshold, channel-summed counts, fixed bins (8 ms at 250 Hz), parameter sweeps (threshold 1–2.5 SD, bin 4–12 ms) and κ. Our pipeline uses IEI-based grouping (max_iei_s = 8 ms) rather than fixed bins: equivalent order of magnitude. Copy the robustness sweep and the shuffled control; report κ alongside MLE exponents. Shows that state (task vs rest) shifts scalp κ — relevant to IPS vs rest and ayahuasca vs placebo.

## Key equations
κ: distance between the observed cumulative size distribution and a reference power law of exponent −1.5 (the exact formula is not reproduced in the text read; it follows Shew et al. 2009).

## Related papers cited that we should know
Shew et al. 2009 (κ); Priesemann 2013 (sleep); Palva 2013; Tagliazucchi 2012 (fMRI point process).
