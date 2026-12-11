# Entropy Measures of Electroencephalograms towards the Diagnosis of Psychogenic Non-Epileptic Seizures

- Hinchliffe C, Yogarajah M, Elkommos S, Tang H, Abasolo D. 2022. Entropy 24:1348. DOI 10.3390/e24101348. Drive: https://drive.google.com/file/d/1qxzVHaNLdiN96wBC2XBKqBfIt2yaIURz/view
- Type: empirical (clinical EEG + machine-learning classification)
- Read: full (main text; supplementary tables S1-S4 not available)

## Question
Can single-channel entropy features of interictal/preictal scalp EEG (plus ECG), computed per frequency band, separate patients with psychogenic non-epileptic seizures (PNES) from patients with epilepsy, and which entropy measure, band and classifier work best?

## Data and methods
- Cohort: 48 PNES (17-59 y, mean 34.76 +/- 10.55, 14 M / 34 F) vs 29 epilepsy (19-79 y, mean 38.95 +/- 13.93, 18 M / 11 F); retrospective video-EEG, St George's Hospital London, 2016-2019. Recordings are a mix of interictal and preictal awake resting segments (authors cannot separate them).
- Montage: 10-20 system, Cz-Pz reference; 20 EEG channels (Fp1, F7, T3, T5, O1, F3, C3, P3, Fz, Cz, Fp2, F8, T4, T6, O2, F4, C4, P4, Fpz, Pz) + 1 ECG = 21 inputs.
- Sampling: 256/512/1024 Hz, all downsampled to 256 Hz. EEG FIR band-pass 0.5-40 Hz; ECG Bessel 0.25-40 Hz.
- Epoching: 10-s epochs (N = 2560 samples); AutoReject artefact rejection; 10,452 epochs in total.
- Bands: broad (0.5-40), delta 0.5-4, theta 4-8, alpha 8-13, beta 13-30, gamma 30-40 Hz; plus "all" = five narrow bands (+ broad) concatenated as features.
- Features (one value per channel per epoch per band; 21 per band): approximate entropy and sample entropy (EntropyHub; m in {1,2}, r in {0.1, 0.15, 0.2, 0.25} x SD chosen by grid search on a 10-patient/class subset with SVM 5-fold: ApEn m=2, r=0.2 SD; SampEn m=1, r=0.15 SD), spectral entropy and SVD entropy (MNE-features), Renyi entropy alpha = 2 (DIT package; discretisation of the continuous signal into states is not described), wavelet entropy (Morlet).
- Classifiers: SVM (RBF), kNN (k grid 2-20), random forest, gradient boosting (scikit-learn). 10-fold cross-validation at the epoch level; SMOTE oversampling of the epilepsy class in training; PCA keeping 95% variance. Metrics: balanced accuracy, precision, recall (PNES = positive class). Band importance by a multi-feature permutation importance.
- Control analysis: age- and sex-matched subset of 50 subjects (11 F / 14 M per class).

## Main results
- Renyi entropy was the best measure (mean balanced accuracy 82.48 +/- 4.20% over bands/classifiers); wavelet entropy the worst (53.24 +/- 3.18%, near chance). SampEn, ApEn, SVD, spectral: means about 65-69%.
- Best single result in Table 1: Renyi + kNN, "all" bands = 94.68% balanced accuracy (precision 96.12%, recall 95.19%). Renyi stayed high in theta-gamma single bands (kNN 87.7-89.4%), while other measures dropped strongly in gamma.
- Leave-one-band-out (Renyi + kNN): excluding broad gave 95.03% (headline number), excluding delta 94.93%; excluding theta/alpha/beta/gamma lowered accuracy to ~94.0%. Permutation importance: broad 0.052, delta 0.062, theta 0.111, alpha 0.132, beta 0.128, gamma 0.114.
- Combining bands helped SVM and kNN most (SVM +10.86% for Renyi); RF changed little; GBM usually worst.
- Matched subset: 95.40% balanced accuracy, precision 97.10%, recall 93.33%.

## Claims about criticality / dynamics and the evidence behind them
- No criticality or dynamical-systems claim. The authors argue that "temporal complexity" (time-domain entropy) carries more diagnostic information than frequency-domain entropy, based only on classifier accuracies. Entropies are used as black-box features, not interpreted as a regime of the dynamics.

## Limitations and criticisms
- Data leakage (acknowledged): epochs of the same subject appear in both training and test folds, so the classifier can learn subject identity (montage, impedance, skull, individual alpha) rather than diagnosis. With 77 subjects and ~10,000 epochs, the ~95% figure is very likely inflated; subject-wise (grouped) CV is required. The matched-subset control repeats the same leakage, so it does not address it.
- Renyi alpha=2 on amplitude states is essentially a function of the amplitude distribution (collision entropy), i.e. it is sensitive to variance/shape of the amplitude histogram, not to temporal order; calling it "temporal complexity" is not supported. Binning is not reported, so the result cannot be reproduced exactly.
- kNN performing best on epoch-level features is a classic signature of near-duplicate neighbours from the same subject.
- Mixed interictal and preictal data; drug status (antiseizure medication in the epilepsy group) not controlled; sex imbalance (handled only partially).
- Cz-Pz reference removes/distorts central-parietal signal; no volume-conduction handling; ECG is included in every band, so cardiac differences may contribute.
- No statistical comparison of entropy values between groups, no effect sizes, no external test set.

## Relevance to this project
- Axis: Chaos/complexity (entropy indices). Closest repo function: `edge_of_chaos/chaos_indexes.py` -> `compute_renyi_entropy` (alpha=2, bins=16 via neurokit2) and the SampEn/multiscale entropy functions. Same scalp setup as ours (10-20, ~19-20 channels, 256 Hz-range, 10-s-like epochs).
- Copy: band-wise computation of entropy (theta-gamma carried information beyond broad band); reporting balanced accuracy for unbalanced groups; grid-searching r for SampEn only on a held-out subset.
- Check: our Renyi entropy is also an amplitude-histogram measure; it should be reported together with variance/kurtosis (or computed on z-scored data, with a fixed number of bins) so that "entropy" differences are not just amplitude/scale differences. After 5-ICA-component reconstruction the amplitude distribution is altered, so Renyi values are only comparable within the same pipeline.
- Avoid: epoch-level CV. Any classification across participants (PS vs NPS, ayahuasca vs placebo) must use subject-grouped CV (`sklearn.model_selection.GroupKFold` / `LeaveOneGroupOut`, groups = subject ID), and for the within-subject ayahuasca/placebo design, leave-one-subject-out with both sessions of a subject in the same fold.
- Ayahuasca/psychedelics: increases in "entropy" reported under psychedelics are often driven by broadband power/alpha loss; this paper shows how strongly a histogram-based Renyi entropy separates groups, which is a warning that it will also track spectral power changes. Pair it with order-based measures (LZc, permutation entropy, MSE) and with surrogates (phase-randomised) to show the effect is not spectrum/amplitude alone.
- Photosensitive: band-resolved entropy (beta/gamma kept information) is a cheap index to compare PS vs NPS during IPS, but with small n the leakage issue is even more severe; report group statistics per subject rather than epoch-level classifier accuracy.

## Key equations / definitions
- Renyi entropy of order alpha (alpha >= 0, alpha != 1): REn(alpha) = 1/(1 - alpha) * log2( sum_i p_i^alpha ), p_i = probability of discrete state i; alpha = 2 gives collision entropy -log2 sum p_i^2.
- Sample entropy: -ln(A/B), A and B = numbers of template matches of length m+1 and m within tolerance r (self-matches excluded); ApEn analogous with self-matches.
- Wavelet entropy: Shannon entropy of the relative energy across wavelet levels within a time window.
- Balanced accuracy = (TPR + TNR)/2.

## Related papers cited that we should know
- Ahmadi et al. 2018 and 2020: Renyi and spectral entropy features for PNES vs epilepsy classification (Renyi among best features).
- Gasparini et al.; Lo Giudice et al.: no group differences in Shannon/permutation entropy between PNES and controls/epilepsy (statistical tests rather than classifiers).
- Pyrzowski et al.: entropy of zero-crossing histograms in PNES.
- Richman and Moorman 2000 (sample entropy); Pincus 1991 (approximate entropy); Rosso et al. (wavelet entropy).
- EntropyHub, MNE-features, DIT toolboxes.
