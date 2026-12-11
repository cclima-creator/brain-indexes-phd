# Human brain effects of DMT assessed via EEG-fMRI
- Timmermann C, Roseman L, Haridas S, Rosas FE, Luan L, Kettner H, Martell J, Erritzoe D, Tagliazucchi E, Pallavicini C, Girn M, Alamia A, Leech R, Nutt DJ, Carhart-Harris RL; 2023; PNAS 120(13): e2218949120; DOI 10.1073/pnas.2218949120; PMC10068756 (read via PubMed Central; no Drive copy)
- Type: empirical (simultaneous EEG-fMRI, placebo-controlled IV DMT)
- Read: full main text and Methods (some fMRI methods subsections skimmed: dual regression, GFC, gradients); SI Appendix not included

## Question
What does IV DMT do to fMRI network organisation (integrity, segregation, global functional connectivity, principal gradient) and EEG (spectra, LZ, travelling waves), and how do EEG and fMRI changes covary in time?

## Data and methods
- n = 20 psychedelic-experienced healthy volunteers (7 F); **single-blind, placebo-controlled, counterbalanced**, 2 visits 2 weeks apart. 20 mg DMT fumarate IV (30 s) vs saline, eyes closed with eye mask; 28-min scan, injection at end of minute 8. A second scan run with minute-by-minute verbal intensity ratings provided intensity time courses used as covariates.
- fMRI: 3T, TR 2 s; AFNI/FSL/ANTs pipeline; scrubbing FD 0.4; nuisance: motion, ventricles, draining veins, local WM; **no global signal regression in main analysis** (GSR in SI). fMRI analysed n = 16 (static); fewer for dynamic. Motion larger under DMT (P = 0.003); subsample checks.
- Measures: ICA + dual regression network integrity/segregation; GFC (Schaefer parcellation + 12 subcortical); sliding-window dynamic FC; diffusion-map principal gradient; correlation with PET 5-HT2A density map (Beliveau 2017); NeuroSynth.
- EEG: 31 MR-compatible channels, 5 kHz, FCz reference; gradient artefact by AAS (21-TR template), downsampled to 250 Hz, BCG by AAS, 1-45 Hz, 2-s epochs, visual rejection, ICA for residual BCG/gradient/eye. 2 excluded (artefact), 1 excluded for alpha peak at 7.5 Hz (fixed 8-13 Hz band). **IRASA** to isolate oscillatory power; bands delta 1-4, theta 4-8, alpha 8-13, beta 13-30, gamma 30-45 Hz. 8 min post minus 8 min pre baseline in each condition. **LZ76 on each 2-s epoch binarised at its mean** (LZs per channel; LZc = channel mean).
- Stats: cluster permutation (7500); dynamic correlations with intensity, Fisher z; time-resolved clusters with circular-shift permutations (preserve autocorrelation).
- Travelling waves: 5 midline electrodes (Oz, POz, Pz, Cz, FCz), 1-s windows, 2D FFT, forward vs backward power relative to electrode-shuffled surrogates (dB).
- EEG-fMRI: EEG band/LZ time courses filtered 0.01-0.08 Hz, convolved with HRF and 6-s Gaussian, linear mixed-effects vs GFC (n = 12).

## Main results
- fMRI: decreased within-network integrity in 5/7 networks (not salience, limbic); decreased between-network segregation, especially frontoparietal/DMN/salience; increased GFC in DMN, FP, salience ("transmodal association pole", TOP); whole-brain GFC up (t(15) = 3.11, P = 0.007). GFC increases largest ~1-6 min post injection. **Principal gradient compressed** (TOP scores toward zero, unimodal scores up). Intensity-related GFC map correlated with 5-HT2A density map.
- EEG (static): widespread **alpha decrease** (P < 0.01), **delta increase** (P < 0.05), **gamma increase** (P < 0.01), **LZ increase** (P < 0.01). Dynamic: intensity correlates + with delta and LZ, - with alpha and posterior beta. Alpha decrease ~0-8 min, LZ increase ~2-14 min, delta increase only ~0-4 min.
- Travelling waves: backward (top-down) waves reduced, forward (bottom-up) increased.
- LZc correlated with "How rich was your conscious experience" (r = 0.7, P = 0.008).
- EEG-fMRI: frontal delta + with widespread GFC; parietal alpha decrease with GFC increase in TOP and limbic; occipital gamma + with FP/limbic GFC; LZ + with TOP/limbic GFC. These relations appear only with within-subject mixed models, not with between-subject averages.

## Claims about criticality / dynamics and the evidence behind them
- Claims: psychedelics act on the high-level (TOP) cortex where 5-HT2A is densest, collapsing the cortical hierarchy; consistent with the entropic brain/REBUS; LZ-richness correlation is a "direct test" supporting the entropic brain hypothesis. No criticality measure computed.
- Authors discuss arousal: alpha decrease, DMN disintegration, LZ increase are also arousal signatures; they argue magnitude and delta increase exceed arousal, and drowsiness ratings did not explain effects (SI).

## Limitations and criticisms
- Authors: single blind, motion larger under DMT, few correlations with specific subjective effects, no active control, GSR discrepancies with other groups' GFC results.
- Own: EEG inside scanner (BCG, gradient residues) with only 1-45 Hz analysed - gamma 30-45 Hz in-scanner is fragile; excluding one subject for a 7.5 Hz alpha peak shows fixed-band analysis is fragile under psychedelics (peak slowing); LZ binarised at mean of raw signal is very sensitive to spectral shape (alpha loss); correlation of LZ with richness at n ~ 15 is one statistic among many.

## Relevance to this project
- **Power axis**: same direction as Timmermann 2019 (alpha down, delta/theta up). Use individual alpha frequency or periodic fits instead of fixed 8-13 Hz; psychedelics can shift the peak below 8 Hz.
- **Chaos axis (LZ)**: shows the epoch-wise mean-binarisation LZ variant. Our `compute_lempel_ziv_complexity` uses median binarisation; either way, include a surrogate-normalised version.
- **Synchrony axis**: travelling-wave forward/backward on midline electrodes is computable with our montage if Oz/Pz/Cz/Fz exist (2D FFT, shuffled-electrode surrogate) - a cheap test of the REBUS "reduced top-down" prediction on scalp EEG, but sensitive to volume conduction and the 5-component reconstruction (which constrains spatial patterns).
- Baseline subtraction (post minus pre within each session) before drug vs placebo comparison is the same logic as our PRE/DURING design - copy.

## Key equations / definitions
- GFC = mean correlation of a region with all others.
- Travelling-wave power (dB) = 10 log10(max quadrant of 2D FFT / mean of electrode-shuffled surrogate maxima).

## Related papers cited that we should know
- Timmermann et al. 2019 - IV DMT EEG (ref 32).
- Alamia et al. 2020 - DMT alters cortical travelling waves (40).
- Pallavicini et al. 2021 - inhaled DMT EEG in natural settings (39).
- Tagliazucchi et al. 2016 - LSD increases global FC (25).
- Girn et al. 2022 - psychedelics compress principal gradient (27).
- Margulies et al. 2016 - principal gradient (36).
- Beliveau et al. 2017 - PET 5-HT2A atlas (38).
- Carhart-Harris & Friston 2019 (REBUS); Carhart-Harris 2018 (entropic brain revisited) (41, 47).
- Frohlich et al. 2021 - delta not exclusively a marker of reduced consciousness (48).
