# The dynamics of the epileptic brain reveal long-memory processes
- Cook MJ, Varsavsky A, Himes D, Leyde K, Berkovic SF, O'Brien T, Mareels I. 2014. Frontiers in Neurology 5:217. DOI: 10.3389/fneur.2014.00217. Source: PubMed Central PMC4208412 (full text XML)
- Type: empirical (long-term ambulatory iEEG, seizure timing statistics)
- Read: full (main text, tables, figure captions); the "on-line methods section" mentioned in the text not available

## Question
Do inter-seizure intervals in humans follow a power law, and is there long memory (long-range dependence) in seizure occurrence, quantified by a Hurst exponent?

## Data and methods
- NeuroVista seizure advisory system trial (Cook et al. 2013): 15 implanted adults (9 M/6 F, mean age 44.5), 16 subdural contacts over the presumed EZ quadrant, 400 Hz, implanted ~0.5-1.8 years. Seizures (clinical and subclinical; types 1-3) annotated from iEEG, diaries, audio and an automatic detector. Only 8 subjects with > 400 events analysed (record 182-650 days; 446-4561 seizures; median ISI 3 min to 13 h).
- Inter-seizure interval (onset to onset) PDFs on log-log axes; pooled exponent by linear fit.
- Hurst exponent: seizure onsets as a 0/1 point process at 1-min resolution; wavelet (Daubechies, order 4) log-scale diagram (Abry-Veitch type): variance of detail coefficients per dyadic scale m with bias correction g_m ≈ -1/(N_m ln2); slope β over >= 4 aligned scales; H = 0.5(β + 1). Stationarity checked by recomputing scalograms on segments of 250-500 events; only scales where segments agree used.
- Validation on synthetic processes (H = 0.9 and 0.5), smooth non-stationarity, missing events, resolution.

## Main results
- Pooled ISI PDF across 8 subjects: power law with slope β = -1.5; deviation around ~1000 h; individual slopes vary.
- P2 and P4 non-stationary (excluded). Five of the remaining six: long memory, H = 0.74 ± 0.01 (P1), 0.73 ± 0.08 (P3), 0.77 ± 0.01 (P5), 0.68 ± 0.08 (P6), 0.66 ± 0.04 (P8); P7 H = 0.51 ± 0.01 (no memory). Dependence ranges from 30 min to 40 days (e.g. P3 3-40 d).
- Post hoc link to prediction: P2, P4, P7 were the unpredictable subjects in the device trial; the others had 54-100% of seizures predicted.

## Claims about criticality / dynamics and the evidence behind them
- Claim (abstract): power law and long memory "may provide evidence of phase-transitions" in epilepsy. Evidence: graphical log-log fit of a pooled PDF and Hurst exponents of 0.66-0.77. They state correctly that a power law is necessary but not sufficient for criticality.
- Seizures are not Poisson; there is "deep structure" in timing rather than progressive escalation ("seizures beget seizures" not confirmed).

## Limitations and criticisms
- Stated: refractory, medicated cohort with dose changes; telemetry dropouts; diaries unreliable (implanted system found orders of magnitude more events).
- Own: power-law claim relies on least-squares fit of a log-log histogram, pooled across subjects with different rates (pooling heterogeneous exponential/gamma processes generates heavy tails) - no MLE, no goodness-of-fit, no comparison to lognormal or stretched exponential. H between 0.5 and 1 in a binary event series is also produced by circadian and multidien rhythms (Karoly 2018; Baud 2018) and by clustering, i.e. by deterministic periodic modulation of rate, not necessarily by a critical or long-memory mechanism; no surrogate preserving rate modulation. n = 8 (6 analysable); link to predictability is anecdotal.

## Relevance to this project
- Axis: Avalanches/criticality (inter-event interval statistics; `avalanche_criticality/iei.py`, `power_law.py` with MLE, KS bootstrap, likelihood-ratio comparisons - our pipeline is stricter than this paper and should be used if ever re-analysing interval data) and Chaos (Hurst/DFA; `edge_of_chaos/chaos_indexes.py` DFA). The Fano factor curve in `avalanche_criticality/fano_factor.py` is the counting-process analogue of the wavelet Hurst estimate on a 0/1 series.
- PPR: our recordings are minutes long, so seizure-timing long memory is out of reach, but the same logic applies to PPR/epileptiform discharge timing within an IPS session: are discharge onsets clustered beyond what flash-train timing imposes? Any H > 0.5 must be tested against surrogates preserving the stimulus schedule (IPS trains impose a deterministic rate modulation, the analogue of circadian rhythms here).
- Lesson to cite: heavy-tailed intervals and H > 0.5 do not imply criticality; rate modulation by slow cycles is a sufficient alternative (supports our criticality-critique stance). Scalp EEG limits (19 channels, volume conduction, 5-ICA, AC coupling) matter less for event-timing statistics than for spatial measures.

## Key equations / definitions
- f(x) ∝ x^β; wavelet log-scale diagram y_m = (1/N_m) Σ_n |d_m(n)|^2 - g_m; H = 0.5(β + 1); g_m ≈ -1/(N_m ln 2); Var ≈ 2/(N_m ln^2 2).

## Related papers cited that we should know
(The PMC XML gives reference numbers but not the reference list; only papers identifiable from the text are listed.)
- Cook et al. 2013 (Lancet Neurol) - NeuroVista seizure advisory trial, source of the data and the prediction results quoted.
- Wavelet Hurst estimators (refs 15-17 of the paper; Abry-Veitch type log-scale diagram) - method used here.
- Not cited (later work to read alongside): Karoly et al. 2018 (Lancet Neurol) circadian/circaseptan rhythms in the same NeuroVista data; Baud et al. 2018 multidien rhythms - both offer the rate-modulation explanation of H > 0.5.
