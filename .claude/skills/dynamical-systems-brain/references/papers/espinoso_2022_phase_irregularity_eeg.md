# Phase irregularity: a conceptually simple and efficient approach to characterize electroencephalographic recordings from epilepsy patients
- Espinoso A, Andrzejak RG. 2022. Physical Review E 105:034212. DOI: 10.1103/PhysRevE.105.034212. Drive: https://drive.google.com/file/d/1UEmKpgkzzsIdWqlYKdYVKcL_n4fGGCq3/view
- Type: method + empirical (model test + public iEEG database)
- Read: full (figure panels only via captions; exact rejection fractions of Figs. 6-7 not in extracted text)

## Question
Do simple univariate phase-irregularity measures (from the Hilbert phase) characterize EEG dynamics, and can they discriminate focal from nonfocal interictal intracranial signals better than earlier nonlinear measures, when combined with surrogate tests?

## Data and methods
- Model: two bidirectionally (or unidirectionally) coupled nonidentical Rössler oscillators, omega_x = 0.89, omega_y = 0.85, dynamical Gaussian noise (level xi = sqrt(2 sigma)) on first two components only, 0 <= xi <= 2; couplings (1,1), (2,1), (1.5,0); Euler dt = 0.001, downsample x300 (Dt = 0.3, ~20 points per cycle), last 4096 points; 50 realizations.
- Data: Bern-Barcelona database, 5 patients with pharmacoresistant focal epilepsy, 3750 focal and 3750 nonfocal signal pairs (neighbouring channels), 20 s each, 512 Hz (10,240 points), 0.5-150 Hz, median re-reference; seizure-free periods. Preprocessing: 8th-order Butterworth low-pass 40 Hz, 40th-order band-stop 46.5-53.5 Hz; optional 6th-order band-pass delta 0.5-4, theta 4-8, alpha 8-12, beta 12-31 Hz, and 2 Hz-wide bands.
- Phase: Hilbert analytic signal on broadband signal; unwrapped phase Phi(t).
- Measures: phase velocity Omega(t_j) = (Phi(t_{j+1}) - Phi(t_j))/Dt; mean phase velocity M; SD S; coefficient of phase velocity variation V = S/M (univariate); mean phase coherence R = |<exp(i(phi_x - phi_y))>| (bivariate).
- Surrogates: 19 univariate IAAFT surrogates (H0: stationary linear Gaussian autocorrelated process, invertible static nonlinear measurement); 19 bivariate IAAFT preserving cross-correlation; one-sided rank test, alpha = 0.05 (univariate: reject if original lower than all surrogates; R: reject if original higher than all).
- Contrast: lambda = (F_focal - F_nonfocal)/(F_focal + F_nonfocal) of rejection fractions, bounded [-1, 1]; 95% CIs.

## Main results
- Rössler: V > 0 even without noise (nonlinearity); noise raises V and lowers R; with unidirectional coupling (faster X drives slower Y), intermediate noise lowers V_y and raises R: a stochastic-resonance-like effect. M showed highest test sensitivity (rejection rate), then S, then V.
- EEG: focal signals have lower M, lower S, higher V and higher R than nonfocal; nonfocal R is bimodal with a peak near 1.
- Mean phase velocity test gave the best focal/nonfocal contrast: lambda_M = 0.6; nonfocal rejection fraction near the 5% chance level; lambda_M > lambda_R. Previous tests on the same database: randomness 0.19, nonlinear independence 0.15, stationarity -0.09 (Andrzejak 2012), rank-based nonlinear predictability 0.21 (Naro 2014).
- Band-pass prefiltering decreased lambda_M; lambda_R increased in alpha and beta bands. Conclusion: broadband phase for univariate irregularity, narrow-band phase for synchrony.

## Claims about criticality / dynamics and the evidence behind them
- Claim: phase irregularity captures any deviation from linear phase growth (nonlinearity, nonstationarity, chaos, noise). Supported by model behaviour; authors stress that surrogate rejection cannot identify which property is responsible.
- Claim: focal interictal signals are less consistent with linear stochastic H0. Evidence: rejection rates; no patient-level statistics (database randomized across patients).
- R does not imply coupling (common drive, volume conduction).

## Limitations and criticisms
- Stated: time averages assume stationarity/ergodicity that do not hold; broadband Hilbert phase is not a well-defined oscillator phase; surrogate tests cannot prove the nature of dynamics; short segments, no seizures; R from scalp EEG/MEG confounded by volume conduction.
- Own: only 5 patients, signals not attributable to patients, so pseudo-replication inflates confidence; M is essentially a spectral centroid-like quantity (mean frequency), so its contrast may reflect slower spectra in focal channels (a linear property), even though the surrogate test asks something different; IAAFT with 19 surrogates gives a minimal test.

## Relevance to this project
- Synchrony and Chaos axes. Cheap univariate indices to add next to LZC/MSE in `edge_of_chaos/chaos_indexes.py`: M (mean instantaneous frequency), S and V from the Hilbert phase. Our `synchrony_criticality/phase.py::band_phases` / `instantaneous_phase` already give phases; M, S, V are 3 lines with `np.diff(np.unwrap(phi))`.
- PPR: under IPS, driven entrainment should lower V (more regular phase advance at f_stim) and pull M toward the flash frequency; a stronger entrainment in PS than NPS (Lopes da Silva 2003 / Kalitzin 2002) would appear as lower V and M locked to f_stim. The stochastic-resonance result (noise can increase phase locking in a driven slower oscillator) is a reminder that more noise/variability does not always reduce entrainment.
- Copy: IAAFT surrogate tests per epoch with a one-sided rank test and the lambda contrast between groups (PS vs NPS) as an effect size; their code is public (ref. 49/122 in paper). Python: `nolitsa.surrogates.iaaft`.
- Constraints: our 19 scalp channels from 5 ICA components share sources, so R between channels is inflated (bimodal R near 1 is exactly what volume conduction produces); prefer lag-insensitive measures (`synchrony_criticality/lag_insensitive.py`) for bivariate. Univariate V/M are less affected but channels are not independent samples.

## Key equations / definitions
- Omega_j = (Phi_{j+1} - Phi_j)/Dt; M = mean(Omega); S = sd(Omega); V = S/M.
- R = |(1/N) sum_j exp(i (phi_x(t_j) - phi_y(t_j)))|.
- lambda = (F_f - F_n)/(F_f + F_n).

## Related papers cited that we should know
- Andrzejak, Schindler & Rummel 2012 PRE: nonrandomness, nonlinear dependence, nonstationarity of Bern-Barcelona EEG (database origin).
- Mormann et al. 2000 Physica D: mean phase coherence in epilepsy EEG.
- Schreiber & Schmitz 1996/2000: IAAFT surrogates.
- Naro et al. 2014 PRE: rank-based nonlinear predictability score.
- Quian Quiroga et al. 2002: Hilbert vs wavelet phase equivalence.
- Andrzejak et al. 2001 PRE: nonlinear deterministic structure depends on recording region and brain state.
- Lehnertz & Elger 1995: neuronal complexity loss in the epileptogenic area.
- Donoghue et al. 2020 (aperiodic components) cited as caveat for narrow-band phase.
