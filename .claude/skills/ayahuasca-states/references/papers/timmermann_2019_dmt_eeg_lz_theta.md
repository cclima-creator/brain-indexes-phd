# Neural correlates of the DMT experience assessed with multivariate EEG
- Timmermann C, Roseman L, Schartner M, Milliere R, Williams LTJ, Erritzoe D, Muthukumaraswamy S, Ashton M, Bendrioua A, Kaur O, Turton S, Nour MM, Day CM, Leech R, Nutt DJ, Carhart-Harris RL; 2019; Scientific Reports 9: 16324; DOI 10.1038/s41598-019-51974-4; PMC6864083 (read via PubMed Central; no Drive copy)
- Type: empirical (placebo-controlled IV DMT EEG, neurophenomenology)
- Read: full main text (Supplementary Methods for IRASA and LZ details not included)

## Question
How does IV DMT change EEG spectral power (oscillatory vs fractal parts) and signal diversity (Lempel-Ziv), and do these track subjective intensity, plasma DMT and specific experience dimensions minute by minute?

## Data and methods
- n = 13 healthy, psychedelic-experienced (6 F); EEG analysed n = 12 (1 excluded for movement). **Fixed order, single blind**: saline first visit, DMT one week later.
- IV DMT fumarate bolus, 4 doses (7 mg n = 3, 14 mg n = 4, 18 mg n = 1, 20 mg n = 5). Eyes closed, semi-supine, eye shades. EEG 1 min pre to 20 min post.
- EEG: 32-ch BrainProducts, 1000 Hz, plus ECG, EMG (frontalis, temporalis), EOG. Band-pass 1-45 Hz, visual artifact rejection (also removing segments with spoken ratings), ICA removing eye/muscle components (~5-6 per session; alternative cleaning with fewer components gave similar results), average reference, 3-s trials.
- Spectra: multitaper ±0.5 Hz; **IRASA** (Wen & Liu 2016) to split oscillatory and fractal (1/f) power. Bands delta 1-4, theta 4-8, alpha 8-13, beta 13-30, low gamma 30-45 Hz.
- **LZs**: binarise each channel by the mean of its Hilbert amplitude envelope, LZ76 phrase count, normalised by the same binary sequence shuffled (0-1). **LZsN**: LZs normalised to control for spectral power (details in supplement - phase-randomised surrogates in Schartner 2017).
- Time-averaged (5 min post vs placebo) and minute-by-minute analyses; cluster permutation (cluster-forming p = 0.05, 7500 permutations); correlations with real-time intensity ratings (every minute), plasma DMT (2, 5, 12, 20, 33, 60 min), micro-phenomenological interview dimensions (visual, bodily, emotional/metacognitive), VAS.

## Main results
- Subjective intensity higher than placebo for 17 min; peak 2-3 min.
- First 5 min: **alpha decrease** (max t(11) = -3.87, cluster p = 5e-4), beta decrease (t = -3.30, p = 0.033). Oscillatory component: same. **Fractal component reduced in all bands < 30 Hz.**
- **LZs increased** (max t(11) = 8.09, cluster p = 2.7e-4); LZsN increased (t = 4.26, p = 0.003).
- **Theta became the dominant peak** under DMT (7.36 Hz vs placebo alpha peak 9.28 Hz, p = 0.029), visible mainly after removing the fractal part. Minute-by-minute: delta/theta dropped at minute 1, then normalised/increased (oscillatory) at minutes 2-3 (peak effects).
- Intensity correlated negatively with alpha and beta (all channels), positively with oscillatory delta and theta, and positively with LZs (posterior and central) and LZsN (posterior only). Plasma DMT: negative with alpha/beta, positive with LZs/LZsN.
- LZ increase strongest occipital; alpha decrease strongest central.
- Visual dimension: alpha/beta decrease, oscillatory delta/theta increase, LZ increase; bodily: beta decrease; emotional/metacognitive: alpha decrease, LZ increase.

## Claims about criticality / dynamics and the evidence behind them
- Claim: LZ increase supports the entropic brain hypothesis "within a critical zone"; entropy indexes richness of conscious content. Evidence: correlations of LZ with intensity and plasma; no criticality measure computed.
- Claim: emergent theta/delta during "breakthrough" reflects a switch to endogenously driven, dream-like processing, possibly medial-temporal - speculative (no source localisation).
- LZs is called the "positive complement" of alpha loss, i.e. the authors themselves accept that much of LZ change follows from spectral change; LZsN is their partial control.

## Limitations and criticisms
- Authors: 4 different doses; fixed order (placebo always first).
- Own: n = 12, single blind; order and expectancy confounds; correlations across minutes pool within-subject time courses (non-independent samples, strong autocorrelation); EMG during peak effects may raise LZ and high-frequency power even after ICA; LZ binarised by envelope mean depends on amplitude distribution and spectral shape; "fractal power reduced" is reported as power in bands, not as slope/exponent - unclear whether exponent or offset changed.

## Relevance to this project
- **Chaos axis (LZ)**: direct template for LZ under a DMT-based state. Copy: report LZ both raw and normalised against phase-randomised surrogates (to separate spectral from non-spectral complexity). Our 5-ICA-component reconstruction lowers the number of independent signals and can lower LZ by itself - compare conditions only after identical reconstruction.
- **Power axis**: alpha suppression + possible theta peak shift. With oral ayahuasca the effect is slower and weaker than IV DMT but the direction should agree (Riba 2002, Schenberg 2015, Valle 2016). Use IRASA or FOOOF to separate periodic vs aperiodic changes; peak-frequency shift from alpha to theta would confound fixed-band alpha.
- **Avalanches**: lower broadband (fractal) power and alpha loss change amplitude distributions; with a fixed SD threshold (e.g. 3 SD z-scored per channel) the event rate and avalanche sizes will change partly for spectral reasons. Check with phase-randomised surrogates.
- Highlights the "more entropy = closer to criticality" leap: the paper asserts it, but evidence is only LZ.

## Key equations / definitions
- LZs = c(binarised signal) / c(shuffled binarised signal), binarisation threshold = mean of |analytic signal|.
- IRASA: resample signal by non-integer factors h and 1/h; median of geometric means of resampled spectra estimates the fractal part; oscillatory = total - fractal.

## Related papers cited that we should know
- Schartner et al. 2017 - LZ increase with LSD, psilocybin, ketamine (MEG) [ref 12].
- Muthukumaraswamy et al. 2013 - psilocybin MEG broadband decrease [7]; Carhart-Harris et al. 2016 - LSD MEG [8].
- Riba et al. 2004 - ayahuasca LORETA [9].
- Wen & Liu 2016 - IRASA [16].
- Valle et al. 2016 - ketanserin blocks ayahuasca alpha decrease [39]; Kometer et al. 2013 - same for psilocybin [38].
- Carhart-Harris et al. 2014; Carhart-Harris 2018 - entropic brain [13, 14].
- Muthukumaraswamy & Liley 2018 - 1/f under psychedelics [23].
