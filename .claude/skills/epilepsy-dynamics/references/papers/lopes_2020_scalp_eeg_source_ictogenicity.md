# Computational modelling in source space from scalp EEG to inform presurgical evaluation of epilepsy
- Lopes MA, Junges L, Tait L, Terry JR, Abela E, Richardson MP, Goodfellow M. 2020. Clinical Neurophysiology 131(1):225-234. DOI: 10.1016/j.clinph.2019.10.027. Source: PubMed Central PMC6941468 (full text; Supplementary Fig. 1 and Table 1 not included). Authors verified against PubMed record PMID 31812920.
- Type: retrospective methods study (scalp EEG source networks + theta-model node ictogenicity)
- Read: full (main text; supplementary not available)

## Question
Can the node-ictogenicity (NI) framework, so far applied to intracranial EEG networks, be applied to source-reconstructed 19-channel scalp EEG seizures to lateralize the epileptogenic hemisphere and help plan intracranial implantation?

## Data and methods
- 15 patients from the EPILEPSIAE database with scalp + intracranial EEG, surgery and ≥ 12 months follow-up; 10 good outcome (Engel Ia/Ib), 5 poor (IIa/IIIa); mostly temporal lobe; 5 bilaterally implanted.
- Up to 5 seizures each (≥ 16 s long, ≥ 1 h apart): 62 seizures, mean duration 102.9 ± 52.5 s. Standard 10-20 scalp EEG, resampled to 256 Hz, 1-25 Hz band-pass.
- Source mapping: template MNI head (ICBM152), 3-layer BEM, 8004 cortical sources normal to the surface, eLORETA (FieldTrip). 15 Desikan-Killiany ROIs chosen from default-mode, salience and frontoparietal control networks, with midline ROIs merged across hemispheres (5 of 15 are midline). ROI time series = first principal component of its voxels.
- Networks: 16-s non-overlapping segments; PLV via Hilbert phase; edges kept only if above the 95th percentile of 99 IAAFT surrogates; weighted.
- Model: theta-model phase oscillator per node with noise (I_0 = -1.2, σ = 0.6), coupling through the PLV matrix; global coupling K set so BNI = 0.5; NI = relative drop in BNI when a node is removed.
- Lateralization: highest-NI ROI per segment → per seizure → consensus across seizures; ties across hemispheres = inconclusive. Classified as concordant/discordant/inconclusive relative to the operated side and judged "useful" by outcome.

## Main results
- Good outcome (n = 10): 6 concordant, 2 discordant, 2 inconclusive. Poor outcome (n = 5): 1 concordant, 2 discordant, 2 inconclusive.
- "Potentially useful" in 12/15 (concordant in good outcome, discordant or inconclusive in poor outcome, and inconclusive in good outcome counted as useful): binomial p = 0.02.
- All 4 inconclusive cases had unilateral implantation; framework concordant in 3 of 4 good-outcome bilateral implants, suggesting bilateral implantation might have been avoided.

## Claims about criticality / dynamics and the evidence behind them
- Seizures modelled as noise-driven escapes across a SNIC threshold in a network of excitable phase oscillators; network ictogenicity is the fraction of time spent in the rotating state. The dynamics are not fitted to EEG; the EEG only supplies the coupling matrix. Evidence for the mechanism is inherited from prior iEEG work (Goodfellow 2016, Lopes 2017).
- No criticality claim.

## Limitations and criticisms
- Small sample; the "useful in 12/15" criterion is generous (it counts inconclusive results as useful in both outcome groups), so the binomial test against a random predictor is weak evidence.
- PLV on eLORETA source time series without leakage correction: neighbouring and homologous ROIs share signal, so network structure partly reflects the inverse solution and head geometry, not coupling. The authors do not discuss this.
- Template head model; 19 channels; one third of ROIs are midline and uninformative for laterality; ROI set biased toward temporal epilepsy (acknowledged).
- Seizure segments include artefact-prone ictal scalp EEG; only 1-25 Hz used.
- BNI = 0.5 calibration and model parameters fixed from previous papers, not tuned to scalp data.
- The channel list in the methods names 21 labels (including T1/T2) while stating 19 standard channels.

## Relevance to this project
- Closest methodological precedent to our setting: ~19-channel clinical scalp EEG, source mapping with eLORETA, a small ROI set, phase-based FC, then a model of ictogenicity. It shows the ceiling: hemisphere-level lateralization, not regional localization (the authors explicitly say 19-channel source mapping lacks the resolution for that).
- For PPR under IPS the relevant contrast is posterior vs anterior and PS vs NPS, not left vs right; a 15-ROI attention-network set would miss visual cortex entirely. Any adaptation must add occipital/visual ROIs.
- Our data are 5-ICA reconstructed (rank ~5). eLORETA on rank-deficient data plus PLV on 15 ROIs would yield largely redundant ROI signals; an NI analysis would then mostly reflect the ICA mixing. Safer to compute FC on independent components or a handful of ROIs and use a leakage-robust measure (e.g., imaginary coherency, wPLI, orthogonalized envelopes), then test against IAAFT surrogates as they did.
- The IAAFT-surrogate edge thresholding is directly reusable for our FC pipeline; during IPS, surrogates must also preserve the shared flicker drive (otherwise SSVEP-locked phase coupling will pass as "significant").
- BNI/NI from scalp networks could, in principle, be compared between PS and NPS (higher BNI at fixed K = more ictogenic topology), but the arbitrary BNI = 0.5 calibration per network removes absolute differences; one would need a common K across groups.

## Key equations / definitions
- PLV_ij = |(1/N_s) Σ_k exp(i Δφ_ij(t_k))|, N_s = 4096 (16 s at 256 Hz).
- dθ_i/dt = (1 − cos θ_i) + (1 + cos θ_i) I_i(t); I_i = I_0 + ξ_i(t) + (K/N) Σ_j a_ji [1 − cos(θ_j − θ_s)]; SNIC at I = 0.
- BNI = (1/N) Σ_i t_sz^(i)/T; NI^(i) = (BNI_pre − BNI_post^(i))/BNI_pre; K chosen so BNI_pre = 0.5.

## Related papers cited that we should know
- Goodfellow et al. 2016 (NI on iEEG networks, outcome prediction in 16 patients).
- Lopes et al. 2017, 2018, 2019 (theta-model ictogenicity framework; Lopes 2018 already has a note in this folder).
- Petkov et al. 2014 (BNI definition).
- Pascual-Marqui 2007, 2009, 2011 (eLORETA and its use for phase synchronization).
- Verhoeven et al. 2018; Caparos et al. 2006 (data-driven scalp EEG lateralization).
- Coito et al. 2016 (connectivity from interictal discharges).
