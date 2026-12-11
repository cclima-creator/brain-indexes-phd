# Visually sensitive seizures: An updated review by the Epilepsy Foundation
- Fisher RS, Acharya JN, Baumer FM, French JA, Parisi P, Solodar JH, Szaflarski JP, Thio LL, Tolchin B, Wilkins AJ, Kasteleijn-Nolst Trenité D (2022). Epilepsia 63:739-768. DOI: 10.1111/epi.17175. Drive: https://drive.google.com/file/d/1DKRoEXZYNn4-B4OIRIgUQPBpiKMmlbmc/view
- Type: review (non-systematic, narrative; PubMed search "photosensitive" + "epilepsy")
- Read: full text (sections 1-13, tables 1-3, figure captions). Reference list only partly legible in the extracted text (numbers and names scrambled), so some cited works could not be identified.

## Question
Update of the 2005 Epilepsy Foundation review: clinical forms, epidemiology, genetics, EEG and imaging, mechanisms, modern triggers (games, social media, 3D, VR, LEDs), prevention, regulation, the photosensitivity model for drug testing, treatment.

## Data and methods
Narrative review. No pooled analysis, no quality grading. The authors state that the field has few controlled studies, so a systematic review was not possible.

## Main results (numbers as reported)
- Prevalence: PPR in 0.3-8% of the normal population and 0.6-30% of people with epilepsy (depends on syndrome, age, method). Photosensitive epilepsy about 1 in 4000 in the general population (UK 1990s). Healthy children 1-15 y: PPR in 8.3% (n = 743), more in girls and >10 y. Military EEG screening: 0.35-2.4% epileptiform abnormalities.
- By syndrome: JME 30-90%, CAE 18%, JAE 8%, GTCS on awakening 13%, benign myoclonic epilepsy of infancy 10%; Jeavons syndrome nearly universal; Dravet (SCN1A) 30-50%; CLN2 >50%. 15% of generalized vs 3% of focal epilepsies photosensitive (Wolf & Goosses, n = 1000); 9% vs 0.9% in a 1893-patient study.
- Age/sex: peak in adolescence (11-20 y); EEGs in adults >15 y: 1.2% PPR. Females about twice as likely. Remission probability 14-37%.
- Genetics: monozygotic twins ~100% concordance; siblings 5-fold risk; autosomal dominant with reduced, age-dependent penetrance; PPR segregates partly separately from epilepsy. Loci 6p21.2, 13q31.3, 7q32, 16p13; genes CHD2, GABRA1 (~50% with PPR), SYNGAP1, NEXMIF, RORB (bridging generalized and occipital forms).
- EEG classification: Waltz 1992 types 1-4 (occipital spikes -> parieto-occipital with slow wave -> frontal spread -> generalized spike-wave); type 1 now considered normal. European extended classification (photic following at flash rate/harmonics; orbitofrontal photomyoclonus; posterior stimulus-dependent; posterior stimulus-independent limited/self-sustaining; generalized PPR limited/self-sustaining; activation of pre-existing focus). Grades 3-5 = PPR. SCORE simplified categories.
- Stimulation: provocative flashes 3-60 Hz, maximally 15-20 Hz; eyes closed or eye closure increases sensitivity (light passes through the lids); stimulator at least 1 J per flash, diffuse. Optimal photic driving frequency 16 ± 10 Hz in normals vs 8 Hz in patients with epilepsy (driving is not a PPR).
- Synchrony: during 14 Hz IPS in generalized photosensitive epilepsy, coherence 0-30 Hz unchanged but occipital gamma (>30 Hz) coherence increased; Parra et al.: gamma (30-120 Hz) phase synchrony enhanced just before PPR in 10 patients vs 8 controls. Gamma oscillations driven by the most provocative stimuli (Hermes et al., Curr Biol).
- Hazard thresholds (2005 panel): flash > 20 cd/m2, >= 10% of visual field, 3-60 Hz, >= 0.5 s; saturated red transitions especially provocative; patterns with >= 5 oscillating stripes (8 if drifting) > 50 cd/m2 for > 0.5 s.
- Imaging: structural MRI usually normal; DTI shows abnormal white matter (occipital, thalamic, corpus callosum); EEG-fMRI: PPR involves occipital -> parietal -> premotor/frontal cortex, thalamus only when the PPR precedes a GTCS. Photosensitive IGE: higher resting alpha power and reduced alpha-related BOLD decreases, altered pulvinar connectivity (Vaudano et al.).
- In-lab photic seizures: 1.4% of 1000 random EEGs; 31% of EEGs in generalized/photosensitive epilepsy; UK prospective 0.7% (GTCS 0.04%). One study: interictal spikes fell from 1.17 to 0.8 per min during 5-50 Hz flashes.
- Treatment: avoidance, monocular occlusion, blue/dark lenses (80% luminance reduction suppressed PPR in 77%). Valproate most effective; levetiracetam, lamotrigine, lacosamide, clobazam, brivaracetam, cenobamate; not phenytoin/carbamazepine. Photosensitivity model (PPR range before/after a drug) used in phase II drug development.

## Claims about criticality / dynamics and the evidence behind them
- Mechanistic statements (review level, not tested here): a large neural response (possibly failure of contrast gain control) is necessary but not sufficient; **synchronization** of the evoked activity is also necessary (drifting gratings give discomfort and large BOLD but no seizures, presumably because they do not synchronize).
- Occipital hyperexcitability: higher VEPs, lower phosphene thresholds with TMS, faster VEP recovery after rTMS, larger occipital gamma/HFO.
- The PPR is described as **stochastic**: probability depends on contrast, spatial frequency, size and position of the pattern; each hemisphere acts independently, and epileptiform activity appears when synchronized excitation exceeds a **critical area** of cortex that varies between people (Wilkins' work). This is a threshold/percolation-like picture, not a measured bifurcation.
- Computational visual-cortex models show "winner takes all" behaviour under strong stimulation when inhibition is impaired.
- No dynamical-systems analysis is performed in the review.

## Limitations and criticisms
- Stated: non-systematic; selection bias in EEG-lab prevalence; little controlled data; mechanisms "largely unknown".
- Own: wide prevalence ranges reflect method heterogeneity; mechanistic section relies on few small studies; claims on gamma synchrony come from zero-lag coherence/phase clustering on scalp EEG, exposed to volume conduction.

## Relevance to this project (context for the PS vs NPS IPS dataset and the 4 axes)
- Power axis: expect (a) photic following at the flash rate and harmonics in everyone (not a marker of PS), mostly occipital; (b) higher resting alpha in photosensitive IGE (Vaudano), so baseline alpha differences between PS and NPS are plausible and must be controlled before interpreting stimulation effects; (c) gamma enhancement as a candidate non-provocative PS marker; our `config_ips.py` limits analysis to 45 Hz (`FMAX_ANALYSIS`), so the high-gamma claims (>45 Hz, 30-120 Hz in Parra) are not testable on our data.
- Synchrony axis: the review states that synchronization is necessary for a PPR; but the reported evidence is zero-lag coherence. With our 5-ICA-component reconstruction, zero-lag measures (Kuramoto R, PLV) are inflated; test synchrony with wPLI/dwPLI/iCOH (`synchrony_criticality/lag_insensitive.py`) and report frequency-matched trains (15-20 Hz is the most provocative range).
- Avalanche and chaos axes: the "critical area" threshold picture and the stochastic nature of PPR give a natural interpretation for heavier-tailed event-size distributions or higher branching in PS during 15-20 Hz trains, but only as a hypothesis; the review provides no avalanche or Lyapunov data.
- Interpretation: PS vs NPS differences are expected to be stimulus-frequency- and region-dependent (occipital first, spread to parietal and frontal), so whole-head averages can dilute effects. Use the occipital ROI (`config_ips.OCCIPITAL_CHANNELS`). Frontal high-frequency activity during flashes can be photomyoclonic muscle artefact, which would inflate gamma power, complexity (LZC, MSE) and synchrony indices.
- Confounds to record per subject: age (peak at 11-20 y), sex, syndrome (JME vs absence), anti-seizure medication (valproate, levetiracetam suppress PPR range), eyes open/closed condition.

## Key equations / definitions
- PPR: epileptiform EEG response to IPS (spikes, spike-wave, slowing); grades 3-5 of the extended classification.
- Hazard criteria listed above (luminance, field fraction, frequency, duration).

## Related papers cited that we should know
- Waltz, Christen, Doose 1992: four PPR types (genetic study).
- Kasteleijn-Nolst Trenité et al. 2012 Epilepsia: European IPS algorithm (via the ILAE guideline link in the text).
- Parra et al. 2003 Brain: gamma phase clustering and photosensitivity.
- Hermes, Kasteleijn-Nolst Trenité, Winawer (Curr Biol): gamma oscillations and photosensitive epilepsy.
- Avanzini (review on gamma oscillations in photosensitivity).
- Vaudano et al. (EEG-fMRI of resting alpha in photosensitive IGE).
- Porciatti et al. 2000 Nat Neurosci (contrast gain control), cited via the gain-control statement.
- Wilkins (pattern-sensitive epilepsy, critical cortical area) - exact reference not legible in the extracted list.
