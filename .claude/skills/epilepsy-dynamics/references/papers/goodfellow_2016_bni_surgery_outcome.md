# Estimation of brain network ictogenicity predicts outcome from epilepsy surgery
- Goodfellow M, Rummel C, Abela E, Richardson MP, Schindler K, Terry JR. 2016. Scientific Reports 6:29215. DOI: 10.1038/srep29215. Source: PubMed Central PMC4935897 (full text XML; equations given as images, so the BNI/NI formulas are reconstructed from the text; Supplementary Table 1 and Suppl. Fig. 1 not available)
- Type: model + empirical (ECoG, surgical outcome)
- Read: full main text, methods, figure captions, parameter table

## Question
Can a network-dynamics model placed on patient-specific functional networks quantify how much each node contributes to seizure generation (node ictogenicity), predict the effect of the resection actually performed, and propose alternative resections?

## Data and methods
- Node model: Wendling-type neural mass with principal cells, excitatory interneurons, slow and fast inhibitory interneurons plus a delay variable (12 ODEs, 6 PSP responses). Parameters (Table 1): A = 5 mV, B = 44 mV (normal) or 42 mV (hyperexcitable), G = 20 mV, A_d = 3.25 mV, a = 100/s, b = 50/s, g = 500/s, a_d = 100/s, C1 = 135, p = 90/s, v0 = 6 mV, e0 = 2.5/s, r = 0.56/mV. Placed near a SNIC bifurcation: noise-driven excitable discharges.
- Coupling: binary adjacency D scaled by global α/N; Gaussian noise variance σ^2 = 3.41; Euler-Maruyama step 0.001 s.
- Discharge detection: threshold on mean absolute amplitude in 0.05 s sliding window; return to rest after 2 s quiescence.
- BNI = fraction of time in discharges; α tuned per network by root-finding so BNI = 0.5 (median of 10 noise realizations).
- Node ictogenicity NI_i = (BNI_pre - BNI_post,i)/BNI_pre after cutting all connections of node i (negative values set to 0); 10 repeats, 5000 time points each. ΔBNI for a set of nodes (actual resection).
- Exemplar 6-node networks (and a 10-node one in supplement).
- Patients: 16 (Inselspital Bern), ECoG/strip/depth, 32-100 artefact-free channels (mean 60), first video-recorded seizure, 512 Hz, median reference, Butterworth 0.5-150 Hz. Outcome: 6 Engel I, 5 Engel II, 5 Engel IV; follow-up median 3 y.
- FC: surrogate-corrected mutual information (Rummel), multivariate IAAFT surrogates, 8 s windows, 10 x 2 s segments; networks from the first half of the seizure (binarized).
- Resection from pre/post MRI coregistration with CT electrode localization. Stats: Wilcoxon rank-sum, Kruskal-Wallis, ROC.

## Main results
- Exemplar networks: identical nodes can give focal or generalized discharges depending only on edges; nodes that never show discharges can have high NI; a single hyperexcitable node makes ictogenicity more distributed (whole cycle of edges becomes important). Observed discharge pattern does not reveal the ictogenic mechanism.
- Patients: NI distributions skewed (few nodes with large NI). Max NI within the resection higher in good (Engel I-II, n = 11) than poor (Engel IV, n = 5) outcome, p < 0.01.
- ΔBNI of actual resection higher in good vs poor outcome (p < 0.05); 3/5 Engel IV patients had smaller ΔBNI for their actual resection than for random resections of equal size.
- ROC: sensitivity 0.91, specificity 0.8, AUC 0.87; two outliers (one Engel II, one Engel IV).
- Model-optimal resections (sequential by NI until ΔBNI > 0.99): overlap with actual resection differs by class (Kruskal-Wallis p < 0.05; Engel I > IV, p < 0.05); predicted resections smaller or equal in all 12 good-outcome patients; larger in 3/5 poor-outcome; size difference good vs poor p < 0.01. No separation between Engel I and II.

## Claims about criticality / dynamics and the evidence behind them
- Seizure/discharge generation is an emergent network property arising from the interplay of node excitability (distance to SNIC) and connectivity; "focal" dynamics may hide distributed mechanisms and vice versa. Evidence: simulations; clinical validation is correlational with outcome in 16 patients.
- Transition mechanism assumed: noise-driven excitability near SNIC; they list alternatives (bistability, intermittency, self-organized transients) as untested.

## Limitations and criticisms
- Stated: small cohort; model and network-inference choices; Engel I vs II not separable.
- Own: functional networks from ictal data used to predict outcome of surgery whose extent was planned from the same ictal data (SOZ) -> partly circular; α tuned to BNI = 0.5, far from real seizure occupancy; binary networks discard weights; "node removal" in a functional network is not equivalent to tissue resection (FC edges are statistical, not anatomical); ROC on 16 without cross-validation; outliers unexplained. Equations given as images in the PMC version so exact formulas not checked.

## Relevance to this project
- Axis: Chaos/criticality (excitability near SNIC; distance to bifurcation set by B), Synchrony (FC networks).
- Conceptual point useful for PPR: the place where the discharge is seen (occipital in PPR) is not necessarily where the mechanism lies; with scalp EEG we cannot localize ictogenic "nodes", and with ~19 channels, volume conduction and a 5-ICA-component reconstruction, node-level NI would be meaningless (channels are not independent nodes). A whole-network BNI (Petkov/Schmidt style) is the only version applicable to our data.
- The PPR is a stimulus-provoked transition; in this framework IPS would be a periodic input to visual-cortex nodes (raising effective excitability), and one could ask whether PS networks reach discharges at lower input amplitude. The Wendling model with B as excitability parameter is a ready-made node model for such a simulation (slow inhibition reduction = more excitable).
- Copy: random-resection control (same number of nodes) as a null; root-finding to normalize coupling.

## Key equations / definitions
- BNI = time in discharges / total time.
- NI_i = (BNI_pre - BNI_post^(i)) / BNI_pre (negative set to 0), BNI_pre = 0.5.
- ΔBNI = (BNI_pre - BNI_post^(n_s)) / BNI_pre for a set of removed nodes n_s.

## Related papers cited that we should know
(The PMC XML has numbered citations without the reference list: authors named in the text are certain; items marked * are identified from context.)
- *Wendling et al. 2002 (Eur J Neurosci) - neural mass model with fast/slow inhibition reproducing epileptiform rhythms.
- *Goodfellow, Schindler & Baier 2012 (J Theor Biol) - self-organized transients in a neural mass model of epileptogenic tissue dynamics (SNIC, noise-driven).
- *Terry, Benjamin & Richardson 2012 (Epilepsia) - focal vs generalized discharges from network structure.
- *Rummel et al. 2015 (Brain) / 2011 (Phys Rev E) - surrogate-corrected FC and resected tissue.
- *Weiss et al. 2013 (Neurology) - phase-locked high gamma in resected tissue predicts outcome (AUC 0.79).
- *Petkov et al. 2014 (Front Neurol) - BNI on scalp EEG networks in IGE.
