# An electrophysiological marker of arousal level in humans
- Lendner JD, Helfrich RF, Mander BA, Romundstad L, Lin JJ, Walker MP, Larsson PG, Knight RT (2020). eLife 9: e55092. DOI: 10.7554/eLife.55092
- Drive: https://drive.google.com/file/d/1MGJ88DFsmNXmIH8fUw4DiiLaQ1gDLxYq/view
- Type: empirical (scalp and intracranial EEG; anesthesia and sleep) + methods evaluation of aperiodic-slope estimation
- Read: full main text, methods, figure captions (figure supplements only as captions/mentions), resources table. Reference list not read in detail. Figure axis text was garbled in extraction.

## Question
Does the aperiodic 1/f spectral slope (fit 30-45 Hz) track arousal level across propofol anesthesia, NREM and REM sleep, and can it separate REM from wakefulness without EMG/EOG?

## Data and methods
- Study 1: scalp EEG, propofol + remifentanil TIVA for spine surgery, n = 10 recorded (analyses n = 9), 25 channels (10-20 + F9/F10/T9/T10/P9/P10), 512 Hz (one at 256), reference CP1 then common average; premedication midazolam (and paracetamol, oxycodone). 10 s epochs, fastICA for ECG, manual cleaning (15.8% epochs rejected).
- Study 2: intracranial EEG (SEEG 485 contacts + ECoG grids) in 12 epilepsy patients during explantation under propofol/remifentanil; 512 Hz; bipolar referencing; epileptic and white-matter contacts removed.
- Study 3: polysomnography, 20 healthy young adults, 19-ch EEG (10-20), linked mastoids, 400 Hz, 8 h + 5 min eyes-closed rest before/after; 5 s epochs for artifact rejection, analysis in 30 s segments; AASM staging.
- Study 4: intracranial sleep EEG, 10 epilepsy patients, 5 kHz → 500 Hz, bipolar, with scalp Fz, Cz, C3, C4, Oz, EOG, ECG; surrogate EMG from >40 Hz.
- Spectra: multitaper (dpss), 0.5-45 Hz in 0.5 Hz steps; anesthesia 10 s segments with 9 tapers, sleep 30 s with 29 tapers, ±0.5 Hz smoothing.
- **Slope** = linear regression (polyfit) of log power vs log frequency over **30-45 Hz** (from Gao et al. 2017, E/I model; upper limit below 50 Hz line noise). Controls: center frequency 20-150 Hz (±10 Hz), fit lengths 30-100 Hz, low-frequency fits 1-40 Hz (anesthesia) and 1-5 to 1-n Hz after IRASA (sleep), eBOSC robustfit and FOOOF, Hanning/periodogram/Welch, segment length 10 vs 30 s, references (mastoids, CAR, Laplacian, bipolar), EMG partial correlation.
- Slow-wave detection: 0.16-1.25 Hz band-pass, zero crossings, 0.8-2 s duration, amplitude > 75th percentile; slope in 500 ms windows, 250 ms overlap around SO troughs (±2.5 s).
- Stats: permutation paired t-tests (10,000 label shuffles), permutation RM-ANOVA with Greenhouse-Geisser, cluster permutation (FieldTrip, 1000 iterations), mutual information slope-hypnogram vs block-swapped surrogates (z > 2.8 = Bonferroni over 19 channels), LDA with leave-one-out CV repeated 50 times on balanced subsamples, GLM unique explained variance (η²), LCMV beamformer source analysis.
- Sign convention: the paper reports slopes as positive magnitudes in the text (e.g. "1.84 to 3.10") while plotting negative slopes; larger number = steeper decay.

## Main results
- Propofol scalp (n = 9): slope 1.84 ± 0.30 (wake) vs 3.10 ± 0.20 (anesthesia), p < 0.0001, t8 = 7.09, d = 1.65; one cluster over all 25 electrodes.
- Propofol intracranial (n = 12): 2.75 ± 0.15 vs 4.34 ± 0.11, t11 = 9.93, d = 3.57; 470/485 SEEG contacts (96.9%) and 129/147 ECoG contacts followed the pattern (brain-wide).
- Sleep scalp (n = 14 with rest recordings): rest 1.87 ± 0.18, N2 3.67 ± 0.10, N3 3.46 ± 0.16, REM 4.73 ± 0.23 (RM-ANOVA F = 56.05, p < 0.0001); individual decrease rest → sleep -2.06 ± 0.21; **REM is steepest**. MI between slope and hypnogram significant at all electrodes (z = 4.14 ± 0.41; frontal peak F3/Fz/F4 z = 4.90). Laplacian and EMG partialling strengthened the relationship.
- Sleep intracranial (n = 10): wake 2.99 ± 0.32, N3 3.69 ± 0.12, REM 4.15 ± 0.29 (p = 0.0009); 155/352 SEEG contacts (44%, above 33% chance) followed the pattern, enriched in medial PFC and MTL.
- Classification (LDA): wake vs REM slope 76.3 ± 3.6% vs slow-wave power 61.5 ± 1.9% (p < 0.001); wake vs N3 SO 82.1% vs slope 73.1% (n.s., p = 0.054); wake vs anesthesia slope 76.6% vs SO 52.4%. GLM: slope carries most unique variance for wake-REM and wake-anesthesia.
- Slope is steeper at slow-wave troughs (down-states) than peaks (frontal cluster p = 0.005, d = 0.65); SO trough slopes: wake 2.26, N3 3.40, REM 4.00.
- Methods: multitaper gives best SNR; fits centred up to ~40 Hz carry arousal information; low-frequency fits (1-20 Hz) carry less MI in sleep; for anesthesia, 1-40 Hz fits classify better (include alpha/delta oscillations). polyfit, robustfit and FOOOF give strongly correlated estimates.

## Claims about criticality / dynamics and the evidence
- The paper is not about criticality. It explicitly separates the 1/f slope of the power spectrum from LRTC and avalanche power laws, saying these scale-free behaviours "likely have a different neurophysiological basis" (He et al. 2010).
- Mechanistic claim: steeper 30-45 Hz slope = more inhibition (Gao et al. 2017 E/I model); REM = most inhibited state (supported by Niethard et al. 2016 PV-interneuron data in mice). Indirect evidence only.

## Limitations and criticisms
- Authors: classifier bounded by inter-scorer agreement (~80%); premedication raised slow-wave power at baseline; parietal coverage insufficient for fronto-parietal iEEG connectivity.
- Own: (1) 30-45 Hz at the scalp is the band most contaminated by EMG; they address it with Laplacian and EMG partial correlation, but anesthesia also abolishes muscle tone (muscle relaxant cisatracurium used), which mechanically steepens the scalp slope. (2) The E/I interpretation of the slope is contested (slope also depends on time constants, dendritic filtering, knees). (3) Small patient cohorts, epilepsy patients on medication for iEEG. (4) A 15 Hz fit range with 0.5 Hz resolution has few points; knees near 20-40 Hz in some states would bias a single-line fit.

## Relevance to this project
- Axis: Power (aperiodic component), and a confound control for all criticality axes.
- Repo: `edge_of_chaos/chaos_indexes.compute_spectral_slope` (specparam/FOOOF, `APERIODIC_FRANGE = (2.0, 40.0)`, `APERIODIC_MODE = "fixed"`, Welch 2 s) and `descriptive_analysis/spectral.py`. Lendner suggests adding a 30-45 Hz linear fit as a second aperiodic index (and multitaper PSD). In our data with 50 Hz line noise the 30-45 Hz window is usable, but EMG must be controlled (Laplacian or EMG/high-frequency regressors) and the 5-ICA-component reconstruction will likely remove much of the 30-45 Hz activity, so the high-band slope must be computed on data cleaned differently or interpreted with care.
- Ayahuasca vs placebo: ayahuasca strongly reduces alpha and often increases broadband/high-frequency power; prediction from the E/I reading = flatter slope (more excitation) under ayahuasca, opposite to propofol/REM. The 1-40 Hz slope will be dominated by the alpha drop; the 30-45 Hz slope is less affected by alpha but is the most EMG-sensitive (muscle tension and nausea under ayahuasca). Report both, and use the slope as a covariate when interpreting DFA, avalanches and chaos differences (Mediano 2021-type control).
- PS vs NPS under IPS: the slope can index cortical excitability (flatter in PS if hyperexcitable). During IPS the spectrum contains stimulus harmonics in 30-45 Hz (e.g. 15/20/25 Hz flicker harmonics), so the 30-45 Hz fit must exclude harmonic peaks (FOOOF peak removal or IRASA) and be computed on stimulation-free segments for baseline comparisons.
- Also useful: the slope tracks up/down states at 500 ms resolution, so time-resolved aperiodic estimates can be aligned with avalanche/state-space trajectories (`avalanches_dynamics/`).

## Key equations / definitions
- PSD(f) ∝ 1/f^a; slope = regression coefficient of log10 PSD vs log10 f over 30-45 Hz (spectral exponent b = -a).
- Number of dpss tapers follows from segment length and smoothing (formula garbled in extraction; 10 s ±0.5 Hz → 9 tapers, 30 s → 29, consistent with 2·T·W - 1).
- MI(X;Y) = Σ p(x,y) log[p(x,y)/(p(x)p(y))], slope discretised into 5 bins vs 5 sleep stages.

## Related papers cited that we should know
- Gao et al. 2017: aperiodic slope (30-50 Hz) as E/I index.
- Colombo et al. 2019 NeuroImage: 1-40 Hz spectral exponent under propofol/xenon/ketamine.
- He et al. 2010: scale-free brain activity, distinct from LRTC/avalanches.
- Miskovic et al. 2019: spectral slope across sleep.
- Haller et al. 2018 (FOOOF), Wen & Liu 2016 (IRASA), Kosciessa et al. 2020 (eBOSC).
- Niethard et al. 2016: increased PV-interneuron activity in REM.
- Chaudhuri et al. 2018: spectrum from local/distributed networks near instability.
- Purdon et al. 2013: propofol frontal alpha.
