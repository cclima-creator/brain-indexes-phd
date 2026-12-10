# Phase Space Topography and the Lyapunov Exponent of Electrocorticograms in Partial Seizures
- Iasemidis LD, Sackellares JC, Zaveri HP, Williams WJ. 1990. Brain Topography 2(3):187-201. DOI: not in the text. Drive: https://drive.google.com/file/d/1jNf0nRKEpcy-Wc6veZTFYoQuMgxsaP81/view
- Type: empirical + method (single patient)
- Read: full (OCR partly garbled in figures and appendix; figure values only via text)

## Question
Can phase-space reconstruction and the largest Lyapunov exponent (L) of ECoG detect seizure onset and localize the epileptogenic focus?

## Data and methods
- One patient with right medial temporal focus, 68 subdural electrodes; 16 over right temporal cortex analysed; 3 seizures; 10 min before to 10 min after onset.
- Sampling 500 Hz; FIR low-pass 50 Hz (100-point linear-phase, Remez); dominant ictal frequency < 25 Hz (max dominant ~11 Hz).
- Delay embedding (Takens/Packard): p = 7, tau = 14 ms (chosen so (p-1) tau ~ period of the fastest prominent component, ~90 ms; autocorrelation-zero criteria were hard to apply).
- L by a modified Wolf et al. (1985) algorithm: L = (1/Na) sum (1/Dt_evol) log2(|Xi(t+Dt) - Xj(t'+Dt)| / |Xi(t) - Xj(t')|), in bits/s. Modifications for nonstationarity and spikes: replacement neighbour must satisfy b Xi,max(t) < |Xi - Xj| < c Xi,max(t), where Xi,max is the local maximum distance to temporally close points (IDIST1 = 14 ms < |t - t1| < IMAX = 84 ms); b = 0.05, c = 0.1 (increased to 0.5 in steps of 0.1 if no replacement); angle constraint theta_init = 0.1 or 0.2 rad (doubling if needed); Theiler-like exclusion |t' - t| > (p-1) tau; evolution time Dt = 80 ms (Fig. 8 caption lists 100 ms); segment T = 12 s (6000 points), non-overlapping; sensitivity plots of L vs p, t0, theta, IMAX, b, Dt, T (Figs. 13-20).
- L*: variant with IMAX = whole segment T, so that the largest spike dominates; used as spike detector.
- Validation on known systems: periodic sine sum (L ~ 0.0016 / 0.00046 bits/iteration vs 0), torus (0.0027 vs 0), Henon (0.577 vs 0.6), Henon with transient impulses (0.420 -> 0.556 with local IMAX), quadratic map a = 2 (1.097 vs 1).

## Main results
- Ictal segment (15 s after onset, electrode A3 over focus): L = 0.98 bits/s; preictal (108 s before): L = 7.56 bits/s. Example segments: preictal 7.50 +/- 0.43, ictal 2.21 +/- 0.42 bits/s (variation over fiducial start t0).
- L(t) high preictally with several abrupt transient drops; sudden drop at seizure onset (lowest values, still positive, one slightly negative at B1); gradual rise during the seizure; postictal mean L higher than preictal. Replicated in 3 seizures of the same patient.
- Onset: simultaneous drop of L at focal electrodes (B1, A1, A3); electrodes away from focus (D1, D3) drop later (spread).
- L* drops (spikes) are aligned between focal electrodes B1 and A1 throughout 10 min preictal; fewer and less abrupt drops at distant D1. L* cannot detect seizures.

## Claims about criticality / dynamics and the evidence behind them
- Claim: ECoG behaves as a nonlinear chaotic system; seizure = transition "from chaos to order" (less chaotic, but still chaotic attractor). Evidence: positive L estimates and earlier low non-integer correlation dimension (Iasemidis 1988). No surrogate-data test, so positivity of L does not prove deterministic chaos: filtered noise also yields positive Wolf-type L.
- Claim: L can detect seizures and localize focus. Evidence: one patient, 3 seizures, visual comparison; no statistics.

## Limitations and criticisms
- Stated: nonstationarity within 12 s segments; computational cost (~1 min CPU per estimate on a mainframe); long artefacts bias L; applicability to scalp EEG unknown (muscle, movement); specificity/sensitivity untested.
- Own: n = 1; no surrogates (Theiler 1992 came later); many tuned free parameters, L strongly parameter dependent (their own Figs. 14-20); the drop of L at onset largely reflects the emergence of a high-amplitude rhythmic oscillation (periodicity lowers divergence) and could be captured by simpler measures (power, autocorrelation); Wolf's algorithm on noisy data does not estimate a true Lyapunov exponent. Low-pass at 50 Hz and sampling choices influence L in bits/s.

## Relevance to this project
- Chaos axis: historical origin of "lambda drop at seizure" and of later "dynamical entrainment" seizure prediction (Iasemidis 2003). Our `edge_of_chaos/chaos_indexes.py::compute_lyapunov_exponent` uses a different estimator (Dahmen covariance-width method on many units, or the 0-1 test `compute_01_chaos_test`), so values are not comparable with Wolf-type bits/s.
- If we report a time-series Lyapunov estimate (e.g. Rosenstein via `nolds.lyap_r` or `neurokit2.complexity_lyapunov`), copy their good practices: sensitivity analysis over embedding dimension, delay, evolution time and segment length; Theiler window. Add what they lacked: phase-randomized / IAAFT surrogates (`nolitsa.surrogates`), and reporting relative changes (PS vs NPS, IPS vs rest) rather than absolute "chaos".
- PPR: a drop of L (or of LZC, entropy) during PPR in PS would mirror their ictal drop; it reflects increased periodicity/synchrony, so interpret jointly with power and Kuramoto R. With 5 ICA components back-projected to 19 channels, channel-wise L values are not independent; and 12 s windows are longer than our IPS trains per frequency, so short-window estimators (or concatenation via `concat_epochs`) are needed.

## Key equations / definitions
- Delay vector X(t) = [x(t), x(t+tau), ..., x(t+(p-1)tau)].
- L = (1/Na) sum_i (1/Dt) log2(|dX(t+Dt)| / |dX(t)|) bits/s.
- Replacement rule: b Xi,max < |Xi - Xj| < c Xi,max; |t' - t| > (p-1) tau.
- Heuristic segment length N between 10^D and 30^D (Wolf 1985).

## Related papers cited that we should know
- Wolf, Swift, Swinney & Vastano 1985 Physica D: Lyapunov exponents from a time series.
- Eckmann & Ruelle 1985 Rev Mod Phys: ergodic theory of chaos.
- Grassberger & Procaccia 1983 Physica D: correlation dimension.
- Packard et al. 1980 PRL; Takens 1981: state-space reconstruction.
- Babloyantz & Destexhe 1986 PNAS: low-dimensional chaos in petit mal (absence) epilepsy.
- Babloyantz et al. 1985 Phys Lett A: chaotic dynamics in sleep EEG.
- Vastano & Kostelich 1986: comparison of Lyapunov algorithms.
- Layne, Mayer-Kress & Holzfuss 1986: problems of dimensional analysis of EEG.
