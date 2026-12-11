# Photosensitive epilepsy is associated with reduced inhibition of alpha rhythm generating networks
- Vaudano AE, Ruggieri A, Avanzini P, Gessaroli G, Cantalupo G, Coppola A, Sisodiya SM, Meletti S (2017). Brain 140:981-997. DOI: 10.1093/brain/awx009. Source: Undermind open-access PDF (workspace "PPR photosensitivity – reading", cite key Vau17); not on the author's Drive. Commentary: Hamandi (doi 10.1093/awx049).
- Type: empirical (EEG-fMRI, resting state, eyes closed)
- Read: full (main text, Table 1-2, figure captions; supplementary not available)

## Question
Is the network generating the resting posterior alpha rhythm different in photosensitive generalized epilepsy, at rest and without any stimulus or paroxysm?

## Data and methods
- Retrospective selection from 260 EEG-fMRI patients (2008-2015). Inclusion: > 16 y, normal 3T MRI, good 10-min eyes-closed resting fMRI, no sleep, < 2 spikes/min.
- Groups (age/sex matched): GGE PS+ n = 16 (25 ± 10 y; 12 EMA/Jeavons + 4 JME; all with generalized PPR = Waltz type III-IV on a 32-channel IPS EEG within 3 months; all PPR with eyelid flickering); GGE PS- n = 13 (JAE, GGE-TC only); focal non-lesional n = 15; healthy controls n = 16. Valproate in 9/16, 8/13, 4/15 (dose similar).
- EEG: 32-channel MR-compatible, FCz reference, 5 kHz, 0.15-269.5 Hz; gradient + pulse artefact correction; downsample 250 Hz; 1-70 Hz band-pass; spline interpolation of bad channels.
- ICA (30 components from 30 channels); epileptiform ICs removed; IED periods interpolated (< 5% of data). One medial-posterior alpha IC per subject (alpha peak + medial-posterior topography). Power in 3-s epochs (= TR), Hanning, 50% overlap, FFT, relative power 7.5-12.5 Hz, 0.1-Hz resolution. Out-of-scanner 10-min EEG used for validation.
- fMRI: 3T Philips, TR 3 s, 200 volumes, 4-mm voxels; SPM8; alpha power convolved with HRF as regressor; 24 motion regressors + video-detected movements. Second level: full factorial 4-group ANOVA with age and sex covariates; FWE or FDR P < 0.05; non-parametric check with AFNI 3dClustSim (ACF; voxel P < 0.001, cluster >= 210 voxels).
- Seed functional connectivity: pulvinar (negative alpha correlate) and mediodorsal thalamus (positive correlate), 5-mm spheres, with GM/WM/CSF nuisance.

## Main results
- Individual alpha frequency: no group differences. Alpha POWER: higher in GGE PS+ than controls and other epilepsies (P < 0.01), inside and outside the scanner (scanner reduced alpha power by ~30% in all groups).
- Whole sample (n = 60): alpha correlated positively with dorsal cingulate and medial thalamus; negatively with occipital, parietal, premotor/motor, temporal cortex, posterior thalamus (pulvinar, not LGN), basal ganglia, brainstem.
- GGE PS+ vs all others: reduced alpha-BOLD anticorrelation (relatively increased BOLD) in pre/postcentral gyri, SMA, insula, precuneus, temporal (BA 20-22) and occipital (BA 18-19) cortex; occipital BA 18-19 deactivation absent in PS+. Survives non-parametric correction (Z ~3-4).
- Connectivity: mediodorsal thalamus-orbitofrontal cortex increased in PS+; pulvinar-basal ganglia/ACC/DLPFC/parietal increased; pulvinar-somatosensory and visual cortex decreased (PS+ vs controls).

## Claims about criticality / dynamics and the evidence behind them
- Claim: photosensitivity is an "enduring propensity" of a thalamo-cortical system indexed by resting alpha: less alpha-related inhibition of visual and sensorimotor cortex at rest (visuo-motor hyperexcitability) -> substrate of myoclonic PPR. Evidence: correlational BOLD-alpha coupling; no causal test.
- "System epilepsy" concept; supports the "alpha generator dysfunction" idea (see book note ch. 2).

## Limitations and criticisms
- Small groups; ~70% of PS+ are EMA (Jeavons), so results may be EMA-specific (CHD2 link). Only alpha analysed (no gamma, theta, delta). Correlation, not causality. Retrospective selection; drugs (VPA lowers rhythm power, though balanced across groups).
- Own: higher alpha power in PS+ could partly reflect eye-closure-related alpha enhancement typical of EMA; EEG inside scanner has reduced SNR.

## Relevance to this project
- Power axis, resting/eyes-closed epochs: predicts higher posterior alpha power in PS than NPS with unchanged peak frequency. A direct, cheap check of the PS/NPS labels in our data (if the predicted alpha difference is absent, either the labels or the syndrome mix differ). Report individual alpha frequency and posterior alpha power separately.
- Methodological parallel: they also used ICA and chose a single posterior alpha component - our signals are rebuilt from 5 ICA components; check which of our 5 components carries posterior alpha and whether the same component also carries the photic driving / PPR. With only 5 components, alpha, driving and PPR may be mixed in one component, which would couple Power and Synchrony artificially.
- Synchrony axis: occipito-frontal (visuo-motor) coupling at rest predicted to be altered in PS; scalp phase synchrony between O and C/F channels with volume conduction control (imaginary coherence/wPLI) is the comparable measure.
- Avalanches/Chaos: no direct data; reduced alpha-related inhibition suggests less effective "gating", i.e. larger propagation of activity from occipital to motor areas.
- Our group thresholds 1.7 SD (PS) / 1.9 SD (NPS) in photosensitive/config_ips_avalan.py: if PS have higher alpha power, the SD itself is larger in PS; thresholds in SD units already normalise for this, so using different SD multipliers per group adds a second, unexplained difference - avoid.

## Key equations / definitions
- Alpha regressor = integrated 7.5-12.5 Hz power of the posterior alpha IC per 3-s epoch, convolved with the canonical HRF.

## Related papers cited that we should know
- Moeller et al. 2009 (EEG-fMRI of the PPR: parietal and premotor activation, BOLD changes before the PPR); Bartolini et al. 2014.
- Vaudano et al. 2014 - BOLD response to eye closure in Jeavons syndrome; pulvinar grey matter changes.
- Strigaro et al. 2012, 2015; Brigo et al. 2013 - TMS/VEP visual cortex hyperexcitability; Groppa et al. 2008; Siniatchkin et al. 2007 (TMS in healthy PPR subjects).
- Varotto et al. 2012; Moeller et al. 2013 - EEG connectivity at rest and during PPR (posterior-frontal coupling).
- Porciatti et al. 2000 - lack of contrast gain control (note in this folder).
- Wilkins et al. 2004 - critical neuronal population in occipital cortex.
- Liu et al. 2012 - thalamic nuclei positively and negatively correlated with alpha.
