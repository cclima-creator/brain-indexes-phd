# Elevated ictal brain network ictogenicity enables prediction of optimal seizure control
- Lopes MA, Richardson MP, Abela E, Rummel C, Schindler K, Goodfellow M, Terry JR. 2018. Frontiers in Neurology 9:98. DOI: 10.3389/fneur.2018.00098. Source: PubMed Central PMC5837986 (full text XML)
- Type: model applied to empirical iEEG (method)
- Read: full main text; supplementary (Table S1, Figs S1-S3) not available

## Question
Functional connectivity (FC) changes across the peri-ictal period. How does brain network ictogenicity (BNI) computed from FC evolve before, during and after seizures, and does it tell us when FC is a good representation of the ictogenic network (and therefore when model-based surgery predictions can be trusted)?

## Data and methods
- 16 patients (Inselspital Bern; 11 F, mean age 31, median follow-up 3 years), grid/strip/depth electrodes; Engel outcome.
- Two peri-ictal epochs per patient: 3 min pre-ictal + seizure + 3 min post-ictal (marked by an epileptologist).
- Preprocessing: downsample to 512 Hz, re-reference to the median of artifact-free channels, band-pass 0.5-120 Hz, notch 48-52 Hz.
- FC: 8 s segments separated by 1 s gaps; 10 univariate IAAFT surrogates per segment; each segment split in 10 subsegments of 2 s; Pearson zero-lag correlation ρ; Mann-Whitney U test of ρ_0 vs ρ_surr with Bonferroni-Holm; surrogate-corrected C = s (ρ_0 - ρ_surr)/(1 - ρ_surr), s = 1 if significant else 0. Robustness: nonlinear h^2 index with the same correction.
- Node model: theta neuron (normal form of SNIC): dθ_j/dt = (1 - cos θ_j) + (1 + cos θ_j) I_j(t), I_j = I_0 + ξ_j(t) + (K/N) Σ a_ij [1 - cos(θ_i - θ_i^s)]; fixed point = normal, limit cycle (spiking) = seizure.
- BNI* = mean fraction of time nodes spend spiking (4 x 10^6 time steps); BNI = integral of BNI*(K) over [K1, K2] chosen so BNI* spans 0-1; normalized by the max in each epoch; ictal period rescaled to 10 BNI values.
- Surgery: ΔBNI = (BNI_pre - BNI_post)/BNI_pre after removing the resected nodes (from pre/post MRI coregistration); taken from Goodfellow et al. 2016 (Wendling model, mutual-information FC from the first half of seizures), BNI_pre set to 0.5.
- Stats: Kruskal-Wallis (group), one-tailed Mann-Whitney per patient (ictal > pre-ictal), chi-square vs 10,000 random classifications, ROC AUC compared by all half-group splits.

## Main results
- Group: BNI higher ictally than pre/post-ictally (p < 0.001); sharp rise at onset; stays high about 1 min into the post-ictal period (not with h^2 FC). Robust to coupling choice.
- Individuals: 8/16 show elevated ictal BNI in both seizures; 8/16 inconsistent.
- Elevated ictal BNI relates to outcome (p = 0.049): 5/6 Engel I patients show it; 4/5 Engel IV do not.
- In the 8 consistent patients ΔBNI separates good vs poor outcome perfectly (AUC = 1); in the 8 inconsistent, AUC = 0.87 with 2 misclassified (Engel II with low ΔBNI, Engel IV with high ΔBNI); difference p < 0.001 (half-split distributions).

## Claims about criticality / dynamics and the evidence behind them
- Claim: elevated ictal BNI indicates that the electrodes and FC method capture the ictogenic network; it is "sufficient but not necessary" for good model predictions. Evidence: one cohort of 16, borderline p = 0.049, AUC on 8 vs 8.
- The seizure transition is assumed to be a SNIC (saddle-node on invariant circle) in each node; noise drives excursions; they note Sinha et al. used a subcritical Hopf and that the choice is an untested assumption.

## Limitations and criticisms
- Stated: assumes an ictogenic network exists and is sampled by electrodes; model choice (SNIC); no post-surgical plasticity.
- Own: very small n, many analytic choices (K interval, normalization per epoch, IAAFT), borderline significance; circularity risk: outcome classes and "consistent BNI" are both related to good sampling of the SOZ, and the ΔBNI values were already computed in the same cohort (Goodfellow 2016). Ictal FC increase is partly an amplitude/rhythmicity effect (zero-lag correlation rises with large synchronous ictal rhythms and common reference); IAAFT surrogates are univariate so they test linear cross-correlation against independence, not against volume conduction. AUC comparisons on 8 patients are fragile.

## Relevance to this project
- Axis: Synchrony (zero-lag correlation networks, surrogate correction), Chaos/criticality (escape to limit cycle via SNIC).
- PPR: the analog is to compute BNI from scalp EEG FC before IPS, during IPS without PPR, and during PPR in PS patients: does FC during the PPR give higher BNI (as ictal FC does here)? Expect yes trivially because PPR is a high-amplitude generalized/posterior discharge; a stronger test is whether pre-PPR IPS epochs already show higher BNI than matched NPS IPS epochs.
- EEG constraints: zero-lag Pearson correlation on 19 scalp channels after a 5-ICA reconstruction will be dominated by source mixing and the AC-coupled common reference; their surrogate correction (IAAFT, s-thresholding) does not remove it. Use lag-insensitive FC (`synchrony_criticality/lag_insensitive.py`) or source-level FC; also IPS-locked SSVEP inflates correlations at the flash frequency and harmonics.
- Copy: the surrogate-corrected FC formula and K-integrated BNI (avoids arbitrary coupling choice) are reusable ideas if we ever build a model-based ictogenicity index.

## Key equations / definitions
- C = s (ρ_0 - ρ_surr)/(1 - ρ_surr)
- dθ/dt = (1 - cos θ) + (1 + cos θ) I(t)
- BNI = ∫_{K1}^{K2} BNI*(K) dK; ΔBNI = (BNI_pre - BNI_post)/BNI_pre

## Related papers cited that we should know
(The PMC XML has numbered citations without the reference list: authors named in the text are certain; items marked * are identified from context.)
- Goodfellow et al. 2016 (Sci Rep) - BNI predicts surgery outcome (Wendling model).
- *Lopes et al. 2017 (PLoS Comput Biol) - theta model vs neural mass equivalence for node removal ("an optimal strategy for epilepsy surgery").
- Sinha et al. 2017 (Brain) - predicting surgery targets with a subcritical Hopf network model.
- *Schindler et al. 2007/2008 (Brain; Chaos) - dynamics of ictal correlations; increased correlation at seizure end.
- *Rummel et al. 2015 (Brain) - resected brain tissue, seizure onset zone and quantitative EEG measures.
- *Petkov et al. 2014; Schmidt et al. 2014 (Front Neurol) - BNI as a marker of IGE from scalp EEG.
