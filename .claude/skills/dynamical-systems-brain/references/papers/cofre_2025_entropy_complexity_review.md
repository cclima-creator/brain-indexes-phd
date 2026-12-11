# Entropy and Complexity Tools Across Scales in Neuroscience: A Review
- Cofré R, Destexhe A, 2025, Entropy 27(2): 115. DOI: 10.3390/e27020115
- Drive: https://drive.google.com/file/d/1qt1GV6SHhK3Y4HMe1-pia3ITk_Em0qpm/view
- Type: review
- Read: full (text, Table 1, figure captions, reference list)

## Question
Which entropy and complexity measures are used in neuroscience, on which signals and scales, and what are their strengths and limits? The review explicitly does not go into the methods of individual studies.

## Data and methods
- Signal types: discrete (spikes, spike trains, rasters, symbolic state sequences, binarized BOLD above 1 SD), continuous (intracellular, LFP, ECoG, EEG, MEG), imaging (calcium, VSDI, fUS, BOLD, fNIRS, DTI, PET), and models (mean-field, connectome-based).
- Entropies: Shannon (and maximum-entropy models: pairwise, triplet, time-dependent; fMRI energy landscapes; wake vs anaesthesia), sample entropy SE(m, r, N) = -ln(A/B), multiscale entropy (coarse-graining by non-overlapping means), weighted permutation entropy, (epsilon, tau)-entropy (Gaspard & Wang), transfer entropy, entropy production for Markov chains.
- Complexity: Lempel-Ziv (C = number of phrases / N), algorithmic (Kolmogorov) complexity, PCI (perturbation, binarize spatiotemporal response, LZ compression, normalize), Tononi-Sporns-Edelman neural complexity, total correlation, dual total correlation, O-information.

## Main results (review statements, no new data)
- Table 1: entropy = unpredictability, maximal for random systems; complexity = mixture of order and disorder, maximal at intermediate structure. High entropy is associated with seizures and psychedelics, low entropy with anaesthesia and deep sleep (as stated in the table).
- Entropy production used to distinguish levels of consciousness (Gilson et al. 2023, de la Fuente et al. 2023) and cognitive tasks (Lynn et al. 2021).
- LZ: binned spikes, propofol in rats, sleep vs wake EEG (Höhn et al. 2024, together with spectral slope), psychedelic MEG with external stimulation (Mediano et al. 2024).
- (epsilon, tau)-entropy plateaus for low-dimensional deterministic dynamics and can help separate chaos from noise "under certain conditions" (Cencini et al. 2000); El Boustani & Destexhe 2010 used it to reconcile apparent low-dimensional EEG chaos with stochastic single neurons.
- Challenges (Section 4): noise inflates entropy; filtering and detrending change results (Valencia et al. 2008, filters and DFA); parameter choice (m, r, scales, number of symbols) is arbitrary; interpretation depends on scale and context (entropy up in epilepsy and in psychedelics); non-stationarity; poor comparability across modalities and pipelines; short-data bias; multiple comparisons.

## Claims about criticality / dynamics and the evidence behind them
- Claims that complexity reflects a balance between order and disorder, and cites the entropic brain hypothesis (Carhart-Harris 2014, 2018) for psychedelics. Evidence is cited, not evaluated. Criticality appears only via Beggs & Timme 2012 as a caution on interpretation.

## Limitations and criticisms
- Authors: listed above (Section 4).
- Own: descriptive, no quantitative comparison of measures, no guidance on which measure is redundant with which, and no discussion of spectral confounds (e.g., that LZ and MSE track spectral slope or alpha power on EEG). The LZ normalization given (phrases/N) differs from the common C log2(N)/N used in our code. The entropy-production formula is the Markov version; the review does not discuss finite-sample bias of entropy-production estimates. Some statements (e.g., seizures as "high entropy") conflict with Lau et al. 2022 and Fulcher et al. 2013 (seizures lower entropy in EEG).

## Relevance to this project
- Axis: Chaos. Covers 4 of our 6 measures: LZ (`compute_lempel_ziv_complexity`), MSE (`compute_multiscale_entropy`), entropy production (`compute_entropy_production`, our implementation follows Lynn et al. 2021 with k-means states, which this review cites), and the general entropy family (Renyi is not discussed; Katz FD and DFA are not discussed except via Valencia et al. 2008 on filters and DFA).
- Redundancy (own assessment): LZ and MSE (scale 1) are both regularity statistics on the same signal and are expected to be strongly correlated; entropy production is conceptually distinct (time irreversibility, multichannel). Report which pairs correlate in our data.
- Pitfall list to check in the code: (1) filters before DFA/LZ (our broadband 1-45 Hz Butterworth, 1 s edge trim); (2) report m, r, scales, symbolization; (3) entropy production must be compared at equal n_states, lag and data length between groups (already stated in the docstring); (4) non-stationarity under IPS: complexity per stimulation frequency block, not over concatenated blocks.
- Ayahuasca: the review supports expecting LZ increase under psychedelics but warns that "more entropy" is not automatically "more complexity"; pair LZ with a surrogate-normalized version.
- EEG constraints: 19 channels after 5-ICA reconstruction limit any multichannel measure (O-information, TC, neural complexity, entropy production): the data are effectively at most 5-dimensional, so multichannel entropies saturate or reflect the mixing matrix.

## Key equations / definitions
- SE(m, r, N) = -ln(A/B); MSE coarse-graining y_j(tau) = (1/tau) sum_{i=(j-1)tau+1}^{j tau} x_i.
- Entropy production (Markov): Phi = 1/2 sum_ij (p_i P_ij - p_j P_ji) ln(p_i P_ij / (p_j P_ji)).
- Transfer entropy T_{X->Y} = sum p(y_{t+1}, y_t, x_t) log[p(y_{t+1}|y_t, x_t) / p(y_{t+1}|y_t)].
- O-information Omega = (n - 2) H(X) - sum_i H(X_i | X_{<i}) as printed (>0 redundancy, <0 synergy).

## Related papers cited that we should know
- Lynn et al. 2021 (PNAS): broken detailed balance and entropy production in human brain (basis of our entropy production).
- Gilson, Tagliazucchi & Cofré 2023 (Phys Rev E): entropy production of multivariate OU processes and consciousness.
- de la Fuente et al. 2023 (Cereb Cortex): temporal irreversibility as signature of consciousness.
- Courtiol et al. 2016 (J Neurosci Methods): MSE guidelines for brain signals.
- Höhn et al. 2024 (eNeuro): spectral slope and LZ as markers of sleep/wake.
- Mediano et al. 2024 (ACS Chem Neurosci): external stimulation and psychedelic neurodynamics (LZ).
- Cencini et al. 2000 (Phys Rev E): chaos or noise, difficulties of a distinction.
- El Boustani & Destexhe 2010 (Int J Bifurc Chaos): low-dimensional EEG chaos vs stochastic neurons.
- Valencia et al. 2008 (J Neurosci Methods): filters bias DFA of EEG.
- Casali et al. 2013 (Sci Transl Med): PCI.
- Carhart-Harris et al. 2014; Carhart-Harris 2018: entropic brain.
