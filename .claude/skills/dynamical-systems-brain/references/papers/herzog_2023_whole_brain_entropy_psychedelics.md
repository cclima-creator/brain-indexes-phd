# A whole-brain model of the neural entropy increase elicited by psychedelic drugs
- Authors: Rubén Herzog, Pedro A. M. Mediano, Fernando E. Rosas, Paul Lodder, Robin Carhart-Harris, Yonatan Sanz Perl, Enzo Tagliazucchi, Rodrigo Cofré. 2023, Scientific Reports 13:6244. DOI 10.1038/s41598-023-32649-7
- Drive: https://drive.google.com/file/d/1WEMfCaDdxASzwYe-Dn0ri3HehdVpUYWk/view
- Type: model
- Read: full (main text, figure captions, methods, Table 1; supplementary figures referenced but not included in the file)

## Question
Can a receptor-informed whole-brain model (Deco et al. Dynamic Mean-Field with 5HT2A-R gain modulation) reproduce the entropy increase reported under psychedelics (Entropic Brain Hypothesis, EBH), and what explains its regional pattern: receptor density or structural connectivity?

## Data and methods
- Model: Dynamic Mean-Field (DMF; Deco et al., refs 18-20): per region one excitatory and one inhibitory pool (NMDA and GABA-A gating), coupled through excitatory long-range connections weighted by structural connectivity C; feedback inhibitory control J_FIC tuned so each region fires ~3 Hz; Gaussian noise sigma = 0.01 nA; Euler-Maruyama integration.
- 5HT2A-R action = response-gain modulation of the F-I curve of both E and I pools: g_NM_n = 1 + s_NM * d_rec_n. Fitted (Supp. Fig. 1, from the Deco et al. LSD fMRI fit): global coupling G = 2.4, s_NM = 0.025.
- Key parameters (Table 1): I0 = 0.382 nA, W_I = 0.7, w+ = 1.4, J_NMDA = 0.15 nA, thresholds 0.403/0.288 nA, gains gE = 310, gI = 615 nC^-1, dE = 0.16 s, dI = 0.087 s, gamma = 0.641, tau_NMDA = 100 ms, tau_GABA = 10 ms.
- Inputs: AAL 90 regions; SC from dMRI of 16 healthy subjects (thresholded at 0.1%, averaged, symmetric); 5HT2A-R density from PET (Beliveau et al.).
- Conditions: "placebo" (no modulation) vs "5HT2A-R" (modulation). 1000 simulations per condition.
- Entropy: differential entropy of each region's excitatory firing-rate time series, assuming a gamma distribution (KS goodness of fit judged satisfactory, Supp. Fig. 3); k and theta by MLE; h = k + ln theta + ln Gamma(k) + (1-k) psi(k). Relative change Delta h_n = (h_5HT2A - h_PLA)/h_PLA.
- Explanatory analyses: R2 of Delta h vs receptor density and vs node strength; an optimisation partitioning regions into S1 (strength-dependent, quadratic fit, seeded with occipital regions), S2, R1 (receptor-dependent, linear); linear mixed-effects model with 7 terms. Null connectomes (Brain Connectivity Toolbox): RAND (density/strength), DPR (degree-preserving), DSPR (strength-preserving); 120 runs each. Other centralities tested (betweenness, eigenvector, closeness, communicability, PageRank, subgraph).

## Main results
- Mean entropy rises from h_PLA = 2.15 nat to h_5HT2A = 2.25 nat (Wilcoxon signed-rank p < 1e-6, Cohen's d = 0.98 +/- 0.05). Entropy increases in all regions; largest relative increases in visuo-occipital regions (cuneus, calcarine, posterior cingulate, precuneus, occipital sup/mid/inf, lingual), smallest in precentral/postcentral, middle frontal. The spread of regional entropy also increases. Relation h_5HT2A vs h_PLA is described as linear but heterogeneous.
- Receptor density alone predicts Delta h poorly: R2 = 0.0053 +/- 0.0014. Node strength: R2 = 0.45 +/- 0.14 overall; S1 group (27 regions, mostly occipital, parietal, cingulate) R2 = 0.93 +/- 0.0032 with strength; R1 group (11 regions, temporal/frontal) R2 = 0.93 +/- 0.0085 with receptor density; S2 = 42 regions. Full mixed model explains 94.5% of variance.
- Null connectomes: correlation of Delta h with the human-connectome pattern R = 0.020 (RAND), 0.35 (DPR), 0.62 (DSPR): strength distribution is necessary but not sufficient.

## Claims about criticality / dynamics and the evidence behind them
- Claim: first mechanistic (model-based) explanation of the psychedelic entropy increase. Evidence: a gain increase in a fitted DMF raises the differential entropy of simulated firing rates. Note that the "entropy" here is of the amplitude distribution of one variable (a measure of spread/shape of rates), not signal diversity (LZ) or entropy rate as in the empirical studies it compares with (Schartner 2017 LZ on MEG; Lebedev 2016 sample entropy on fMRI).
- Claim: psychedelics act most on highly connected hubs and amplify collective properties. Evidence: strength-dependence of Delta h and null-network simulations; correlational within the model.
- No claim about criticality or bifurcation distance, although the DMF with G = 2.4 was fit near the regime that best reproduces FCD; the paper does not analyse how Delta h depends on the distance to the model's bifurcation.

## Limitations and criticisms
- Authors: incomplete DTI connectome; homogeneous regions (no visual-cortex lattice structure); only 5HT2A-R (LSD also binds D1/D2); univariate entropy only (no information flow or multivariate measures); firing rates not forward-modelled to fMRI or M/EEG; dose non-linearities not explored; no individual connectomes.
- Own: the gamma-fit entropy is essentially a function of mean and variance of the rate; a gain increase trivially widens the rate distribution, so "entropy increase" may be largely a variance increase (no control for variance). The S1/S2/R1 partition is found by an optimisation that maximises R2, seeded with occipital regions: the 94.5% variance explained is in-sample and circular. No validation against empirical regional entropy maps beyond qualitative comparison. "Placebo" is simply s_NM = 0. Alpha suppression (the most robust EEG signature) is not reproduced or tested.

## Relevance to this project
- Axis: Chaos/complexity (entropy indices in `edge_of_chaos/chaos_indexes.py`: `compute_renyi_entropy`, `compute_multiscale_entropy`, `compute_lempel_ziv_complexity`) and Power.
- Ayahuasca/psychedelics: DMT is a 5HT2A agonist, so the model predicts a global entropy rise strongest over occipital/visual and posterior cingulate/precuneus regions. On our ~19-channel scalp EEG this suggests a topographic hypothesis: larger entropy/complexity increases at O1/O2/Pz/P3/P4 than at central sites. Caveats: (1) volume conduction and the 5-ICA-component reconstruction blur regional differences, so test with a few regional averages, not 19 independent sites; (2) our amplitude-distribution entropy (Renyi on binned amplitude) is the closest analogue of the model's measure but is confounded by variance: report it after z-scoring each epoch, and alongside LZC and MSE; (3) alpha suppression under ayahuasca will itself change amplitude-distribution entropy, so control for alpha power (e.g. partial out or compute on the aperiodic/broadband after removing alpha).
- Photosensitive dataset: no direct implication for PPR; but the methodological point (regional entropy change driven by network hub strength rather than local receptor/excitability) is a reminder that occipital effects under IPS can be network-driven, not only local visual cortex excitability.
- Copy: the null-network logic (degree- vs strength-preserving surrogates) if we ever model our data with a connectome. Avoid: claiming "entropy" changes are mechanistic without a variance-controlled estimator.

## Key equations / definitions
- F-I curve with neuromodulation: r = g_NM g (I - I_thr) / (1 - exp(-d g_NM g (I - I_thr))), g_NM_n = 1 + s_NM d_rec_n.
- Differential entropy h(X) = - integral p(x) ln p(x) dx; for gamma(k, theta): h = k + ln theta + ln Gamma(k) + (1-k) psi(k).
- Relative change Delta h_n = (h_n^5HT2A - h_n^PLA)/h_n^PLA.

## Related papers cited that we should know
- Carhart-Harris et al. 2014: the entropic brain hypothesis.
- Deco et al. 2018 (Current Biology, ref 18): whole-brain multimodal model with serotonin receptor maps for LSD (basis of this model; see deco_2018 note).
- Deco et al. (refs 19-20; year not checked in this note): original dynamic mean-field with feedback inhibitory control.
- Schartner et al. 2017: increased MEG signal diversity (LZ) under ketamine, LSD, psilocybin.
- Lebedev et al. 2016: LSD sample entropy in fMRI predicts personality change.
- Timmermann et al. 2019: DMT EEG correlates (alpha suppression, increased signal diversity).
- Beliveau et al. (ref 22): public PET atlas of serotonin receptors used for the 5HT2A map.
- Kringelbach et al. (ref 41): extension of the DMF reproducing dynamical features of placebo and psychedelic states.
- Mediano/Rosas work on multivariate information measures (cited as future direction).
