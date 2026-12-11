# Virtual intracranial EEG signals reconstructed from MEG with potential for epilepsy surgery
- Cao M, Galvis D, Vogrin SJ, Woods WP, Vogrin S, Wang F, Woldman W, Terry JR, Peterson A, Plummer C, Cook MJ. 2022. Nature Communications 13:994. DOI: 10.1038/s41467-022-28640-x. Source: PubMed Central PMC8863890 (full main text and methods; Supplementary material not included).
- Type: method + empirical (retrospective proof of concept)
- Read: partial (main text and methods full; supplementary methods on beamformer, network model and volume conduction not available)

## Question
Can ictal MEG be source-reconstructed into "virtual iEEG" (ViEEG) arrays and fed to a dynamical network model with virtual resection to find a non-invasive "virtual ictogenic zone" (VIZ) that agrees with the resection, the iEEG seizure onset zone (SOZ) and the best source-localization solution?

## Data and methods
- 12 patients (7 M, 10-54 y, median 29) of 50 consecutive surgical candidates who had a seizure during 1 h simultaneous HD-EEG (72-94 ch) + MEG (Elekta Triux, 306 sensors); sleep-deprived and 12 h medication withheld. 9 MRI-normal, 3 complex lesions. 36 seizures; 25 reconstructable (11 excluded for muscle artefact / no identifiable ictal morphology). Follow-up 20-39 months (median 24); 6 seizure-free.
- tSSS (correlation limit 0.98, 10 s window); 1-100 Hz; seizures marked by two experts.
- ViEEG: grid/strip/depth-like virtual electrodes, 10 mm spacing, placed to cover all MEG source-localization (MSL) solutions and the resected lobe; LCMV beamformer; single-layer BEM. Fewer than ~500 virtual electrodes (100-300 nodes feasible for modelling).
- Functional networks: amplitude envelope correlation (AEC) and mutual information (MI), no leakage correction; surrogate-corrected thresholding.
- Model: generative dynamical network model (as Goodfellow et al. 2016 / Lopes et al.); node ictogenicity NI = change in fraction of time the network spends in the seizure state after removing a node (positive NI = removal reduces seizure likelihood). VIZ = nodes with significantly large positive NI (Mann-Whitney-Wilcoxon, Bonferroni-Holm); hotspot = top 20% NI; boundary = VIZ outline.
- Blinding: the analyst defining ViEEG and the modeller were blinded to outcome, resection, iEEG and ESL.
- Stats: mixed-effects logistic regression at node level (odds ratios, 95% CI, AIC/BIC); precision (hotspot) and recall (boundary); F-score.

## Main results
- ViEEG shows recognizable ictal rhythms in deep structures (e.g. anterior hippocampus/basal temporal in Patient 5, concordant with iEEG SOZ).
- AEC-VIZ and MI-VIZ significantly predict the resection margin, iEEG SOZ and the earliest source-localization solution (ORs > 1, values in Fig. 3; exact numbers in supplementary tables); less predictive of mid/late MSL (propagation).
- MI-VIZ: median F-score 0.75 for EZ in seizure-free patients; MI-VIZ better than AEC-VIZ for resection (lower AIC/BIC), AEC hotspots better for iEEG SOZ.
- MI-VIZ from MEG alone predicted the early-ESL (HD-EEG) solution in 3/5 patients whose earliest solution was EEG-based.
- All 6 non-seizure-free patients had at least one VIZ hotspot node outside the resection.
- VIZ varies across seizures of the same patient (Patient 12: only seizure 1 MI-VIZ matched).

## Claims about criticality / dynamics and the evidence behind them
- Claim: network structure inferred from ictal activity + a phenomenological bistable node model identifies regions that drive network ictogenicity. Evidence: retrospective concordance in 12 patients / 25 seizures; model is "phenomenological", explicitly a statistical biomarker, not a mechanism.

## Limitations and criticisms
- Stated: ictal only; small heterogeneous retrospective cohort; no leakage correction; gyral crowns poorly seen by MEG; VIZ extent larger than EZ; seizure-to-seizure variability not integrated; eloquent cortex ignored.
- Own: ViEEG placement used prior knowledge of the resected lobe (partial circularity); 11/36 seizures discarded; node-level mixed models with spatially autocorrelated neighbours inflate significance; no comparison against a simple "highest ictal power" localizer.

## Relevance to this project
- Our data are scalp EEG with ~19 channels: virtual sensors at 10 mm spacing are impossible; even HD-EEG was judged more distorted than MEG for this reconstruction. The transferable part is the logic of NI/virtual resection on a small network: with 5 ICA components one could at most compute a component-level "ictogenicity" of the PPR network (which component's removal most reduces model seizure time), a coarse but honest analogue.
- PPR is evoked, not spontaneous: IPS gives many repeatable trials (unlike rare MEG seizures), which is an advantage for the seizure-to-seizure variability problem highlighted here.
- Synchrony axis: they deliberately skipped leakage correction because the goal was a biomarker; for our PS vs NPS mechanistic claims we cannot do that.

## Key equations / definitions
- NI(node i) = [T_seizure(full network) - T_seizure(network without i)] / T_seizure(full network) (fraction of simulated time in seizure state; positive = ictogenic).
- VIZ hotspot = top 20% NI nodes; boundary = outer edge of significant-NI set; F = harmonic mean of hotspot precision and boundary recall.

## Related papers cited that we should know
- Plummer et al. (ref. 36) - simultaneous HD-EEG/MEG ictal source localization; earliest solution best predicts EZ.
- Goodfellow et al. 2016 - original node ictogenicity framework on iEEG.
- Lopes et al. 2020 - scalp EEG source-space network model (lateralization).
- Sohrabpour et al. - ictal HD-EEG connectivity imaging comparable to source localization.
- Ding et al. - first reconstruction of ictal EEG source signals with causal interactions.
