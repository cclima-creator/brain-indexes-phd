# Highly comparative time-series analysis: the empirical structure of time series and their methods
- Fulcher BD, Little MA, Jones NS, 2013, J R Soc Interface 10: 20130048. DOI: 10.1098/rsif.2013.0048
- Drive: https://drive.google.com/file/d/1VLbi9MAuwwgcGEhc3no2OTmiBXxRYOur/view (file name "quantify_compare_time_serie_2")
- Type: method
- Read: full main text (12 pages). The electronic supplementary material (operation list, §S1-S5, details of the EEG case study) was not in the file.

## Question
Do the thousands of time-series methods developed in separate fields (physics, economics, medicine, signal processing) measure different things, or are many of them redundant? Can a large library of methods be used to organize time series and to pick useful methods for classification/regression automatically?

## Data and methods
- Library of 38,190 univariate time series (>20,000 real-world: meteorology, ECG, EEG, RR intervals, speech, music, astrophysics, finance; >10,000 synthetic: chaotic maps, flows, correlated noise, stochastic processes).
- Library of 9,613 "operations" (each maps a time series to one real number): distribution statistics, autocorrelation and power spectrum, stationarity (StatAv, sliding windows, unit-root tests), information theory (auto-mutual information, ApEn, SampEn, Lempel-Ziv), nonlinear time-series analysis (correlation dimension, Lyapunov estimates, surrogate tests), model fits (ARMA, GARCH, Gaussian process, state space), wavelets, visibility-graph network measures. Many are the same method at different parameters; about 1,000 conceptually distinct operations.
- Data matrix D_ij = F_j(x_i). Each operation's outputs normalized with an outlier-robust sigmoid. Time series compared by Euclidean distance between feature vectors; operations compared by correlation-based or normalized-mutual-information distances across time series. "Special values" (method not applicable) treated as missing.
- Operation structure: controlled set of 875 diverse time series; 8,651 operations with <20% special values; k-medoids clustering. Quality of a reduced set measured by residual variance 1 - R^2 between inter-series distances in reduced vs full space.
- Time-series structure: 24,577 series (length >= 1,000 samples) represented by the 200-operation reduced set, complete-linkage clustering into 2,000 clusters.
- Classification: 10-fold cross-validated linear (threshold) classifiers per operation, forward feature selection for multi-feature classifiers; multiple-testing control described in supplement (§S1.3.6).

## Main results
- A reduced set of 200 operations reproduces the full 8,651-operation space with residual variance 0.05.
- Four coarse method clusters (k-medoids, k = 4): linear correlation (autocorrelation, spectra, ARMA), stationarity, information theory/entropy, nonlinear time-series analysis.
- Neighbourhood of ApEn(2,0.2) (Fig. 3b) contains SampEn, randomized SampEn, Lempel-Ziv complexity, Shannon entropy and auto-mutual information: these entropy/complexity measures behave similarly across 875 diverse series.
- Clusters of time series mostly group recordings of the same system, independent of length; a cluster grouped three different iterated maps with similar recurrence relationships.
- EEG (Bonn dataset, Andrzejak et al. 2001, 5 sets x 100 signals: A healthy eyes open, B healthy eyes closed, C and D interictal, E seizure): unsupervised 2-D PCA of all well-behaved operations separates seizure (E) clearly; A/B and C/D lie close. 172 operations individually classify A vs E at >95% 10-fold CV accuracy, 8 single operations exceed the 98.75% reported by a published SVM-on-wavelets classifier. Seizure EEG has lower entropy, lower correlation dimension, lower long-range scaling exponents, wider distributions.
- RR intervals (normal sinus rhythm vs congestive heart failure, 105 each, 800-19,900 samples): 60 operations >85% accuracy, falling into three groups (location; entropy/complexity and pNNx; linear-correlation methods). An economics variance-ratio test behaves like simple linear-model methods (not a new property); a new outlier-autocorrelation operation is distinct.
- Self-affine series (S(f) ~ f^-a, -1 <= a <= 3, 5,000 samples, 199 Fourier-filtering + 199 random-midpoint-displacement): DFA and wavelet scaling track a, but so do a local mean-forecaster residual autocorrelation, the AR(3) first coefficient and a Gaussian-process length scale, which are cheaper.
- Parkinsonian speech (127 vs 127 recordings): two-feature linear classifier, 14% CV misclassification.

## Claims about criticality / dynamics and the evidence behind them
- No criticality claim. The dynamical claim is methodological: many "complexity" measures from different literatures are empirically redundant, and a new method must be compared against the library before it is called new. Evidence: correlation structure of outputs across 875 series (Fig. 3) and on specific datasets (Fig. 5b).
- Scaling exponents (DFA) are reproduced by simple linear statistics (AR coefficient) on self-affine data: long-range scaling measures largely encode the shape of the power spectrum.

## Limitations and criticisms
- Authors: library incomplete and biased toward public repositories and easy-to-simulate models; methods needing expert hand-tuning are not represented; simple learners (linear classifiers, k-medoids) used on purpose.
- Own: redundancy is measured across a very heterogeneous set of series (maps, stock prices, rainfall). Two measures that are redundant across that set may still dissociate within a narrow class such as resting EEG epochs; redundancy must be re-checked on our own data. The Bonn EEG set is single-channel, segment-selected and easy (A vs E); it says little about subtle group differences such as PS vs NPS. Univariate only: no multichannel measures.

## Relevance to this project
- Axis: Chaos (`edge_of_chaos/chaos_indexes.py`), and the choice of indices for all axes.
- Mapping of our Chaos-axis measures to the hctsa families:
  - `compute_lempel_ziv_complexity` (LZ76, median binarization) -> information-theory/entropy cluster, same neighbourhood as ApEn/SampEn/Shannon entropy/AMI (Fig. 3b). Expected redundant with MSE at small scales.
  - `compute_multiscale_entropy` (SampEn m = 2, r = 0.15 SD, scales 1-20) -> same cluster at scale 1; coarse scales add low-frequency/autocorrelation information. hctsa selected "multiscale SampEn" as discriminative in other data (see fulcher_2017 note).
  - `compute_katz_fd` -> a waveform-length/roughness statistic; on band-limited EEG it mostly tracks high-frequency content, so expected to correlate with LZ and with the aperiodic slope (`compute_spectral_slope`). Not shown in this paper; to test.
  - `compute_renyi_entropy` (H2, 16 equal-width amplitude bins) -> distribution cluster (no temporal order). Not redundant with the temporal measures in principle, but on z-scored data it is mainly a function of kurtosis/outliers; equal-width bins over min-max make it sensitive to single extreme samples (e.g., residual artefacts, photoparoxysmal spikes).
  - `compute_dfa` (envelope, 1-10 s) -> long-range scaling cluster; the paper shows such exponents are reproduced by linear autocorrelation statistics, i.e., they summarize the spectrum of the envelope. On broadband signals DFA would be close to redundant with the spectral slope.
  - `compute_entropy_production` (k-means states, multichannel, lag 10 ms) -> not in the univariate hctsa library; measures time irreversibility, a property that linear Gaussian processes lack. Least redundant of the set, but most sensitive to n_states, lag and data length.
- What to copy: (1) before interpreting six Chaos indices as six findings, compute their pairwise correlation across subjects and epochs (as in Fig. 5b) and cluster them; report clusters, not single indices; (2) benchmark each index against simple baselines (variance, lag-1 autocorrelation, alpha power, spectral slope): if a "complexity" difference between PS and NPS disappears after regressing out the spectral slope or alpha power, it is a Power-axis effect; (3) use catch22 (Python `pycatch22`) as a cheap generic baseline feature set.
- EEG constraints: with ~19 channels after 5-ICA-component reconstruction, channels are strongly mixed; univariate measures per channel are not independent observations. Average per region or per component and treat channels as repeated measures.

## Key equations / definitions
- Data matrix D_ij = F_j(x_i); time-series distance = Euclidean distance of normalized feature vectors; operation distance = 1 - |R| or normalized MI across series.
- Residual variance = 1 - R^2 (R between distance sets in reduced vs full space).
- Self-affine series: S(f) proportional to f^-a.

## Related papers cited that we should know
- Peng et al. 1995 (Physica A): DFA.
- Richman & Moorman 2000: sample entropy.
- Pincus et al. 1991: approximate entropy.
- Andrzejak et al. 2001 (Phys Rev E): Bonn EEG set, nonlinear determinism depends on region and state.
- Freitas, Letellier & Aguirre 2009 (Phys Rev E): noise titration fails to separate coloured noise from chaos.
- Wang et al. 2012 (Data Min Knowl Disc): comparison of time-series representations and distances.
- Tenenbaum et al. 2000 (Science): Isomap, residual-variance measure.
