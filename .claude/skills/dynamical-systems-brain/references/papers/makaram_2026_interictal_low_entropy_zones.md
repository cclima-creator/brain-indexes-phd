# Targeting interictal low-entropy zones during epilepsy surgery predicts successful outcomes in pediatric drug-resistant epilepsy
- Authors: Navaneethakrishna Makaram, Matthew Pesce, Melissa Tsuboyama, Jeffrey Bolton, Joseph Harmon, Christos Papadelis, Scellig Stone, Phillip Pearl, Alexander Rotenberg, Ellen P. Grant, Eleonora Tamilia. Epilepsia 2026;67:33-48 (accepted 31 Aug 2025). DOI 10.1111/epi.18636
- Drive: https://drive.google.com/file/d/1Cg4X8X1yZ5nZ17OBsOm2WpWt4ItVnGf7/view
- Type: empirical (method + clinical validation)
- Read: full main text, tables, figure captions; supplementary tables/figures (S1, S2, Fig. S1) not in the file.

## Question
Is interictal "low-entropy" iEEG activity (low Shannon entropy of the amplitude distribution), even in spike-free epochs, a marker of the epileptogenic zone, does its resection predict seizure freedom in children, and is it stable over time?

## Data and methods
- Cohort 1 (outcome): 59 children with drug-resistant focal epilepsy, Boston Children's Hospital 2011-2022, ECoG and/or SEEG, fs >= 2000 Hz, >= 12 months follow-up; median age 12.5 y; 35 Engel I, 7 Engel II, 17 Engel III-IV. One 5-min sleep segment on the first night (> 2 h from seizures/stimulation); median 4.85 min and 115 channels per patient (7055 channels total). Engel II excluded from classification (N = 51).
- Cohort 2 (stability): 16 children (2024), 3 h continuous interictal sleep (135-180 min), no outcome yet; SOZ used.
- Preprocessing: bipolar montage, 60 Hz notch + harmonics, FIR band-pass: delta 1-4, "spike" 4-35, gamma 35-80, ripple 80-250, fast ripple 250-500, broadband 1-500 Hz. White-matter and artifact channels excluded. 3-s non-overlapping epochs; epochs without spikes labelled "non-epileptiform" by two epileptologists.
- Entropy: normalised Shannon entropy of the amplitude histogram per epoch, H = -(1/ln N) sum p_i ln p_i, number of bins N by the Rice rule (2 n^(1/3)), bins spanning the epoch's amplitude range (so absolute amplitude does not matter); averaged over epochs. Robustness: 6-s epochs gave highly correlated values (delta R = 0.92).
- Low-entropy zone: fit an extreme value distribution (EVD) to each patient's channel entropies; threshold to the left of the EVD peak, varied 0.1-1 (step 0.01); optimal threshold chosen by 3-fold cross-validation maximising Matthews correlation coefficient (MCC) of resection-overlap-based ROC (Youden point). Resected contact = within 7 mm of resection.
- Comparators: automated spike and HFO detectors; spikes-on-ripple and fast-ripple zones (high-rate channels, EVD thresholds). AUPRC compared by bootstrap (1000).
- Stats: Wilcoxon signed-rank (SOZ vs non-SOZ), rank-sum, Spearman with Engel class, Fisher exact on confusion matrices; stability via Spearman between 5-min and 3-h maps (test R > 0.8), SOZ ratio.

## Main results
- Entropy lower inside SOZ in all bands (broadband p = 0.04, z = -2.1; delta z = -2.8; spike z = -5.8; gamma z = -6.4; ripple z = -6.0; fast ripple z = -4.9); in spike-free epochs too (except broadband and delta). No difference lesional vs non-lesional.
- Resection overlap of the broadband low-entropy zone correlated with Engel class R = -0.54 (spike-free: -0.52). Outcome prediction (Engel I vs III-IV, N = 51): broadband F1 = 87%, MCC = 61%, AUPRC = 0.86, PPV/NPV 88/72%; spike-free broadband F1 = 89%, MCC = 64% (N = 44). Optimal broadband EVD threshold 0.89. >2-year outcome (N = 44): F1 = 81%, MCC = 45%.
- Spikes-on-ripple F1 = 82% (R = -0.45), fast ripples F1 = 80% (R = -0.30, AUPRC = 0.73); AUPRC lower than entropy (p < 0.0001).
- SOZ resection overlap itself did not differ between outcome groups (p = 0.15).
- Stability: 5-min maps correlate with 3-h maps R > 0.8 (p < 0.0001); spikes-on-ripple and FR rates only mean R = 0.56; SOZ ratio unchanged (p = 0.45); SD of mean entropy plateaus after ~5 min.

## Claims about criticality / dynamics and the evidence behind them
- Claim: low entropy reflects "abnormally repetitive", "rigid", hypersynchronous activity of epileptogenic tissue. Caveat: Shannon entropy of the amplitude histogram has no temporal order; it measures the shape of the amplitude distribution, not repetitiveness or predictability. With bins spanning the min-max range, a signal with heavy tails (rare large deflections, e.g. sharp transients, HFO bursts) puts most samples in a few central bins and gets low entropy; a Gaussian gives a fixed intermediate value; a uniform/bimodal signal gets high entropy. So "low entropy" here is largely "high kurtosis / outlier-dominated amplitude distribution". The authors do not compare with kurtosis or line-length.
- No dynamical-systems or criticality claims beyond the "healthy = high complexity" framing.

## Limitations and criticisms
- Authors: retrospective single centre; no independent validation dataset; ASM and anatomical effects not controlled; automated vs visual HFO detection; 3-s epochs short for delta.
- Own: (1) the threshold is selected inside cross-validation but then "applied uniformly to all data", and the reported confusion matrices appear to use that globally chosen threshold, so performance is likely optimistic; (2) small poor-outcome group (17); (3) the measure is sensitive to min-max binning (single outliers change bin width), to bipolar montage and to filtering; (4) the "spike-free" control removes visible spikes but not sub-threshold sharp transients that still create heavy tails; (5) no baseline comparison with simple amplitude statistics (kurtosis, variance) or spectral features; (6) no sleep-stage control beyond a descriptive check.

## Relevance to this project
- Axis: Chaos/complexity (entropy indices). Our `compute_renyi_entropy` (`edge_of_chaos/chaos_indexes.py`, Renyi alpha = 2 of the amplitude distribution with `bins=16` via neurokit2) is the same family as this paper's measure. Lesson: amplitude-distribution entropy is a distribution-shape (tail) index, not a temporal-complexity index; interpret it alongside kurtosis, and alongside LZC / MSE which do use temporal order.
- Photosensitive dataset: a PPR or high-amplitude photic driving produces sharp, large-amplitude waves; with min-max binning these would lower amplitude-distribution entropy (heavy tails) or raise it (sustained large oscillation spreading values more uniformly). The direction is therefore waveform-dependent; check with kurtosis and with simulated signals before interpreting PS vs NPS differences. Scalp constraints: ~19 channels, 5-ICA-component reconstruction (which can reduce sharp-transient tails if artifactual components were removed), much lower spatial specificity than iEEG; there is no "zone" mapping possible at the scalp, only regional (occipital vs rest) comparisons.
- Ayahuasca/psychedelics: under ayahuasca alpha suppression changes the amplitude distribution (less narrow-band, more Gaussian-like), which by itself shifts histogram entropy; compute on z-scored epochs with fixed bin rules and report next to LZC. Do not map "higher Shannon amplitude entropy" onto the entropic-brain hypothesis without this control.
- Copy: Rice-rule bin count and per-epoch normalised entropy (scale-free); stability check of a map from short vs long segments (useful to justify our epoch lengths); EVD thresholding as a data-driven channel-selection approach.

## Key equations / definitions
- H_norm = -(1/ln N) sum_i p_i ln p_i, N = 2 n^(1/3) (Rice rule), p_i from the amplitude histogram of a 3-s epoch.
- Low-entropy zone: channels with entropy below a fraction (0.1-1) of the EVD peak of the patient's entropy distribution.

## Related papers cited that we should know
- Sato et al. (ref 24): low interictal gamma entropy in SOZ of children with focal cortical dysplasia type II.
- Thomas et al. (ref 47): spike-gamma activity predicts outcome better than SOZ or ripples.
- Prior work on spikes-on-ripples and fast ripples as best interictal outcome predictors (refs 14, 38).
- A prior adult study of entropy gradients between neighbouring electrodes as markers of epileptic tissue (ref 26).
(Author names/years for numbered references were not extracted from the reference list.)
