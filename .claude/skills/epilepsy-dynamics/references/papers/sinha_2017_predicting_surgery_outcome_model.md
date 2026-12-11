# Predicting neurosurgical outcomes in focal epilepsy patients using computational modelling
- Sinha N, Dauwels J, Kaiser M, Cash SS, Westover MB, Wang Y, Taylor PN. 2017. Brain 140(2):319-332. DOI: 10.1093/brain/aww299. Source: PubMed Central PMC5278304 (full text; Supplementary material not included). Authors verified against PubMed record PMID 28011454.
- Type: model applied to empirical interictal ECoG
- Read: partial (main text full; supplementary figures S1-S10 and table S7 not available)

## Question
Can a noise-driven bistable network model, using functional connectivity from INTERICTAL ECoG, retrospectively predict surgical outcome (by simulating the actual resection vs random resections) and propose alternative resections?

## Data and methods
- 16 pharmacoresistant focal epilepsy patients (MGH + Mayo via IEEG portal; age 25.06 ± 16.42; 7 F); 9 temporal, 4 frontal, 4 parieto-occipital onsets; ILAE I-II = good (n = 8), III-V = poor (n = 8); follow-up >= 1 year.
- 1 h interictal ECoG (grid and strip only), 500 Hz, 1-70 Hz, 60 Hz notch, common distant reference (Laplacian gave worse results); correlation in 1 s windows with 0.5 s overlap, averaged; negative correlations set to 0.
- Model (Kalitzin/Benjamin bistable normal form): dz_k/dt = (a|z_k|^4 + b|z_k|^2 + λ + iω) z_k + β Σ_j C_kj z_k + η(t); noise mean 0.0003, SD 0.05; Euler-Maruyama step 0.05; all nodes bistable (fixed point + limit cycle separated by unstable cycle).
- Seizure likelihood = inverse of mean escape time (time to leave the resting basin), m = 1000 noise realizations; high-likelihood nodes: Wilcoxon vs the top node with Benjamini-Hochberg FDR 5%.
- Surgery: zero connections of resected nodes -> t_actual; same number of random nodes (excluding resected), 100 instances -> t_rand. Features: t_actual - t_rand and Cohen's d (pooled mean SD). ROC optimal threshold.

## Main results
- Prediction from t_actual - t_rand: accuracy 81.3%, sensitivity 87.5%, specificity 75% (TP 7, FP 2, FN 1, TN 6). Cohen's-d-based predictions given per patient in Table 1.
- Example P1 (good): actual resection > random, p = 1.25 x 10^-20; P2 (poor): actual < random, p = 2.8 x 10^-26 (model points to anterior temporal rather than the resected parietal cortex).
- Alternative resections (nodes with significantly high likelihood): escape time 127.11 -> 304.19 (P1) and 417.21 -> 493.89 (P2), better than random sets (208.96; 467.5); for all 16, t_prior < t_rand < t_sim.
- Seizure likelihood correlates best with node strength and clustering coefficient of the functional network (localized hyperconnectivity).
- Stable across samples taken days apart and across frequency bands (supplementary).

## Claims about criticality / dynamics and the evidence behind them
- Seizure onset = noise-driven transition in a bistable system; interictal functional networks contain persistent information about where the network escapes first. Evidence: retrospective 16-patient classification; authors acknowledge the model choice is untested and patients may have different onset mechanisms.

## Limitations and criticisms
- Stated: one simple model; small sample; electrode coverage limits; widespread epileptogenic networks may cause false positives (25%).
- Own: p-values in the 10^-20 range come from 1000 simulated noise realizations and measure simulation precision, not clinical evidence; the ROC threshold is chosen on the same 16 patients (optimistic); zero-lag correlation with a common reference in ECoG still inflates neighbour coupling; removing nodes always reduces input, so "random" baseline matters a lot.

## Relevance to this project
- Interictal (resting) data are enough in this framework: analogous to using IPS-free or IPS-without-PPR epochs in PS vs NPS. A global "escape time" of a network built from our resting EEG could be a model-based photosensitivity index, BUT our 19 channels with volume conduction and 5-ICA reconstruction give correlation matrices dominated by mixing; node strength (which drove their result) is exactly what volume conduction inflates for central electrodes. Use lag-insensitive FC and test against mixing-preserving surrogates before building such a model.
- PPR: escape-time under periodic drive (IPS frequency sweep) in the same bistable network is a natural extension; flashes would modulate λ or add forcing to occipital nodes.
- Chaos/criticality axes: bistability (not criticality) is the assumed mechanism here; worth noting when we discuss "proximity to a transition" in PS patients.

## Key equations / definitions
- dz/dt = (a|z|^4 + b|z|^2 + λ + iω) z + η(t) (subcritical Hopf normal form with bistability).
- Seizure likelihood ∝ 1/mean escape time; Cohen's d = (mean X - mean Y)/mean(σ_X, σ_Y).

## Related papers cited that we should know
- Benjamin et al. 2012 - bistable network model with escape time on resting EEG.
- Petkov et al. 2014 - escape-time based seizure likelihood and network degree (note already in this folder).
- Kalitzin et al. 2010 - bistable phenomenological model, stimulation-based anticipation.
- Hutchings et al. 2015 - same model with DTI connectomes (note in this folder).
- Goodfellow et al. 2016 - BNI-based surgery prediction.
- Wang et al. 2014 - dynamic mechanisms of focal seizures / "enabling surrounding cortex".
- Munsell et al. 2015; Coan et al. 2016; Feis et al. 2013 - non-model outcome predictors (70%; 81/79%; ~95%).
