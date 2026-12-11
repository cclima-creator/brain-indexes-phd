# Individualized epidemic spreading models predict epilepsy surgery outcomes: A pseudo-prospective study
- Authors: Ana P. Millán, Elisabeth C. W. van Straaten, Cornelis J. Stam, Ida A. Nissen, Sander Idema, Piet Van Mieghem, Arjan Hillebrand. 2024, Network Neuroscience 8(2):437-465. DOI 10.1162/netn_a_00361
- Drive: https://drive.google.com/file/d/1Cra3NPxmPVvxwSlRso09a_Ji7seN_hZ7/view
- Type: model + empirical (clinical validation)
- Read: full main text, tables, figure captions, methods; Supporting Information (fit details, Figs. S1-S8, Tables S1-S4) not in the file.

## Question
Can a simple individualised seizure-spreading model (SIR epidemic on each patient's MEG network, the ESSES framework) predict epilepsy surgery outcome in a blind pseudo-prospective cohort, without needing iEEG?

## Data and methods
- Patients: Amsterdam UMC (VUmc), surgery 2013-2019. Modeling cohort N = 15 (4 NSF, 11 F) with SEEG; validation cohort N = 34 (8 NSF, 13 F), only 19 of whom had iEEG. Outcome: Engel 1A at >= 1 year = seizure-free (SF), otherwise NSF.
- Network: 10-15 min eyes-closed resting MEG, broadband 0.5-48 Hz, Brainnetome atlas 246 ROIs, amplitude envelope correlation (AEC) deliberately without leakage correction (to retain distance-dependent "structural" information; earlier validated R2 = 0.50 against an exponential-distance-rule network). AEC rescaled to [0,1] (0.5 = no coupling); thresholded (not binarised) at densities rho 0.01-0.35 (log spaced).
- Model: discrete-time SIR, spreading probability beta_ij = w_ij, global recovery gamma; simulated with an adaptive Monte Carlo (BKL) algorithm, N_R = 10^4 iterations. Parameters (rho, gamma) fitted at group level to one iEEG seizure per patient (activation order of ROIs) with goodness of fit C = C_w * P_overlap (weighted rank correlation of activation order x overlap of active/inactive sets). Operating point rho = 0.03.
- Seeds: seed probability maps from 6 presurgical modalities (scalp EEG weight 1; MRI, MEG, PET, SPECT weight 2; iEEG weight 4) in a 34-region clinical database, projected to BNA and sharpened SP = A^R with R = 3.
- Virtual resection: disconnect nodes; effect delta_IR = (IR_0 - IR_R)/IR_0, IR = final fraction ever infected. Optimal resections by simulated annealing minimising seed efficiency (inverse mean network distance from seed), 10 runs per size; R_op = smallest resection giving >= 90% decrease; disconnecting resection as alternative. 300 seed realisations.
- Blinding: optimal resections computed blind; resection areas (3-month post-op MRI) then de-blinded; outcome de-blinded last.
- Statistics: two-sided Wilcoxon rank-sum, ROC/AUC with Youden point, leave-one-out prediction, AdaBoostM1 + random undersampling (RUSBoost) on 3 features.

## Main results
- Modeling cohort: fit landscape C(rho, gamma) resembles an SIR phase transition, best fits along rho/gamma ~ constant; SF patients fitted better than NSF (p = 0.04); AUC = 0.79, all NSF identified at the Youden point (57% precision).
- Spreading is bistable: modelled seizures either propagate macroscopically or die locally depending on seed realisation.
- Validation cohort: SF had smaller normalised seed efficiency after resections (rm-ANOVA F(19) = 37.95, p < 1e-89) and larger decrease in propagation (F = 25.88, p < 1e-65); SF had smaller optimal resections (rank-sum p = 0.03), larger overlap with actual resection (p = 0.03), larger effect of actual resection delta_IR(RA) (p = 0.02). AUCs 0.71, 0.69, 0.78.
- Leave-one-out prediction: combined rule (>= 2 of 3 biomarkers) correct for 21/26 SF and 6/8 NSF (accuracy 0.79, precision 0.55, sensitivity 0.75, F1 0.65). RUSBoost did not improve (accuracy 0.71, NSF sensitivity 0.35; combined cohort N = 49: sensitivity 0.63, F1 0.51).

## Claims about criticality / dynamics and the evidence behind them
- The best-fitting model operates near the SIR epidemic threshold (phase-transition interface in (rho, gamma)), and propagation is bistable. Evidence: group-level fit landscape (noisy; SNR ~ 1/2 per Supp. Fig. S3A as stated in the Fig. 1 caption). This is a "near-threshold" spreading claim, not a measurement of criticality in neural data.
- Hub removal reduces propagation, in line with epidemic theory; optimisation can be replaced by a network metric (seed efficiency), showing the result is largely topological.

## Limitations and criticisms
- Authors: SIR ignores biophysics and has no intrinsic time scale (iEEG reduced to activation order); virtual resection ignores plasticity and remote effects; seizure freedom is an imperfect gold standard; 90% threshold arbitrary; seed maps from a low-resolution 34-region database give noisy seeds; very small NSF groups (4 and 8).
- Own: the network is uncorrected AEC, so "connectivity" is dominated by field spread/distance; this is defended as a structural proxy, but it means results may reflect geometry more than pathology. Most predictive power may come from presurgical seed maps (clinical information) rather than from dynamics; no comparison against a purely clinical baseline (e.g. seed-map concordance alone) is reported in the main text. Small cohorts with many analytic choices.

## Relevance to this project
- Axes: Avalanches/criticality (spreading processes near threshold; SIR is a branching-like process) and Synchrony (AEC networks).
- Photosensitive dataset: the PPR is a spreading paroxysm from occipital cortex. A minimal SIR/branching model on a subject-specific EEG network, seeded occipitally, could ask whether PS subjects' networks sit closer to the propagation threshold than NPS (larger final size for the same rho/gamma). Caveats from our data: ~19 channels after 5-ICA-component reconstruction give a tiny, highly redundant network, and uncorrected scalp AEC is dominated by volume conduction (here even more than in MEG source space); this approach would need source reconstruction or at least a lag-insensitive measure (`synchrony_criticality/lag_insensitive.py`), and a null with spatially shuffled networks. Probably beyond the scope of our current pipeline; useful mainly as conceptual support for "network spreading" readings of PPR.
- Ayahuasca/psychedelics: no direct implication; the near-threshold spreading picture is analogous to branching-ratio arguments, but nothing here concerns drug states.
- Avalanche link: the bistability (local die-out vs macroscopic spread) is the hallmark of a process near an absorbing/epidemic threshold; our avalanche size distributions (`avalanche_criticality/`) could be compared with SIR final-size distributions on our EEG networks as a generative null.

## Key equations / definitions
- SIR on network: S->I with probability w_ij from infected neighbour i; I->R with probability gamma.
- C = C_w * P_overlap (goodness of fit to iEEG activation patterns).
- delta_IR(R) = (IR_0 - IR_R)/IR_0, IR = I(t->inf) + R(t->inf).
- Seed efficiency E_R(seed) = (1/(N_seed N_2)) sum_{i in seed} sum_{j in S2} 1/d_ij; normalised e_R = E_R/E_0.
- Abnormality map A_i = n^-1 sum_m D_m omega_m a_im; seed probability SP_i = A_j^R.

## Related papers cited that we should know
- Millán et al. 2022, 2023: earlier ESSES studies (AEC-MEG vs exponential distance rule; goodness of fit predicts outcome with AUC 88.6%).
- Nissen et al. 2021 (and 2017, 2018): virtual resections, hub removal and outcome.
- Pastor-Satorras, Castellano, Van Mieghem & Vespignani 2015: epidemic processes on networks.
- Proix et al. 2017; Jirsa et al. 2017; Makhalova et al. 2022; Wang et al. 2023: Epileptor/virtual epileptic patient approaches.
- Sinha et al. 2017; Goodfellow et al. 2016: model-based outcome prediction.
- Saggio et al. 2020: seizure dynamotypes (cited as a reason SIR may fail for some patients).
- Moosavi, Jirsa & Truccolo 2022: spreading-to-recovery ratio in seizure propagation.
