# hctsa: A Computational Framework for Automated Time-Series Phenotyping Using Massive Feature Extraction
- Fulcher BD, Jones NS, 2017, Cell Systems 5: 527-531 (+ STAR Methods e1-e3). DOI: 10.1016/j.cels.2017.10.001
- Drive: https://drive.google.com/file/d/1mpDaTbXcE5lJ2wUyhz5z2nE5ktrkq6Tx/view (file "HCTSA high comparative time serie"). Identical copy: https://drive.google.com/file/d/1niwWdnIG54qNhGYEWUtt7SmbZGztqahF/view ("quantify_compare_time_serie")
- Type: method (software tool paper)
- Read: full (main text, figures, STAR Methods). Supplemental code-file list not included.

## Question
How can researchers apply the highly comparative approach (Fulcher et al. 2013) to their own labelled time-series data to find interpretable features that distinguish groups (phenotypes)?

## Data and methods
- Software: MATLAB, v0.92, 7,749 features (refined from the >9,600 of 2013: robustness fixes, >100 new features, perfectly correlated features removed using 1,000 diverse series). github.com/benfulcher/hctsa; local or mySQL-distributed computation.
- Feature filtering: drop features that are constant or return special values on the dataset.
- Normalization (for PCA and classifiers only): scaled robust sigmoid, f~ = [1 + exp(-(f - median)/(1.35 IQR))]^-1. Single-feature analyses use raw values.
- Classification: linear SVM (fitcecoc), observations weighted by inverse class frequency; single features with linear discriminant; balanced accuracy, 10-fold CV.
- Feature significance: permutation test, 50 label permutations pooled across features (e.g., 7,000 x 50 = 350,000 null samples), Benjamini-Hochberg FDR.
- Functions: TS_classify, TS_TopFeatures, TS_plot_pca, TS_SingleFeature.
- Data: C. elegans movement speed, 226 series at 30.03 Hz (~15 min), 5 strains (CB4856 29, N2 100 of 1,200, dpy-20 34, unc-9 20, unc-38 43). Drosophila movement speed resampled to 0.1 Hz (max speed in 10 s windows), 12 h segments: day 574 / night 574, male 554 / female 594.
- Compute time on 16 cores: 48 s per Drosophila series (4,320 samples); 11.14 min per C. elegans series (~26,196 samples).

## Main results
- C. elegans: 6,504 well-behaved features; 5-class balanced accuracy 80% (chance 20%); 4,499 features individually significant (q < 0.05). Top 40 span AR/state-space fits, DFA, local mean forecasting, multiscale SampEn, wavelets, forming correlated groups. SampEn(2, 0.15) at scale 3 (100 ms bins) separates unc-9 (highest) and unc-38, which have similar mean speed.
- Drosophila: day vs night 98%, sex 96%, four combined classes 95%. Females: higher spectral flatness, less autocorrelation, shorter intervals between extreme events; night: more stationary-bursty dynamics. SD of successive differences of the z-scored series is a simple discriminative feature. Unsupervised PCA in the full feature space separates the four groups.

## Claims about criticality / dynamics and the evidence behind them
- No criticality claim. Claim: data-driven selection over thousands of features finds interpretable phenotypes that manual choice would miss; evidence is CV accuracy and permutation-controlled feature significance.

## Limitations and criticisms
- Authors: none stated beyond feature-set incompleteness (living library). Authors declare they founded Engine Analytics Pty Ltd.
- Own: with ~7,700 features and few subjects, even FDR-controlled single-feature tests can return many correlated "hits" that are one effect seen many times; CV must be done at the subject level (not epoch level) for EEG. MATLAB-only and slow (minutes per long series): for 19 channels x many epochs x subjects the full set is heavy; catch22 is the practical reduced version (Lubba et al. 2019, cited in the author's summary note, not in this paper).

## Relevance to this project
- Axis: Chaos (and a cross-axis sanity check). Use the hctsa workflow as a template for PS vs NPS and ayahuasca vs placebo: compute features per subject (averaged over epochs/regions), test with label permutations at subject level, FDR, then inspect the correlation structure of the top features to see whether our Chaos indices (LZ, Katz FD, Renyi, MSE, entropy production, DFA in `edge_of_chaos/chaos_indexes.py`) fall into one group (redundant) or several.
- Interesting parallel: SampEn(2, 0.15) is exactly our MSE setting (`MSE_DIMENSION = 2`, `MSE_TOLERANCE = 0.15` in `edge_of_chaos/config_chaos.py`).
- Copy the robust-sigmoid normalization when building the 4-axis participant space, since indices have heavy-tailed distributions.
- EEG constraints: hctsa is univariate; it cannot see cross-channel structure (Synchrony axis, entropy production). Volume conduction makes per-channel features redundant, so use regions or ICA components as units.

## Key equations / definitions
- Robust sigmoid: f~ = 1 / (1 + exp(-(f - m_f) / (1.35 r_f))), m_f median, r_f IQR.
- Balanced accuracy C_bal = (1/m) sum_i t_i / c_i.

## Related papers cited that we should know
- Fulcher, Little & Jones 2013 (J R Soc Interface): the highly comparative approach (see note).
- Fulcher & Jones 2014 (IEEE TKDE): feature-based time-series classification.
- Costa, Goldberger & Peng 2005 (Phys Rev E): multiscale entropy of biological signals.
- Brown et al. 2013 (PNAS), Yemini et al. 2013 (Nat Methods): C. elegans behavioural datasets.
