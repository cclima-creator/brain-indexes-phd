# Quantification and Selection of Ictogenic Zones in Epilepsy Surgery
- Laiou P, Avramidis E, Lopes MA, Abela E, Müller M, Akman OE, Richardson MP, Rummel C, Schindler K, Goodfellow M. 2019. Frontiers in Neurology 10:1045. DOI: 10.3389/fneur.2019.01045. Source: PubMed Central PMC6779811 (full text; Supplementary Texts S1-S4 and Figures S1-S13 not included). Authors verified against PubMed record PMID 31632339.
- Type: method (model + optimization) applied to empirical iEEG
- Read: partial (main text full; supplementary not available, including the surrogate-corrected MI definition)

## Question
How is ictogenicity distributed over SETS of nodes in a network, can graph metrics find the set whose removal most reduces modelled seizure propensity, and can a multi-objective genetic algorithm find minimal optimal resections in patients?

## Data and methods
- Node model: theta neuron (normal form of SNIC), dθ_j/dt = (1 - cos θ_j) + (1 + cos θ_j) I_j; I_j = I_0 + ξ_j + (K/N) Σ_i a_ij [1 - cos(θ_i - θ_i^s)]; I_0 = -1.2, noise SD 0.6; Euler-Maruyama dt 0.01; 4 x 10^6 steps. Theta model approximates the Wendling NMM response to node removal.
- BNI = (1/N) Σ t_i/T (mean fraction of time in epileptiform limit cycle); K tuned so BNI(0) = 0.5. Set Ictogenicity SI_X = (BNI(0) - BNI(X))/BNI(0) (= ΔBNI; = node ictogenicity NI for one node); negative SI set to 0. Removal = zeroing in/out edges.
- Artificial networks: directed/undirected, random vs scale-free (Barabasi-Albert, static model, γ = 3), N = 20 (exhaustive "ground truth" up to 10 removed nodes) and N = 40; 10 realizations.
- Search: simple ordering (rank NI, add until SI > 0.99), recurrent ordering (recompute NI after each removal), NSGA-II genetic algorithm (minimize size and 1 - SI; population 200, 100-150 generations, 8 runs), random search.
- Patients: 20 (Inselspital Bern; 13 Engel I, 7 Engel IV; 24-98 iEEG channels); one representative seizure; 512 Hz, median re-reference, 0.5-150 Hz 4th-order Butterworth; networks from surrogate-corrected mutual information. Optimal set = smallest with SI > 0.99; overlap with resected channels; one-sided Wilcoxon, ROC.

## Main results
- SI depends on topology: in directed scale-free networks SI over sets is broad/V-shaped (~10% of sets give no reduction, ~20% eliminate seizures; most sets small effect); in random and undirected networks most sets give high SI even when small.
- SI correlates with mean degree and betweenness of removed nodes (median Spearman > 0.6 for most sizes), not with clustering; but max-degree or max-betweenness sets are not guaranteed optimal.
- GA found the ground-truth optimum in all 20-node networks; outperforms heuristics and random search in 40-node directed scale-free networks (largest gain around 10-node resections).
- Patients: overlap between GA optimal set and actual resection larger in Engel I vs IV (p = 0.003); sensitivity 0.92, specificity 0.71, AUC 0.87; 3/7 Engel IV had zero overlap. Graph metrics alone could not separate outcomes.
- GA can be constrained to avoid eloquent nodes and returns multiple equivalent optimal sets.

## Claims about criticality / dynamics and the evidence behind them
- Seizure = noise-driven excursions from a fixed point to a limit cycle near a SNIC; ictogenicity is a network property (topology) rather than a node property. Evidence: simulation on artificial networks and a retrospective 20-patient correlation.

## Limitations and criticisms
- Stated: overlap validation does not prove optimality; multiple optimal sets indistinguishable; electrodes may not sample the ictogenic network; SI values hard to interpret physically; GA is costly.
- Own: BNI(0) = 0.5 is a modelling convenience far from real seizure fractions; one seizure per patient; same Bern cohort used in Goodfellow 2016 and Lopes 2018 (not independent validation); AUC on 13 vs 7.

## Relevance to this project
- Explicitly notes that 20-node networks are relevant because "standard clinical scalp EEG typically yields 19 channels": the BNI/SI framework could technically run on our 19-channel networks. But with 5-ICA reconstruction the channel networks are rank-5 and dominated by volume conduction, so channels are not independent nodes; a 5-node component network is the honest unit, where exhaustive SI search is trivial.
- PPR idea: BNI of the network estimated in IPS epochs (with surrogate-corrected, lag-insensitive FC) in PS vs NPS; and SI to ask whether occipital vs frontal components carry the network's "ictogenicity". Must control for SSVEP-driven coupling at flash frequencies.
- Synchrony axis: their surrogate-corrected mutual information is a reusable edge estimator, but univariate surrogates do not remove instantaneous mixing.

## Key equations / definitions
- BNI = (1/N) Σ_i t_i/T; SI_X = (BNI(0) - BNI(X))/BNI(0); NI = SI for single nodes.
- dθ/dt = (1 - cos θ) + (1 + cos θ) I(t).

## Related papers cited that we should know (reference list not in the PMC text; cited by number)
- Ref. 11, Goodfellow et al. - BNI/NI framework that predicts surgery outcome (#70 in our list).
- Ref. 20, Lopes et al. - theta model approximates the Wendling NMM for node removal; recurrent ordering; hubs and electrode placement.
- Ref. 40 - models showing a complicated relation between seizure onset zone and epileptogenic zone.
- Ref. 39, Burns et al. - SOZ electrodes disconnect from the rest of the network at seizure onset.
- Ref. 13, Jirsa et al. - Virtual Brain patient-specific models (complementary structural approach).
- Ref. 32, Avramidis et al. - NSGA-II protocol and convergence metrics.
