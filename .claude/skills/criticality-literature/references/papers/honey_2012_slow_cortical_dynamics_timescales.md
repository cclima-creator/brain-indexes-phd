# Slow Cortical Dynamics and the Accumulation of Information over Long Timescales
- Christopher J. Honey, Thomas Thesen, Tobias H. Donner, Lauren J. Silbert, Chad E. Carlson, Orrin Devinsky, Werner K. Doyle, Nava Rubin, David J. Heeger, Uri Hasson, 2012, Neuron 76(2):423-434. DOI: 10.1016/j.neuron.2012.08.011
- Source: open-access PDF via Undermind (cite key Hon12)
- Type: empirical (ECoG)
- Read: full main text + methods via Undermind full-text reader; 6 supplementary figures and 1 table not available
- Reading list: Wilting & Priesemann 2019, ref #35

## Question
Do cortical sites that integrate information over long periods (long temporal receptive windows, TRW) also have intrinsically slower population dynamics?

## Data and methods
- Subdural ECoG, 5 epilepsy patients (left-hemisphere coverage), 922 electrodes, 10 mm spacing → 573 after exclusions → 231 after common-average regression and removal of channels with spectral bursts (> 6 IQR from median) → 74 with significant repeat reliability (FDR q < 0.01).
- Stimulus: 325-s movie clip (Dog Day Afternoon), intact, coarse-scrambled (24 segments, 7.1-22.3 s), fine-scrambled (334 segments, 0.53-1.62 s), each twice; 30 s fixation before each.
- Signal: 30 kHz, 0.6 Hz hardware high-pass, downsampled to 400 Hz; multitaper power every 100 ms (1 s windows, 3 Slepian tapers, 4 Hz width); bands theta 4-8, alpha 8-12, low beta 12-20, high beta 20-28, gamma 28-56, broadband 64-200 Hz (line-noise bands excluded); power normalized by mean and log-transformed. Main signal: broadband high-frequency power (proxy for local firing).
- TRW index = r_intact − r_fine (repeat reliability).
- Timescale measures: LowFq = fraction of broadband-power modulation spectrum below 0.1 Hz (60-s Hamming blocks, 30-s overlap); ACW = full width at half maximum of the autocorrelation of broadband power (20-s blocks, 10-s overlap; resolution 0.1 s).
- Null: block permutation (20-s blocks, 2000 surrogates) preserving autocorrelation; phase randomization gave similar results. BH-FDR.

## Main results
- Broadband power had the most repeat-reliable sites (74 vs 7-50 in narrow bands).
- TRW increased from early to higher auditory areas (t11 = 2.0, p = 0.04; t10 = 2.6, p = 0.01); frontal sites largest. In STG, TRW anti-correlated with audio-envelope coupling (r = −0.62, p = 0.01, n = 16).
- LowFq correlated with TRW: intact r = 0.46 (p = 3·10⁻⁵), fine-scrambled r = 0.37 (p = 0.001); ACW vs TRW r = 0.33 (intact), r = 0.29 during fixation (p = 0.01), i.e. timescale ordering persists without stimulus.
- Slow (< 0.1 Hz) power fluctuations more reliable than fast ones for intact movie (t73 = 12.6), not for fine-scrambled (p = 0.35).

## Claims about criticality / dynamics and the evidence behind them
Regions that accumulate information over long periods have slower intrinsic dynamics (more low-frequency power, wider autocorrelation), including at rest. Recurrent feedback, short-term plasticity and inter-areal loops proposed as mechanisms; criticality not discussed. Wilting & Priesemann use it as evidence for a hierarchy of intrinsic timescales, which in a branching framework corresponds to region-specific m (τ = −Δt/ln m).

## Limitations and criticisms
- Authors: 0.1 Hz cut-off arbitrary; ACW is not a single timescale; stimulus dynamics can shape timescales; sparse prefrontal/parietal and no early visual coverage; 5 patients.
- Own: epileptic patients; ACW of a power envelope depends on the spectral window (1 s) and smoothing — absolute values are method-bound; only correlational.

## Relevance to this project
- Supports computing an intrinsic timescale per region (autocorrelation width / exponential τ) as part of the Avalanche/Chaos axes, and comparing occipital vs frontal in IPS (photic drive could shorten or lengthen τ).
- Method detail worth copying: block-permutation surrogates that preserve autocorrelation; common-average regression; ACW computed in overlapping blocks. For scalp EEG, broadband 64-200 Hz is not usable (muscle); use band envelopes or the broadband signal and accept volume-conduction mixing.

## Key equations / definitions
- TRW(i) = r_intact(i) − r_fine(i).
- LowFq = power < 0.1 Hz / total power of the modulation spectrum.
- ACW = 2 × first lag where mean autocorrelation < 0.5.

## Related papers cited that we should know
- Hasson et al. 2008 — fMRI hierarchy of TRWs (note hasson_2008).
- Lerner et al. 2011 — TRW mapping with narrated story.
- Manning et al. 2009 — broadband LFP power tracks spiking.
- He et al. 2010 — scale-free brain activity.
- Murray et al. 2014 — intrinsic timescale hierarchy in monkeys (note murray_2014).
