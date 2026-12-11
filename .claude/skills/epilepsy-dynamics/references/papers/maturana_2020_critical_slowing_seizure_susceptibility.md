# Critical slowing down as a biomarker for seizure susceptibility
- Maturana MI, Meisel C, Dell K, Karoly PJ, D'Souza W, Grayden DB, Burkitt AN, Jiruska P, Kudlacek J, Hlinka J, Cook MJ, Kuhlmann L, Freestone DR. 2020. Nature Communications 11:2172. DOI: 10.1038/s41467-020-15908-3. Source: PubMed Central PMC7195436 (full text XML)
- Type: empirical (long-term iEEG) + toy model + forecasting
- Read: full main text and methods; supplementary notes/figures (Suppl. Note 1 proof, Suppl. Figs 2, 4, 5, 20-21, Suppl. Tables 1-2) not available

## Question
Do the classic critical-slowing-down (CSD) markers (variance, autocorrelation) of human intracranial EEG change before seizures, over which timescales, and can they be used as a biomarker of seizure susceptibility and for forecasting?

## Data and methods
- Data: NeuroVista first-in-human seizure advisory trial (Cook et al. 2013): 15 patients with focal epilepsy, 16 subdural electrodes near the presumed EZ, 400 Hz, continuous for months-years. Patient 3 excluded (78% dropout). 14 patients, 7246 recording days, 2871 seizures (clinically correlated/equivalent seizures only). Mean dropout 22.4%.
- Long-term features: every 2 min a 3 s snapshot per channel, FIR low-pass 170 Hz (removes ~200 Hz charging artefact), keep middle 1 s. Per snapshot: variance and autocorrelation function; the marker is the autocorrelation function width at half maximum (ACFW); lag-1 AC gave similar results but smaller dynamic range.
- Spikes: template matching per electrode (~100 epileptologist-verified spikes per template; correlation > 0.85).
- Decomposition: causal moving average 2 d (1440 samples) = long rhythm; residual smoothed with 40 min (20 samples) MA = short rhythm. Hilbert phase of each. Gaps < 2 h filled with Gaussian noise; 2 h trimmed around dropouts for phase.
- Peri-ictal short-scale analysis: variance and ACFW in 5 s windows (0.5 s overlap) from 3 h before to 3 h after each seizure; ACFW normalized to a 5 min (Fig. 6 caption says 1 min) pre-seizure baseline; peak and subsequent trough compared to baseline.
- Synchronization index SI = |mean exp(i·theta)| of signal phase at the sample before each seizure.
- Cross-electrode similarity: mean pairwise correlation of each feature across the 16 x 16 electrode pairs.
- Forecasting: P(seizure | phase) in 20 phase bins (= seizures in bin / occurrences of bin); multiply across long/short rhythms and features (independence assumed). Two thresholds -> low/medium/high risk, optimized by maximizing (time in low risk) x (seizures in high risk) with ordering constraints. M1: in-sample, anti-causal; M2: pseudo-prospective, causal, updated after each seizure from the 10th on, 50-day window. Chance: random Markov model with M1 transition probabilities. ANOVA + Tukey-Kramer, alpha = 0.01. Prediction horizon 2-4 min.
- Toy model: dz/dt = -z^3 + 1e-3·r·z + 1e-3·k (cusp); r = 500, k varied ±200 gives a bistable fold diagram (Fig. 1a). Time constant from linearization.

## Main results
- Short timescale: ACFW peak above and trough below baseline around onset in 13/14 patients; most seizures show a fast rise then sharp drop; 2 patients slow approach (Patients 2, 4); some patients show only a drop (interpreted as perturbation-induced onset; Patients 5, 7); 1 patient no sign (Patient 12).
- Long timescales: all patients have circadian rhythms in ACFW; some multidien peaks 3-30 d. Mean short cycle 0.64 ± 0.16 d, long cycle 10.5 ± 4.1 d. SI > 0.5 for short cycles in nearly all patients; seizures mostly on the rising phase of ACFW and variance. Gradual rise of ACFW/variance tens of minutes to hours before lead seizures in 9/14. In patients 8, 9, 11, 13 most seizures on the falling phase (circadian dominant; they propose circadian modulation of mono- vs bistability, Suppl. Note 2).
- ACFW is spatially homogeneous across electrodes (cross-electrode correlation higher than variance and spike rate; ANOVA F(2,13) = 58.61, p = 2e-10) -> a global state variable, whereas spikes are local.
- Clusters: 9/14 patients had clusters; ACFW and variance stay high hours-days after a lead seizure, period of increased susceptibility.
- Forecasting: sensitivity (seizures in high risk) 84 ± 16% (M1) and 77 ± 8% (M2) vs chance 9.6%; time in high risk 8 ± 6% and 9 ± 8% (vs 31 ± 8% / 25 ± 10% in the original trial). Patient 1: M2 83% seizures in high risk with 8% time in high risk. Adding CSD features to spike rate improves forecasting. Outperforms previous algorithms on the same data (better sensitivity and lower time-in-high except Patients 7, 14).

## Claims about criticality / dynamics and the evidence behind them
- Claim: seizure onset is a critical transition (bifurcation) with CSD; evidence: ACFW/variance rise before onset in many seizures and phase-locking of seizures to rising phase of these features. Note that variance and ACF width are also modulated by sleep/wake, so the circadian modulation alone is not specific evidence of approaching a bifurcation; the authors partly acknowledge (cycles "might not be directly linked to epilepsy").
- They reconcile with negative studies (Wilkat 2019, Milanowski & Suffczynski 2016) by arguing CSD is on hours-days timescales, not seconds-minutes, and by post-implant signal instability.
- Distinguish two routes: slow parameter drift through the fold (CSD expected) vs perturbation/noise kick across separatrix (no CSD, only drop at onset). Both seen across patients -> heterogeneity of onset mechanisms.
- They also state that near any second-order phase transition fluctuations increase - conflates bifurcation-CSD and statistical-physics criticality.

## Limitations and criticisms
- Stated: 1-D model oversimplified; transitions within seizures; AED and other factors; definition of time-in-high differs across studies.
- Own: no surrogate/null model for CSD (e.g., trends of variance and AC under time-varying input or under circadian modulation alone) - the "peak then trough" around onset may simply reflect the ictal waveform onset (low-frequency rhythmic or DC shifts raise ACFW) since the clinical onset marking can lag the electrographic one; no Kendall-tau trend statistics; ACFW on 1 s snapshots at 400 Hz is dominated by spectral content (more low-frequency power -> wider ACF), so it is essentially a spectral-slope/power-ratio marker; M1 is in-sample; independence assumption in multiplying probabilities; the bistable toy model is illustrative, not fitted.

## Relevance to this project
- Axes: Chaos (autocorrelation time, DFA, spectral exponent are relatives of ACFW), Power (variance), and the criticality debate (bifurcation-CSD vs avalanche criticality).
- PPR: if PPR under IPS is a bifurcation crossing driven by the stimulus (e.g., by flash frequency or by accumulated stimulation time), ACFW and variance should rise in the seconds before PPR onset in PS and not in NPS; if it is a perturbation/noise-induced jump in a bistable system (Lopes da Silva/Suffczynski scenario, "green" route in Fig. 1), only an abrupt change at onset is expected. Maturana's two-route framing is directly usable for classifying PPR onsets.
- What to compute: ACFW (width at half maximum of the ACF) per channel in sliding 1-5 s windows before PPR vs matched windows in NPS; compare with existing `edge_of_chaos/chaos_indexes.py::compute_dfa` and `compute_spectral_slope` and `descriptive_analysis/spectral.py::aperiodic_fit` - they likely carry the same information. Check SSVEP confound: periodic driving at the flash frequency inflates the ACF width/oscillation; compute ACFW on residual after removing the stimulus-locked response or in bands not harmonics of the flash rate.
- Spatial: their finding that ACFW is spatially homogeneous is a warning for us: with ~19 scalp channels, volume conduction and a 5-ICA-component reconstruction, all channels will co-vary anyway, so spatial homogeneity is uninformative in our data.
- Copy: SI (phase-locking of events to a slow cycle) is the same as our PLV machinery (`synchrony_criticality/plv.py`).

## Key equations / definitions
- V = (1/T) Σ (y_t - ȳ)^2; C(λ) = (1/T) Σ_{t=1}^{T-λ} (y_t - ȳ)(y_{t+λ} - ȳ) / V; ACFW = width at half maximum of C(λ).
- Toy model: dz/dt = -z^3 + 1e-3 r z + 1e-3 k.
- SI = |(1/N) Σ exp(i θ_n)|.
- P(S|θ) = S_θ / N_θ.

## Related papers cited that we should know
- Scheffer et al. 2009 (Nature) - early-warning signals for critical transitions.
- Kuehn 2011 (Physica D) - mathematical framework for CSD in fast-slow systems (pace of drift).
- Meisel & Kuehn 2012 (PLoS ONE) - scaling effects and spatio-temporal multilevel dynamics in epileptic seizures, CSD at seizure end.
- Chang et al. 2018 (Nat Neurosci) - loss of network resilience before seizures (CSD in vitro/in vivo).
- Wilkat, Rings & Lehnertz 2019 (Chaos) - no CSD before human seizures.
- Milanowski & Suffczynski 2016 (Int J Neural Syst) - seizures start without common signatures of critical transition.
- Karoly et al. 2017 / 2018 (Brain, Lancet Neurol) - circadian and multiday seizure cycles.
- Baud et al. 2018 (Nat Commun) - multidien IEA rhythms.
- Cook et al. 2013 (Lancet Neurol) - NeuroVista seizure advisory trial.
- Kuhlmann et al. 2018 (Brain) - crowd-sourced seizure prediction on the same data.
