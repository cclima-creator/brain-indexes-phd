# Regional and global connectivity disturbances in focal epilepsy, related neurocognitive sequelae, and potential mechanistic underpinnings
- Englot DJ, Konrad PE, Morgan VL. 2016. Epilepsia 57(10):1546-1557. DOI: 10.1111/epi.13510. Source: PubMed Central PMC5056148 (full text incl. tables and figure captions)
- Type: review
- Read: full

## Question
What do resting-state structural and functional connectivity studies show in surgically remediable focal epilepsy (MTLE, focal neocortical epilepsy FNE), near the epileptogenic zone (EZ) and far from it, and how do these patterns relate to disease duration, cognition and outcome?

## Data and methods
Narrative review (PubMed "epilepsy connectivity" 1995-2015: 910 citations, ~48% in 2013-2015). Table 1 compares modalities (MEG, fMRI, ECoG, scalp EEG: scalp EEG has "low spatial resolution; signal degradation by skull and scalp"). Table 2 compares model-based (coherence, cross-correlation, phase synchrony) vs data-driven (PCA, ICA, clustering) methods; notes that zero-lag correlation "more likely to detect artifact or shared source connections".

## Main results (literature synthesis)
- Regional: most fMRI, MEG and ECoG studies find INCREASED connectivity in/around the EZ (ipsilateral mesial temporal structures, hippocampus-thalamus, frontal spiking seeds; MEG imaginary coherence elevated at spiking neocortex; ECoG coherence elevated up to several cm from the EZ in 6 patients). Some studies find decreases (hippocampus-DMN, bilateral mesial temporal). In an MEG study, higher alpha-band imaginary coherence at the resection site predicted seizure freedom.
- fMRI laterality of spike-correlated connectivity higher in seizure-free patients (Negishi 2011).
- Global: widespread DECREASES in distal networks (DMN, frontoparietal, sensorimotor, thalamocortical); MEG alpha imaginary coherence decreases in left/right MTLE (n = 18/12) and FNE (n = 17/14) vs controls (FDR p < 0.01); only longer duration and higher seizure frequency predicted larger decreases.
- Changes scale with disease duration (e.g. inter-hippocampal connectivity rises linearly after ~10 years; Granger laterality shifts) -> interpreted as consequences of seizures rather than predisposition.
- Rat flurothyl model: increased hippocampus-PFC coherence normalized by bumetanide along with seizure threshold.
- Interictal discharges alter DMN clustering and path length (fMRI + MEG, 26 children), a confound for "resting" connectivity.
- Mechanism proposal ("network inhibition hypothesis", Englot & Blumenfeld 2009): focal seizures recruit subcortical arousal structures, causing neocortical deactivation (slow waves, reduced CBF); repeated ictal inhibition may reorganize interictal thalamocortical connectivity.

## Claims about criticality / dynamics and the evidence behind them
- No criticality content. Dynamical claim: local hyperconnectivity may raise seizure propensity, distal hypoconnectivity may be damage or adaptive containment. Evidence is correlational and cross-sectional; directionality not established.

## Limitations and criticisms
- Stated: heterogeneous methods and EZ definitions; anti-epileptic drugs uncontrolled; need same-patient multimodal comparisons and pre/post surgery follow-up.
- Own: "increased vs decreased" connectivity counts mix estimators with very different sensitivity to common sources; no meta-analytic effect sizes.

## Relevance to this project
- Synchrony axis: supports using volume-conduction-robust measures (the MEG results that held used imaginary coherence; Table 2 warns about zero-lag correlation). Our 19-channel 5-ICA data need the same: `synchrony_criticality` lag-insensitive measures.
- PPR: photosensitive (often generalized) epilepsy differs from focal epilepsy, but two ideas transfer: (1) interictal discharges during "rest/IPS" epochs change connectivity, so PPR/IED epochs must be excluded or modelled separately when comparing PS vs NPS; (2) medication and disease duration are confounds of any PS vs NPS connectivity difference.
- "Local up, global down" is a pattern we could check: is posterior (occipital) coupling higher and long-range (occipito-frontal) coupling lower in PS vs NPS during IPS?

## Key equations / definitions
- Anatomic vs functional vs effective connectivity ("highways, traffic, direction of traffic").

## Related papers cited that we should know
- Englot et al. 2015 (MEG imaginary coherence, MTLE/FNE) - global connectivity decreases scale with duration and seizure frequency; regional increases predict outcome.
- Morgan et al. 2011 - progressive inter-hippocampal connectivity and Granger laterality with duration.
- Negishi et al. 2011 - fMRI connectivity laterality predicts surgical outcome.
- Englot & Blumenfeld 2009 - network inhibition hypothesis of impaired consciousness in focal seizures.
- Zaveri et al. - elevated interictal ECoG coherence near the EZ.
