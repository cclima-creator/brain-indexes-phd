# Multi-day rhythms modulate seizure risk in epilepsy
- Baud MO, Kleen JK, Mirro EA, Andrechak JC, King-Stephens D, Chang EF, Rao VR. 2018. Nature Communications 9:88. DOI: 10.1038/s41467-017-02577-y. Source: PubMed Central PMC5758806 (full text XML)
- Type: empirical (chronic intracranial recordings, retrospective)
- Read: full main text + methods (supplementary figures/tables not available, only referred to via the main text)

## Question
How does seizure timing relate to the slow fluctuations of interictal epileptiform activity (IEA)? Is IEA rhythmic over circadian and multi-day ("multidien") timescales, and do seizures lock to particular phases of these rhythms?

## Data and methods
- 37 subjects (22 male, age 22-58) with drug-resistant focal epilepsy implanted with the NeuroPace RNS System (responsive neurostimulation). Leads mesial temporal (n = 23) or neocortical (n = 14), bilateral in 20. Recording 3 months to 9.9 years (median 2.3 y). Two centres (UCSF n = 11, CPMC n = 26).
- IEA = hourly counts of device detections of epileptiform discharges (clinician-tuned detectors: line length, area under the curve, band-pass). Seizures = "long epileptiform activity" (LEA) events, 15-40 s minimum duration (mean 26.8 s). Positive predictive value of LEA for electrographic seizure checked by an epileptologist; only subjects with PPV > 90% kept for seizure analysis (n = 14; mean PPV 98%, range 92-100%); subjects with < 20 LEA excluded.
- Data cleaning: discard initial weeks before stable detection (median 29 d); gaps > 6 d split segments; segments < 90 d discarded; gaps <= 6 d (and < 20% of the analysed period) filled with kriging-like pseudo-random interpolation; cone of influence discarded.
- Normalization: z-score hourly counts within each block of constant detection settings/medication, then concatenated.
- Morlet wavelet transform, 89 period bins from 2.4 h to 45 d (spacing 1.2 h for 2.4-31.2 h, 2.4 h for 33.6-48 h, 4.8 h for 2.2-4 d, 12 h for 4.5-10 d, 24 h for 11-45 d). Power index = sqrt of time-averaged |wavelet coefficient|. Peaks = zero-crossings of periodogram derivative. PCA (6 PCs, 98.7% variance) + k-means (cosine, k = 3) on periodograms for visualization.
- Instantaneous phase: band of wavelet coefficients at peak period ±33.3%. Seizure phase histograms in 20° bins (18 bins).
- Statistics: circular stats (Berens CircStat toolbox); Omnibus (Hodges-Ajne) test for non-uniformity (chosen over Rayleigh because of bimodal distributions); Kuiper test for two angle populations; PLV = resultant vector length; Wilcoxon, chi-square. Risk ratio (RR) maps on an 18 x 18 circadian x multidien phase grid, smoothed with 2-D Gaussian (±40°); RR = [TP/(TP+FP)]/[FN/(TN+FN)]; in-phase vs anti-phase (±90° of preferred phase) RR; forest plot, unweighted and random-effect summaries.

## Main results
- All subjects show circadian IEA rhythm (plus 12 h harmonic); most show multidien periodicities between 5.5 and 33 d. Most common periods 26-30 d (n = 18) and 20-22 d (n = 16). Three rough clusters: ~weekly/biweekly (n = 9), ~3-weekly (n = 12), ~monthly (n = 16), but really a continuum.
- Multidien/circadian peak amplitude ratio median 1.4 (range 0.4-5.7; > 1 in 27 subjects).
- Rhythms stable within subject: frequency-domain autocorrelation 0.72 ± 0.07; bihemispheric periodogram correlation 0.93 ± 0.05 (n = 8) -> foci in both hemispheres co-modulated. Same distribution in men and women (p = 0.87) -> not catamenial. Rhythms persist when stimulation is turned off.
- Circadian IEA peak phase-locked to clock time in all (p < 0.001), three "chronotypes" (peaks ~4 PM, ~2 AM, ~6 AM), independent of onset region (p = 0.14).
- Seizures phase-locked to circadian rhythm in 12/14 and to multidien rhythm in 13/14 subjects. PLVs similar (p = 0.63), but multidien preferred phases more tightly clustered, on the rising slope just before the peak (Kuiper p = 0.002). Circadian and multidien PLVs only weakly correlated (r = 0.36, p = 0.20). Multidien PLV anticorrelates with seizure rate (r = -0.7, p = 0.005).
- Combined circadian + multidien phase: RR from 1.2 (95% CI 1.1-1.3, high seizure rate) to 24.5 (3.4-175.9, low seizure rate); unweighted summary RR 6.8 (3.1-15.1).
- Interpretation: seizures and IEA are dissociable but co-modulated by slow factors; explains why studies of hours-scale IEA changes before seizures were contradictory (IEA rise or fall depends on circadian phase).

## Claims about criticality / dynamics and the evidence behind them
- Claim: seizure likelihood is set by slow, multi-scale, partly periodic modulation of a background excitability/"permittivity" variable (they cite the Epileptor slow variable, Jirsa 2014). Evidence: phase-locking of thousands of seizures to IEA cycles. This is a statistical (risk) statement, not a mechanistic bifurcation analysis; IEA is treated as a proxy of an unobserved slow variable.
- Implicit dynamical picture: seizures as transitions whose probability is modulated by slow drift of a control parameter (time-varying distance to a threshold), compatible with both bifurcation and noise-induced transition accounts; the paper does not decide between them.

## Limitations and criticisms
- Stated: refractory focal epilepsy only; all subjects stimulated (stimulation influence cannot be excluded although rhythms persist with stimulation off); electrographic, not clinical, seizures; detector settings changed over time (handled by block z-scoring); limited raw EEG; retrospective.
- Own: IEA defined by heterogeneous clinician-designed detectors, so "IEA" differs across subjects; z-scoring per block can remove slow trends at block boundaries; seizure analysis only in 14 of 37; phase estimation via band ±33% wavelet assumes quasi-periodicity; risk ratio is in-sample (no prospective forecast); medication changes are themselves slow modulators.

## Relevance to this project
- Axis: Power and Chaos (slow fluctuations, long-range temporal structure); conceptually the "distance to threshold" varies with time of day/multiday cycle.
- PPR: the photoparoxysmal response is a stimulus-provoked transition, but its probability in a photosensitive patient also fluctuates (state-dependence: time of day, sleep deprivation, medication, menstrual cycle). Baud 2018 implies that a single IPS session samples one point of a slowly varying excitability; PS vs NPS differences (or PPR yes/no within PS) might partly reflect where the patient was on such a cycle. We should record and, if available, use time of day of the EEG and sleep deprivation status as covariates; do not over-interpret a single-session index as a trait.
- Methods to copy: circular statistics (Omnibus/Hodges-Ajne for non-uniform phases, Kuiper for comparing phase distributions) are directly relevant to phase-of-flash analyses in `synchrony_criticality/phase.py` / `plv.py` (e.g., phase of ongoing alpha at PPR onset). Block-wise z-scoring before pooling is a sensible pattern.
- Not applicable: our ~19-channel scalp EEG sessions (5 ICA component reconstruction) are minutes long, so multidien rhythms cannot be measured; this is context, not a method we can replicate.

## Key equations / definitions
- PLV (here for seizure phases) = |mean of exp(i·phi_k)| over seizures.
- RR = [TP/(TP+FP)] / [FN/(TN+FN)] per phase bin.
- Multidien rhythm: IEA periodicity of several days (5.5-33 d here).

## Related papers cited that we should know
- Karoly et al. 2017 (Brain) - circadian and multiday cycles in seizure timing, NeuroVista data.
- Osorio et al. 2009/2010 - power-law distributions of seizure energies and inter-seizure intervals, seizures beget seizures.
- Spencer et al. 2016 (Epilepsia) - circadian/ultradian patterns of epileptiform discharges with RNS.
- Jirsa et al. 2014 (Brain) - Epileptor with slow permittivity variable.
- Karoly et al. 2016 (Brain) - interictal spikes and seizure likelihood, long-term iEEG.
- Griffiths & Fox 1938 - early observation of multidien seizure periodicity in men and women.
