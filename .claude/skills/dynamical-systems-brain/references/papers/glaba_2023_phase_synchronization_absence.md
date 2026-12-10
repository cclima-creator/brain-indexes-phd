# EEG phase synchronization during absence seizures
- Glaba P, Latka M, Krause MJ, Kroczka S, Kuryło M, Kaczorowska-Frontczak M, Walas W, Jernajczyk W, Sebzda T, West BJ. 2023. Frontiers in Neuroinformatics 17:1169584. DOI: 10.3389/fninf.2023.1169584. Drive: https://drive.google.com/file/d/1205KH_Z9Ptse7altJoo4C05IPJ4eM_Hb/view
- Type: empirical / method (seizure detection)
- Read: full main text (supplementary tables/figures not included; some figure values only via captions)

## Question
Can scalp-EEG wavelet phase synchronization detect absence seizures (CAE/JAE) and quantify their disorganization (fragmentation), also with few channels suitable for a headband?

## Data and methods
- 65 patients (36 CAE, 29 JAE), routine video-EEG before therapy, 385 absences; 30 age-matched controls; 19 healthy young adults (8 min, 4 eyes closed + 4 eyes open). 37 h patients, 9 h controls. 19 channels 10-20, 200 or 250 Hz, forehead reference.
- Preprocessing: 2nd-order IIR notch (50 Hz) and 6th-order Butterworth high-pass 0.5 Hz.
- Phase: complex Morlet CWT; phase difference between channel pairs; synchronization index gamma(k,l) = <sin dphi>^2 + <cos dphi>^2 (a squared PLV-type index, Quiroga 2002 / Latka 2005). Global gamma = mean of off-diagonal pairs over channel subsets S19, S12, S6 (Fp1, Fp2, F7, F8, O1, O2), S4 (Fp1, Fp2, T5, T6); channel index = row mean.
- Windows 1 s with 0.5 s overlap: patients 7,270 ictal, 266,653 interictal, 1,540 partially overlapping; controls 58,460; young adults 9,064 (eyes closed) and 9,121 (eyes open).
- Wavelet parameters chosen by grid search to maximize ictal-interictal difference: centre frequency fc = 1 Hz, pseudo-frequency fa = 12 Hz (per-patient medians fc = 0.8, fa = 13 Hz).
- Classifier: k-NN (k = 10, Euclidean, scaled) with features gamma and amplitude normalized to a 30 s interictal reference; training ictal windows only if gamma above the 95th percentile of interictal gamma; 1:3 ictal:interictal; leave-one-patient-out CV (65 folds). Post-processing: isolated ictal windows relabelled non-ictal. Metrics: OVR (overlap with seizures), PERR (relative false-positive duration), FP, misclassified trains. Fragmentation SFRAG = non-ictal duration inside neurologist-marked abnormal activity / its length.

## Main results
- Global gamma by segment type (interictal, partial onset windows, first full, middle, last, offset windows): 0.28 +/- 0.09, 0.46 +/- 0.17, 0.62 +/- 0.19, 0.79 +/- 0.18, 0.75 +/- 0.19, 0.58 +/- 0.19, 0.44 +/- 0.16, 0.36 +/- 0.12; ictal > interictal, p < 0.0001 (Mann-Whitney). Ictal-interictal difference 168%. Synchrony peaks near onset (about twice interictal) and decays toward the end.
- Ictal and interictal gamma PDFs overlap strongly: 95th-percentile interictal cutoffs 0.49 (S19), 0.65 (S12), 0.45 (S6), 0.48 (S4); gamma alone insufficient for detection.
- Detection: 382/385 absences detected (99.2%); OVR 82.9 +/- 20.8% (S19) to 69.3 +/- 25.1% (S4); PERR S19 0.87 / 0.12 / 0.07% (patients / controls / adults), S4 0.68 / 0.03 / 0.02%; S6 false detection 0.5 / 0.03 / 0.04%; ~8 FP/h in patients; 82% of FPs were short (<2 s) epileptiform discharges, 7% spike-like artefacts, 7% other artefacts. Post-processing halves FPs.
- Fragmentation: SFRAG 20 +/- 24% (S19), 18, 24, 30% for S12, S6, S4; 71% of patients had mean SFRAG < 25%; 280/385 seizures < 25%; 120 seizures without disorganization; seizures disorganized in about half of patients; generalized SWD cover ~80% of abnormal activity. Disruptions: loss of spikes with persisting delta, ~1 s cessation, or loss of global synchrony.
- Interictal gamma distribution in patients shifted lower than controls (possible interictal desynchronization; not analysed).

## Claims about criticality / dynamics and the evidence behind them
- Absences are "the most compelling examples of pathological neuronal hypersynchrony"; synchrony rises abruptly at onset and decays gradually toward offset. Evidence: group gamma time course. No dynamical model or EWS; no surrogate correction.
- SWD do not emerge simultaneously in all channels; onset and offset transients < 0.5 s.

## Limitations and criticisms
- Stated: 1 s windows smear onset/offset and miss disorganization < 0.5 s; fragmentation only retrospective; synchronization depends on reference electrode; CWT boundary effects on short windows; diagnosis preliminary (CAE vs JAE).
- Own: zero-lag phase synchrony on referential scalp EEG is dominated by volume conduction and common reference (forehead reference); the large high-amplitude SWD itself raises gamma trivially via SNR. Morlet with fc = 1 Hz is very broadband (few cycles), so "12 Hz" phase mostly tracks spike harmonics of the 3 Hz SWD rather than a 12 Hz rhythm. Window-level statistics pool thousands of non-independent windows (p-values inflated). Parameters selected by grid search on the same data (some optimism, mitigated by LOOCV of the classifier but not of fa/fc).

## Relevance to this project
- Synchrony axis and PPR: the PPR is a generalized spike-wave-like discharge in photosensitive patients (often JME/CAE spectrum), so this gives reference numbers for scalp-EEG phase synchrony during generalized discharges with the same 19-channel 10-20 montage we have. Expect a jump of global PLV-like synchrony at PPR onset and a decay at offset; their interictal baseline (~0.28) and ictal (~0.6-0.8) are order-of-magnitude benchmarks only (different index, reference, band).
- Our implementation: `synchrony_criticality/kuramoto.py` (R(t), global synchrony, metastability) and `phase_coherence.py` are the analogues; `regional.py` can reproduce their channel subsets (e.g., occipital ROI vs frontal). Their gamma is the squared length of the mean resultant of phase differences: equal to PLV^2 over time within a window.
- Caution for our data: with 5 ICA components back-projected to 19 channels, inter-channel synchrony is bounded by rank 5 and highly inflated; prefer component-level phase analysis or lag-insensitive measures (`lag_insensitive.py`: imaginary coherence/wPLI) and compare PS vs NPS under identical stimulation and preprocessing. Remove stimulus-locked SSVEP (or analyse non-stimulus frequencies) before interpreting synchrony as endogenous.
- Fragmentation idea (fraction of non-synchronized windows within a discharge) could be adapted to describe PPR stability vs flickering (cf. Scheffer 2009 flickering as EWS).

## Key equations / definitions
- gamma(k,l) = <sin dphi_kl>^2 + <cos dphi_kl>^2, dphi from complex Morlet CWT phases.
- Global gamma_SN = mean over pairs k > l in subset SN.
- Normalized amplitude A_m / A_ref (A_ref from 30 s interictal).
- SFRAG = duration classified non-ictal within abnormal EEG / duration of abnormal EEG.

## Related papers cited that we should know
- Quian Quiroga, Kraskov, Kreuz & Grassberger 2002 PRE: comparison of synchronization measures on EEG.
- Latka et al. 2005: wavelet phase synchronization index.
- Sadleir et al. 2009 Epilepsia: EEG features of absences; disorganized discharges 8x more frequent in JAE.
- Glaba et al. 2021: previous absence detector based on wavelet delta envelope.
- Dominguez et al. 2005: long-range synchrony in absences; reference-electrode dependence.
- Zhong et al. 2022: synchrony peaks at absence onset.
- Majumdar et al. 2014: focal seizures synchronize toward the end.
- Aarabi et al. 2008; Jiruska et al. 2013: desynchronization preceding seizures.
- Sitnikova et al. 2009: spindles vs SWD wavelet features.
