# Connectomics and epilepsy
- Engel J Jr, Thompson PM, Stern JM, Staba RJ, Bragin A, Mody I. 2013. Current Opinion in Neurology 26(2):186-194. DOI: 10.1097/WCO.0b013e32835ee5b8. Source: PubMed Central PMC4064674 (full text; reference list not in the PMC text). Note: the reading list gives "Engel, Stern, Bragin & Mody"; the PMC author list was not returned by the tool, so check the full author list on the article.
- Type: review
- Read: full

## Question
How can connectomics (structural and functional connectivity at whole-brain and local-circuit levels) be applied to epilepsy, given that seizures reflect abnormal synchronization that exists only at the network level?

## Data and methods
Narrative review of: diffusion MRI tractography and connectivity matrices (+ graph metrics); resting fMRI (seed-based vs spatial ICA); scalp and intracranial EEG functional connectivity (cross-correlation, coherence, mutual information, phase synchronization, information flow) and EEG graphs; local-circuit tools (microelectrodes, opto-fMRI, Ca2+ imaging, genetically encoded Ca2+ indicators, voltage imaging).

## Main results (as summarized from the literature)
- Structural: JME (Vollmar et al., n = 29) shows altered microstructural connectivity of mesial frontal regions (possible substrate of "cognitive triggering" of myoclonic seizures); MTLE with hippocampal sclerosis (Bonilha et al., n = 12) shows reduced temporal fiber density and abnormal clustering, efficiency and degree in ipsilateral insula, superior temporal cortex and thalamus; rat focal model shows white matter damage far beyond the focus (Otte et al.); cerebellar fiber integrity reduced in IGE (Li et al.).
- fMRI in unilateral MTLE: reduced connectivity of ipsilateral hippocampus/amygdala to contralateral anterior temporal lobe, ventromesial prefrontal cortex and DMN; disturbances are enduring, independent of seizure timing and extend beyond the epileptogenic region.
- EEG: functional connectivity is frequency-dependent and depends on region, SOZ location and epilepsy type; EEG graphs show more regular (lattice-like) networks in epilepsy; graph construction depends on number/location/density of electrodes, reference and connectivity rules. A modelling study suggests structural alterations are not needed for seizure-like activity.
- Local circuit: an LFP microelectrode samples about a 140 μm radius sphere; Ca2+ indicators are slow and miss subthreshold events; voltage imaging is limited to the membrane.

## Claims about criticality / dynamics and the evidence behind them
- Claim: epileptogenesis and ictogenesis are "emergent properties" of aberrant connections. Supported by association studies (group differences), not by causal or dynamical evidence. No criticality content.

## Limitations and criticisms
- Stated: diffusion MRI sees only large bundles (~2 mm); seed-based fMRI biased by seed choice; EEG graphs sensitive to montage and reference.
- Own: largely speculative program; no discussion of volume conduction in scalp EEG connectivity; "more regular networks" findings depend on thresholding and network density, which are not discussed.

## Relevance to this project
- Synchrony axis: explicit reminder that EEG graph metrics depend on reference and electrode density: with ~19 channels and 5-ICA reconstruction our graphs are heavily constrained; report the reference and use lag-insensitive estimators.
- PPR: JME (often photosensitive) connectivity findings in mesial frontal regions suggest that PPR propensity may involve fronto-occipital interactions, not only occipital excitability; scalp EEG can at best look at posterior-anterior coupling at component level.
- "Enduring interictal network abnormality" is the conceptual justification for comparing PS vs NPS at rest/IPS without PPR.

## Key equations / definitions
- Epileptogenesis = development of the epileptic condition; epileptogenicity/ictogenesis = capacity to generate spontaneous seizures.

## Related papers cited that we should know
- Vollmar et al. (JME, DTI + fMRI, n = 29) - mesial frontal microstructural connectivity changes.
- Bonilha et al. (MTLE, n = 12) - limbic network reorganization from structural connectomes.
- Otte et al. (rat focal epilepsy DTI) - widespread white matter impairment.
