# Virtual epileptic patient brain modeling: Relationships with seizure onset and surgical outcome
- Makhalova J, Medina Villalon S, Wang H, Giusiano B, Woodman M, Bénar C, Guye M, Jirsa V, Bartolomei F. 2022. Epilepsia 63(8):1942-1955. DOI: 10.1111/epi.17310. Source: PubMed Central PMC9543509 (full text; Appendix S1 with VEP workflow details and Table S1 not included). Authors verified against PubMed record PMID 35604575.
- Type: retrospective clinical validation of a personalized whole-brain model (VEP)
- Read: partial (main text full; Appendix S1 with model inversion details not available)

## Question
Does the Virtual Epileptic Patient (VEP) pipeline identify the same epileptogenic regions as clinicians using SEEG and the Epileptogenicity Index (EI), and does resection of VEP-defined regions relate to surgical outcome?

## Data and methods
- 53 drug-resistant focal epilepsy patients (Marseille), SEEG + 3D T1 + diffusion MRI; 28 operated (Engel I 14, II 4, III 6, IV 4). EZ temporal in 20, temporal-plus or extratemporal in 33; 64% MRI-lesional.
- VEP: 162-region VEP atlas, tractography connectome (MRtrix3, 15 million streamlines), Epileptor neural mass at each node, SEEG forward model via a distance-based gain matrix. Bayesian inversion fits the smoothed high-passed SEEG power envelope (interictal-to-ictal transition onwards). Prior from SEEG spectral content in 52 bands (10-110 Hz) weighted by onset delay, projected onto sources by distance. Output: per-region epileptogenicity value (EV); EV > 0.5 = epileptogenic (EZ_VEP).
- Reference: clinicians' EZ network (EZ_C) = regions with EI >= 0.4; propagation zone 0.1 < EI < 0.4 with sustained discharge.
- Precision/recall of EZ_VEP vs EZ_C; region resected if >= 50% removed; Wilcoxon tests between seizure-free and non-seizure-free.

## Main results
- 198 VEP-epileptogenic regions (3.74 ± 2.2 per patient). 84 (42%) not epileptogenic clinically: 25 not sampled by SEEG, 28 in the propagation zone, 31 non-involved.
- Whole cohort: precision 0.64, recall 0.44. Recall better in MRI-negative (0.54) than lesional (0.38) and in temporal (0.50) than temporal-plus (0.32), p < 0.05.
- Operated: precision 0.77 seizure-free vs 0.63 not (p = 0.09); recall 0.57 vs 0.54.
- Fraction of EZ resected higher in seizure-free patients for both EZ_C (0.92 vs 0.67) and EZ_VEP (0.91 vs 0.55), p < 0.01. Non-resected VEP-only regions: 1.64 ± 1.55 (not seizure-free) vs 0.07 ± 0.27 (seizure-free), p < 0.01.
- Of 11 seizure-free patients with full EZ_VEP resection, 4 had EZ_VEP smaller than EZ_C; the regions VEP missed all contained MRI-visible lesions.

## Claims about criticality / dynamics and the evidence behind them
- Claim: a whole-brain Epileptor network fitted to SEEG estimates epileptogenicity at source level, including unsampled regions. Evidence: moderate agreement with EI-based clinical labels and outcome association. The dynamics themselves (Epileptor slow variable, excitability parameter) are not examined; the paper treats the model as an inference tool.
- Claim that VEP-only regions are truly epileptogenic rests on the outcome association and one case corroborated by MEG/high-density EEG; the authors note they may also be false positives or propagation hubs.

## Limitations and criticisms
- Retrospective; the reference standard (EI + visual analysis) is itself imperfect, and the prior is derived from the same SEEG, so the comparison is not independent.
- Modest recall (0.44); misses lesional regions. Outcome precision difference not significant.
- Atlas fails with distorted anatomy; hypothalamus and heterotopias not included. One node per region ignores dipole orientation, so deep cortical and adjacent subcortical sources can be confused in the gain matrix.
- Details of inversion (Appendix S1) not in main text; the prospective EPINOV trial (NCT03643016) is the real test.

## Relevance to this project
- The PPR is not studied and is generally a generalized/occipital evoked phenomenon in patients who are not surgical candidates, so VEP's EZ-localization aim does not apply directly.
- The authors list non-invasive data fitting as a future direction and stress the source-to-sensor mapping problem even for SEEG. With 19 scalp channels, volume conduction and our 5-ICA reconstruction, a 162-node Epileptor inversion is far beyond the information in our data; a few-node model on occipital/frontal components is the realistic ceiling.
- Methodological lesson: priors built from the same signal as the fit inflate apparent agreement; if we fit any model to IPS EEG, keep feature extraction for the prior separate from the fitted data.

## Key equations / definitions
- Epileptogenicity value (EV): posterior estimate of each region's Epileptor excitability parameter; EV > 0.5 defines EZ_VEP.
- EZ_C: EI >= 0.4; propagation zone: 0.1 < EI < 0.4 with sustained discharge.
- Precision = |EZ_VEP ∩ EZ_C| / |EZ_VEP|; recall = |EZ_VEP ∩ EZ_C| / |EZ_C|.

## Related papers cited that we should know
- Bartolomei et al. (Ref. 13) - Epileptogenicity Index.
- Proix et al. (Ref. 29) - VEP pilot predicting seizure propagation.
- Ref. 31 - the VEP workflow paper; Ref. 35 - the Epileptor; Ref. 33 - VEP atlas.
- Ref. 25 - neural fragility (sensor-space model-based alternative).
