# Dynamical Network Models From EEG and MEG for Epilepsy Surgery - A Quantitative Approach
- Cao M, Vogrin SJ, Peterson ADH, Woods W, Cook MJ, Plummer C. 2022. Frontiers in Neurology 13:837893. DOI: 10.3389/fneur.2022.837893. Source: PubMed Central PMC9001937 (full text incl. tables).
- Type: review
- Read: full

## Question
What is the state of network analysis and dynamical network models (from iEEG, and increasingly from non-invasive EEG/MEG source space) for localizing the epileptogenic zone (EZ) and predicting surgical outcome?

## Data and methods
Narrative review with a generic workflow (Fig. 1): preprocess EEG/MEG -> individual head model -> inverse solution -> source signals -> functional network -> node dynamics (neural mass, theta, Epileptor) -> simulate transitions (noise, stimulation, parameter change) -> probability map of ictogenic regions -> compare with resection and outcome. Tables: graph metrics and their requirements (Table 1), network-analysis studies (Table 2, n = 1 to 36 patients), modality x source/sensor matrix (Table 3), network-model studies (Table 4).

## Main results (synthesis)
- Surgery success 30-70% (~50% in a multicentre study); operated:eligible ratio 1:25-50; iEEG is "not a true gold standard" (sampling, subjectivity).
- Interictal EEG/MEG studies usually show global connectivity INCREASES vs controls while fMRI shows DECREASES (modality-dependent); graph metric results conflict (clustering and path length both up and down across studies).
- Thresholding: fixed thresholds bias across brain states; proportional thresholding helps but dominant edges may be artifacts; null models should preserve degree distribution/modularity.
- Volume conduction: mixing is linear and zero-lag, so lag-based measures help, but a cited comparison shows no technique guarantees removal of spurious connections and some remove real ones; for biomarkers some argue it matters less.
- Four model families for surgery: Virtual Epileptic Patient (Epileptor + structural connectome), virtual cortical resection (synchronizability via master stability function + control centrality; nodes controlling secondary generalization often lie outside the SOZ), Goodfellow/Lopes ictogenicity (Wendling or theta nodes on ictal FC; calibrate so the network spends 50% of time seizing; remove nodes that reduce seizure time; rich-club disruption; SOZ may not equal EZ in multifocal cases), Sinha et al. (similar).
- Non-invasive extension: Lopes et al. (15 patients, scalp EEG source space, minimum norm + theta model) gives lateralization with modest spatial resolution; Fig. 2 shows MEG "virtual iEEG" + theta model concordant with resection in 2 Engel I patients.
- All studies retrospective and small; prospective trials lacking.

## Claims about criticality / dynamics and the evidence behind them
- Claim: seizures are transitions (bifurcation or noise-driven) of a network whose structure matters more than single-node dynamics (Goodfellow framework: same node dynamics everywhere, topology decides). Evidence: retrospective model-outcome correlations in n = 16-28 cohorts.
- Synchronizability (eigen-spectrum of the network Laplacian) used as a stability measure; pre-seizure synchronizability predicts secondary generalization (Khambhati).

## Limitations and criticisms
- Stated: field spread and leakage limit spatial resolution; dependence on clean ictal/interictal signals; unverified model assumptions; no pathology specificity; small retrospective cohorts.
- Own: Table 4 conflates studies with very different validation levels; the "50% time seizing" calibration is arbitrary; whole-brain modelling "rendering iEEG obsolete" is aspirational.

## Relevance to this project
- Synchrony axis: confirms (with citations) that no leakage correction guarantees removal of spurious coupling; for our 19 channels after 5-ICA reconstruction even source projection cannot help much. If we compute any network/BNI-like index, use lag-insensitive FC and test against volume-conduction-aware surrogates (e.g. mixing-preserving surrogates).
- PPR: the Goodfellow/Lopes BNI pipeline on scalp EEG source space (Lopes 2020) is the closest existing method to a "model-based photosensitivity index"; it only achieved lateralization with ~standard-montage EEG, so a node-level map from our data is unrealistic; a global network ictogenicity (BNI) under IPS vs baseline is the plausible target.
- The modality-dependent sign of connectivity changes (EEG up, fMRI down) warns against generalizing scalp-EEG synchrony findings in PS vs NPS to "hyper- or hypo-connectivity" claims.

## Key equations / definitions
- Synchronizability: from the eigenvalue spectrum of the coupling matrix (master stability function); control centrality = change in synchronizability when a node is virtually removed.
- Node ictogenicity (NI): relative change in network seizure time after virtual removal of a node (Goodfellow et al.).

## Related papers cited that we should know
- Goodfellow et al. 2016 (Sci Rep) - BNI/NI predicts surgical outcome (in our list, #70).
- Khambhati et al. 2016 - virtual cortical resection, push-pull regulation of secondary generalization.
- Kini et al. 2019 - synchronizing nodes should be resected (in our list, #67).
- Lopes et al. 2020 (Clin Neurophysiol) - scalp EEG source-space network model (in our list, #83).
- Jiang et al. - cross-frequency push-pull dynamics, 24 patients.
- Sohrabpour et al. - EEG source-space network analysis predicting EZ (36 patients).
