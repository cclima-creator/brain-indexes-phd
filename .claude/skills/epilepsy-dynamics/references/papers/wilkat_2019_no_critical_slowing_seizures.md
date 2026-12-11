# No evidence for critical slowing down prior to human epileptic seizures
- Wilkat T, Rings T, Lehnertz K. 2019. Chaos 29:091104. DOI: 10.1063/1.5122759. Read as the arXiv version (arXiv:1908.08973v1, 23 Aug 2019) obtained as open-access PDF through Undermind (cite key Wil19); the journal version may differ in wording.
- Type: empirical (long-term iEEG), method (surrogate-based evaluation of early-warning indicators)
- Read: full (6 pages, including figure captions and reference list)

## Question
Do the standard critical-slowing-down (CSD) indicators, variance and lag-1 autocorrelation, increase before human epileptic seizures when evaluated with proper sensitivity/specificity statistics and surrogate tests on long, multichannel recordings?

## Data and methods
- 28 patients with pharmacoresistant focal epilepsy (Bonn presurgical evaluation), 2056 h of iEEG from ~1650 (1647) sites, 105 seizures. Band-pass 1-45 Hz, 200 Hz sampling, 16-bit, reference = average of two contacts outside the presumed focus (reference contacts discarded). ~30% contacts in or near the seizure onset region; most sites outside.
- Indicators per site in sliding windows of 20.48 s: unbiased variance σ² and lag-1 autocorrelation ρ at τ = 30 ms (smallest lag not dominated by filter-induced correlations). Upper 0.5% of σ² values removed (artefacts). Also local derivatives of ρ and σ².
- Pre-seizure period T_pre ∈ {4, 2, 1, 0.5} h vs all remaining data, excluding 60 min after each onset. Separability by ROC; A_ROC = area under ROC minus 0.5, range [-0.5, 0.5]; positive = indicator higher before seizures.
- Statistics: seizure-time surrogates (Andrzejak et al. 2003): 19 surrogate sets per subject by permuting inter-seizure intervals (including first interval from recording start). Significant (p < 0.05) if A_ROC > 0 and exceeds the maximum of the 19 surrogates.
- Timescale analysis: Lomb-Scargle periodogram of unsmoothed σ² and ρ time series per contact; hypergeometric tests for over-representation of onset-zone sites.

## Main results
- Before seizures (4 h window) indicators can increase, decrease or not change, and similar excursions occur far from seizures.
- Strong ~24 h periodicity in both indicators across subjects; processes on timescales < 4 h contribute marginally -> most variability of CSD indicators is circadian/sleep-wake related.
- About one-seventh of the 1647 sites passed the surrogate test (235 sites for ρ, 190 for σ²). Among these, most A_ROC values were negative ("critical speeding up" rather than slowing down). Original A_ROC exceeded the surrogate maximum on average by only 7%.
- Onset-zone confinement: 48 (ρ) and 31 (σ²) significant sites were in the onset region; CSD-direction at about half of these (22 and 17), traced to 6 subjects; after accounting for spatial oversampling, only 2-3 subjects show CSD at about 1-2% of their sites.
- Qualitatively similar results for derivatives and shorter T_pre (0.5-2 h).
- Conclusion: no clear-cut evidence for CSD before seizures; sleep-wake cycle is a confound; bifurcation-induced tipping may be too simplistic; noise-induced and rate-dependent tipping need not show EWS.

## Claims about criticality / dynamics and the evidence behind them
- Claim: seizures are not generally preceded by CSD on minutes-hours scales; evidence: rigorous surrogate-tested ROC analysis on 105 seizures. Interpreted as support for network mechanisms and for tipping types without loss of stability (noise-induced, rate-induced; Ashwin 2012).
- They note all CSD indicators (variance, AC, spectral) are linked via Wiener-Khinchin and Parseval: they are not independent evidence.

## Limitations and criticisms
- Stated: univariate linear indicators known to be insufficient for seizure prediction; sleep-wake confound; few subjects positive.
- Own: presurgical iEEG with AED taper and implantation effects (non-stationary, few days); seizure-time surrogates by interval permutation keep seizure count but can be weak with few seizures per subject (19 surrogates -> minimum p = 0.05); only 105 seizures across 28 subjects; 4 h pre-seizure window may dilute short pre-ictal changes; no correction for circadian modulation before testing (they identify it but do not regress it out). Maturana et al. 2020 argue CSD lives on longer (hours-days) cycles, which this design partly sees as a confound. Lag τ = 30 ms with 1-45 Hz filtering makes ρ essentially a spectral-shape index.

## Relevance to this project
- Axes: Chaos (autocorrelation/timescales), Power (variance), criticality debate.
- PPR: the key methodological lesson is to test any "early-warning" signal of PPR against surrogates that keep the event count but randomize event timing (e.g., permuting PPR onsets across trains or using NPS trains with matched stimulation as null), and to report ROC-type sensitivity/specificity rather than group averages. Also: under IPS, slow state changes (drowsiness, vigilance across the session; eye closure) can mimic or mask CSD exactly as sleep-wake does here; include vigilance/alpha-state as a covariate. A negative result would favour noise-induced or rate-induced (stimulus-driven) transitions for the PPR, consistent with the bistable "stimulus kicks the system" picture.
- Code: rolling variance/AC could be added next to `edge_of_chaos/chaos_indexes.py`; choose lag relative to filtering (they used the smallest lag not dominated by the low-pass), not "1 sample". Our ~19 scalp channels and 5-ICA-component reconstruction mean that per-site specificity tests like their hypergeometric test are meaningless (channels are not independent).

## Key equations / definitions
- A_ROC = AUC - 0.5 ∈ [-0.5, 0.5].
- Seizure-time surrogates: random permutation of inter-seizure intervals; significance if original > max of 19 surrogates (p < 0.05).
- "Critical speeding up": indicators decreasing before an event.

## Related papers cited that we should know
- Scheffer et al. 2009 (Nature); Scheffer et al. 2012 (Science) - early-warning signals.
- Kuehn 2011 (Physica D) - mathematical framework for critical transitions in fast-slow stochastic systems.
- Dakos et al. 2008 (PNAS) - slowing down before climate transitions.
- Boettiger & Hastings 2013 (Proc R Soc B) - no early warning for stochastic transitions.
- Ashwin et al. 2012 (Phil Trans R Soc A) - bifurcation-, noise- and rate-induced tipping.
- Milanowski & Suffczynski 2016 (Int J Neural Syst) - seizures start without common signatures of critical transition.
- Andrzejak et al. 2003 (Phys Rev E) - seizure-time surrogates.
- Mormann et al. 2005 (Clin Neurophysiol), 2007 (Brain) - seizure prediction methods review.
- Kuhlmann et al. 2018 (Nat Rev Neurol) - seizure prediction new era.
