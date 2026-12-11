# Neuronal long-range temporal correlations and avalanche dynamics are correlated with behavioral scaling laws
- J. Matias Palva, Alexander Zhigalov, Jonni Hirvonen, Onerva Korhonen, Klaus Linkenkaer-Hansen, Satu Palva, 2013, PNAS 110(9):3585-3590. DOI: 10.1073/pnas.1216855110
- Source: open-access PDF via Undermind (cite key Pal13)
- Type: empirical (MEG/EEG source level) + behaviour
- Read: main article (6 pages) via Undermind full-text reader; SI Appendix not available, so DFA fit range, event threshold and bin are missing
- Reading list: Wilting & Priesemann 2019, ref #60

## Question
Are individual differences in behavioural scaling (LRTC of detection performance) related to neuronal LRTC and avalanche exponents, and are LRTC and avalanches related?

## Data and methods
- 14 healthy adults; 3 × 30-min task recordings + 10-min rest; MEG 306 sensors + 60 EEG, 600 Hz; MaxFilter; MNE source model, 400 cortical patches, 148 Destrieux parcels.
- Task: continuous threshold-level auditory/visual detection (~50% hits), ISI 1.5-6 s, 480 stimuli per run.
- LRTC: DFA on Morlet envelopes at 5, 7.5, 10, 15, 20, 30 Hz and on broadband (1-30 Hz); behavioural DFA on hit/miss sequences.
- Avalanches: broadband source data, peak detection, avalanche = contiguous samples containing ≥ 1 peak; size = peaks, lifetime = samples. Exponents "as in" earlier work; κ index. Surrogates, empty-room and simulated uncorrelated sources as controls.

## Main results
- Behavioural DFA exponents: 44% of variance between subjects, 11% task.
- Behavioural vs 10-Hz neuronal DFA: r = 0.77 (task), 0.76 (rest), p < 0.002, n = 14.
- Avalanche size exponent ~ −1.31 and lifetime ~ −1.93 (example), κ = 0.99. Original data fit power law better than exponential (p < 10⁻¹⁰); surrogates fit exponential (p < 10⁻⁴).
- Avalanche exponents correlate with behavioural scaling (r = −0.52 to −0.62) and with neuronal LRTC (10 Hz: r = −0.77 to −0.79 in task). Partial correlations: LRTC explains the avalanche-behaviour link, not vice versa.

## Claims about criticality / dynamics and the evidence behind them
Brain activity operates near criticality and its individual "distance" shapes behavioural scaling. Evidence: co-variation of LRTC, avalanche exponents and behaviour across 14 subjects; no direct branching estimate.

## Limitations and criticisms
- Authors: biological origin of behavioural fluctuations unclear; possibly epiphenomenal.
- Own: comparison of power law vs exponential only (not lognormal/truncated power law); source leakage between 400 patches creates spurious co-activations; avalanche definition on continuous samples is close to bin = sampling interval; n = 14 correlations. Inter-individual correlation of exponents does not require criticality: any common latent factor (e.g., arousal, SNR) affects all of them.

## Relevance to this project
- Precedent for M/EEG avalanches + LRTC in the same subjects, and for the inter-individual correlation of Avalanche and Synchrony axes that we will also compute — useful to cite but the methodological parameters must be taken from the SI (author should provide PDF of SI if needed).
- κ index: our repo should report κ alongside MLE exponents (cheap, bin-dependent).
- Their source-level approach differs from our 19-channel sensor / 5-IC reconstruction; leakage remains an issue in both.

## Key equations / definitions
- DFA F(n) ∝ n^β; P(s) ∝ s^{α_size}, P(T) ∝ T^{α_lifetime}; κ ≈ 1 for critical branching.

## Related papers cited that we should know
- Linkenkaer-Hansen et al. 2001 — LRTC (note linkenkaerhansen_2001).
- Monto et al. 2008 — very slow EEG fluctuations predict detection.
- Poil et al. 2012 — joint emergence of LRTC and avalanches at E/I balance (note poil_2012).
- Petermann et al. 2009 — avalanches in awake monkeys (note petermann_2009).
