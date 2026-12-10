# EEG Analysis in Structural Focal Epilepsy Using the Methods of Nonlinear Dynamics (Lyapunov Exponents, Lempel-Ziv Complexity, and Multiscale Entropy)
- Yakovleva TV, Kutepov IE, Karas AY, Yakovlev NM, Dobriyan VV, Papkova IV, Zhigalov MV, Saltykova OA, Krysko AV, Yaroshenko TY, Erofeev NP, Krysko VA. 2020. The Scientific World Journal 2020:8407872. DOI: 10.1155/2020/8407872. Drive: https://drive.google.com/file/d/13dYRQZ_vu3t4pFNtCswkYJD4rCqkVMiQ/view
- Type: empirical case study + method comparison
- Read: full (equations partly garbled by extraction; figure values only via text and tables)

## Question
Can Lyapunov exponents (three estimators), multiscale entropy (MSE) and Lempel-Ziv complexity (LZC) of interictal scalp EEG track the clinical course and lesion location of one patient with structural focal epilepsy over six years?

## Data and methods
- n = 1: man born 1996, focal structural epilepsy (left mesial temporal sclerosis + left temporal focal cortical dysplasia), focal seizures with impaired awareness and focal-to-bilateral tonic-clonic seizures; drug history over years; seizure frequency per year (Fig. 1).
- EEG yearly, 2014-2019, interictal, 21 channels (10-20 incl. A1, A2), 250 Hz; fragments containing "sharp wave" patterns, ~10 s each (~2500 samples); artefacts cleaned by a neurophysiologist. Number of fragments per year not stated.
- Largest Lyapunov exponent (Le1) per channel by Wolf (1985), Rosenstein (1993) and Sano-Sawada (1985; full spectrum Le1-Le7). Delay by mutual information, embedding by false nearest neighbours (values not reported).
- Validation on logistic map (R = 4): Wolf 0.997, Rosenstein 0.691, Sano-Sawada 0.693 (true ln 2 = 0.693); Rössler (a = b = 0.2, c = 5.7): Wolf 0.059, Rosenstein 0.073, Sano-Sawada spectrum 0.100, -0.014, -0.723; Hénon (a = 1.4, b = 0.3): Wolf 0.388, Rosenstein 0.414, Sano-Sawada 0.427, -1.572.
- MSE (coarse-graining by non-overlapping averages, sample entropy) with scales 2-5; chosen m = 20, r = 0.4, scale d = 3. LZC: binarized around the mean, Kaspar-Schuster algorithm, normalized.
- Topographic maps by spherical-spline interpolation. No statistics, no surrogates.

## Main results
- Rosenstein Le1 across channels ranged 0.05-0.6; local minimum at F7, the channel showing sharp waves; Wolf values tiny (-0.001 to 0.003), Le1 = 0 at T3 in 2018, interpreted as "harmonic" signal consistent with left temporal lesion.
- Channel-averaged Le1 tends toward zero from 2014 to 2019, with local minima in 2015 and 2017; interpreted as worsening ("harmonization"). Sano-Sawada: Le1 small positive, Le2-Le7 negative; averaged spectrum tends to zero over years.
- LZC local maxima in 2015 and 2018 and minimum in 2017; MSE local minima in 2016 and 2018 and maximum in 2017, said to match clinical course (2017 remission of tonic-clonic seizures).
- Conclusion: Rosenstein best for localization; Sano-Sawada for overall trend; MSE/LZC for year-to-year comparison; abnormalities in T3/T4 consistent with MRI.

## Claims about criticality / dynamics and the evidence behind them
- Claim: EEG is a chaotic time series; Lyapunov values approaching zero mean "harmonization" and clinical deterioration. Evidence: one patient, one fragment set per year, visual correlation with seizure frequency; no test that positive Le1 reflects determinism rather than noise.

## Limitations and criticisms
- Stated by authors: essentially none beyond method choice.
- Own (substantial): n = 1 with no statistics, confidence intervals or surrogates; selected fragments containing sharp waves, so indices reflect the selected transient, not background state; 10 s at 250 Hz is far too short for reliable Lyapunov spectra in 7 dimensions or MSE with m = 20 (sample entropy with m = 20 on ~800 points after scale 3 is essentially undefined; standard is m = 2); Wolf estimator fails their own logistic-map check (0.997 vs 0.693). The text states that "a decrease in entropy and an increase in LZC characterize a decrease in randomness", which is internally inconsistent (higher LZC normally means more randomness), so their interpretation of LZC is unreliable. Reference electrodes A1/A2 treated as channels. Medication changes and recording conditions are confounds. Treat as a cautionary example, not as evidence.

## Relevance to this project
- Chaos axis: it uses the same family of indices we compute (`edge_of_chaos/chaos_indexes.py::compute_lempel_ziv_complexity` with median binarization, `compute_multiscale_entropy` with dimension = 2, tolerance = 0.15, scales 1-20), and shows what to avoid: very short windows, extreme embedding parameters, no surrogates, single subject.
- Useful only for: the reminder that Wolf, Rosenstein and Sano-Sawada give different absolute values; if we add a time-series Lyapunov estimator, prefer Rosenstein (`nolds.lyap_r`) or Kantz with a Theiler window, validate on known systems, and compare with IAAFT surrogates; report differences between conditions (PS vs NPS, IPS frequency) rather than "chaos".
- PPR: a lower LZC/MSE or Le1 during PPR would indicate more regular (oscillatory) dynamics, consistent with Iasemidis 1990 and with generalized SWD; must be normalized against spectral change (e.g., compare to phase-randomized surrogates) because a narrow-band peak alone lowers LZC and MSE. With 5 ICA components back-projected, channel maps of these indices are spatially smoothed copies of few sources; topographies like theirs would be over-interpreted.

## Key equations / definitions
- d(t) ~ d(0) e^{lambda t}; KS entropy h = sum of positive Lyapunov exponents.
- Attractor signatures: fixed point (-, -, -), limit cycle (0, -, -), torus (0, 0, -), strange attractor (+, 0, -).
- Coarse-graining y_j^(tau) = (1/tau) sum_{i=(j-1)tau+1}^{j tau} x_i; SampEn(m, r).
- LZC: number of new patterns in the binarized sequence (Lempel & Ziv 1976; Kaspar & Schuster 1987), normalized.

## Related papers cited that we should know
- Wolf et al. 1985 Physica D; Rosenstein, Collins & De Luca 1993 Physica D; Sano & Sawada 1985 PRL; Kantz 1994 Phys Lett A: Lyapunov estimators.
- Iasemidis & Sackellares 1991: STLmax spatial evolution on epileptic cortex.
- Das, Das & Roy 2002: Lyapunov exponent unreliable for high-dimensional/stochastic EEG.
- Aarabi & He 2017 Clin Neurophysiol: seizure prediction combining correlation dimension, entropy, LZC, STLmax (sensitivity 92.9%).
- Hu, Gao & Principe 2006 IEEE TBME: LZC finite-size effects.
- Gao, Hu & Tung 2011 Cogn Neurodyn: complexity measures of brain waves.
- Lempel & Ziv 1976; Kaspar & Schuster 1987: LZC.
