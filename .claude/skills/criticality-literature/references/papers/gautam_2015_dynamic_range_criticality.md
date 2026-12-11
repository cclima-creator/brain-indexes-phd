# Maximizing Sensory Dynamic Range by Tuning the Cortical State to Criticality
- Shree Hari Gautam, Thanh T. Hoang, Kylel McClanahan, Stephen K. Grady, Woodrow L. Shew, 2015, PLoS Computational Biology 11(12):e1004576. DOI: 10.1371/journal.pcbi.1004576. PMID 26623645, PMC4666488
- Drive: not on Drive (full text via Undermind, cite key Gau15)
- Type: empirical (rat in vivo MUA) + model
- Read: full (via Undermind; dynamic-range values read from figures, marked)

## Question
Is somatosensory dynamic range in vivo maximal when cortical state is near criticality (κ ≈ 1)?

## Data and methods
- 13 adult male Sprague–Dawley rats, 94 recordings, **urethane** (1.5 g/kg) after isoflurane induction. Barrel cortex, 32-channel arrays, **MUA** (300–3000 Hz, thresholded).
- State manipulation: topical muscimol 20 µM, bicuculline methiodide 20 or 40 µM, no-drug, wash; plus spontaneous state variation.
- Stimuli: 1-s air puffs to whiskers, 10 intensities × 20 repeats; stimulus = dominant-whisker speed in first 100 ms (0–30 mm/s, video).
- Response = MUA rate in first 100 ms; sigmoid fit; **dynamic range Δ = 10 log10(S90/S10) dB**.
- Avalanches: population MUA count above threshold (bins 7.5 ± 3 ms; threshold 11 ± 5 spikes/bin); size = total spikes. **κ** vs reference power law −1.5 (10 log-spaced CDF differences, +1). Mean zero-lag Pearson correlation (496 pairs). No branching ratio. Robustness to bin and threshold (S2).
- Model: 1000 binary probabilistic neurons, all-to-all heterogeneous weights, 20% inhibitory, largest eigenvalue 1, inhibitory weights scaled by 0–3; activity-dependent depression (history T = 80 ms); external p_ext ≤ 1e−3.

## Main results
- κ spans ≈ 0.7–1.4; correlation rises sigmoidally with κ, with κ ≈ 1 the boundary between low and high correlation.
- Dynamic range peaks near κ ≈ 1 (plot-read ≈ 5–7 dB peak, range ≈ 1–10 dB); no inferential test reported for the peak.
- Disinhibition → large intermittent bursts (not saturated activity). Model with depression and restricted stimulus range reproduces the peak near criticality; with the full stimulus range the maximum moves to the supercritical side.

## Claims and evidence
Dynamic range in vivo is maximised near criticality (κ ≈ 1) — experimental support for Kinouchi & Copelli 2006, under anaesthesia.

## Limitations and criticisms
- Stated: urethane; MUA; the optimum location depends on depression and stimulus range in the model.
- Own: κ as sole criticality marker (relative to −1.5); state manipulated by drugs also changes excitability and firing rates directly; the optimum is model-assumption dependent (supports Wilting & Priesemann's "optimum need not be at criticality").

## Relevance to this project
- PS vs NPS: local disinhibition produced bursty large avalanches (κ > 1) — the pharmacological analogue of photosensitive hyperexcitability; dynamic range of the photic response vs flash frequency/intensity could be an index. Their avalanche definition (thresholded population count, bins ≈ 7.5 ms) resembles our channel-summed events.

## Key equations
Δ = 10 log10(S90/S10); p_i(t) = clip(Σ_j W_ij s_j(t−1)/h_i(t), 0, 1).

## Related papers cited that we should know
Kinouchi & Copelli 2006 Nat Phys; Shew et al. 2009 J Neurosci (dynamic range in cultures); Larremore 2011.
