# Controlling seizure propagation in large-scale brain networks
- Olmi S, Petkoski S, Guye M, Bartolomei F, Jirsa V. 2019. PLoS Computational Biology 15(2):e1006805. DOI: 10.1371/journal.pcbi.1006805. Source: PubMed Central PMC6405161 (full text XML)
- Type: model (personalized connectome-based network of 2D Epileptors) with clinical SEEG/DTI cohort
- Read: full main text and supplementary figure captions; S1-S3 Text (model derivation, other patients) not available

## Question
Can linear stability analysis of a personalized Epileptor network identify the minimal set of white-matter links to cut (targeted disconnection) to stop seizure propagation, and how does this compare with resecting the whole EZ?

## Data and methods
- Same cohort as Proix et al. 2017: 15 drug-resistant patients (9 F, mean age 33.4, range 22-56), SEEG (256 Hz, 0.16-97 Hz), 3T T1 + DTI (64 directions, b = 1000). Desikan-Killiany 70 cortical + 17 subcortical (+1 empty) = 88 nodes; CSD + ACT, 2.5 x 10^6 fibres, SIFT; track counts normalized to max = 1.
- Clinical PZ: clinician estimate or SEEG energy (bipolar, 1-50 Hz, >= 30% of max energy, outside EZ).
- Model: 2D Epileptor per node, dx_i/dt = -x_i^3 - 2x_i^2 + 1 - z_i + I; dz_i/dt = (1/τ)[4(x_i - x0_i) - z_i - Σ K_ij (x_j - x_i)], τ = 2857, I = 3.1, critical x_c = -2.1; EZ nodes epileptogenic (autonomous seizures), all others below threshold.
- Linear stability analysis: Jacobian at the fixed point; positive eigenvalues = propagation possible; largest components of the maximal eigenvector = most unstable directions = predicted PZ; cut EZ->PZ links in order of eigenvector components until no recruitment. (S1 Fig: maximal Lyapunov vector gives the same localization.)
- Comparisons: (i) remove all EZ outgoing links (clinical resection analogue), (ii) random cuts among EZ links (5 realizations), (iii) strongest links out of EZ+PZ, (iv) strongest links out of EZ, (v) LSA-selected links; also an average connectome of the 15 patients. Systematic placement of the EZ at every node of patient CJ. Graph measures (efficiency, strength, clustering, degree, betweenness, closeness).

## Main results
- Patient CJ (occipital epilepsy, EZ = left lateral occipital cortex; Engel III): model PZ = fusiform, superior parietal, inferior temporal, inferior parietal, pericalcarine, lingual (clinicians named only inferior and superior parietal). Two positive eigenvalues; cutting 6 LOC links (to FuG, SPC, ITG, IPC, PC, LgG) stops recruitment while the EZ keeps seizing.
- Table 1 (CJ): LSA on patient connectome 6 cuts; strongest links in PZ 22; random 51; all EZ outgoing 61; LSA on average connectome 66; random on average 69; all EZ links on average 71.
- Systematic EZ placement: at most 15 cuts stop propagation for any EZ; PZ shrinks to 0-2 regions after 5-6 cuts (asymptomatic seizure). Number of cuts needed correlates with EZ graph measures (Pearson r: efficiency 0.86, betweenness 0.79, clustering 0.77, centrality 0.72, strength 0.67, degree 0.54; all p < 10^-6) -> harder control when EZ sits in a dense clique.
- EZ and PZ have intermediate (not outstanding) graph metrics: structure alone does not predict propagation; LSA predictions comparable to "strongest EZ links" (iv), and identical when the EZ is a single node.
- Other patients (S5-S10 Figs) show patient-specific cut sets (e.g. 1 cut LOFC-RMFG in patient AC; all EZ-PZ links needed in RB).

## Claims about criticality / dynamics and the evidence behind them
- Propagation is a dynamical instability along directions determined by both structure and node state (Jacobian contains K and fixed points); purely topological measures are insufficient. Evidence: in silico only - no validation of the disconnection strategy against outcomes.
- Seizure spread framed as "energy dissipation" through the network; propagation pathway = most unstable eigen-direction (linear stability near the network fixed point).

## Limitations and criticisms
- Stated: Engel IA freedom is the real surgical goal; method blocks propagation not onset; based on structural data only.
- Own: entirely model-based - "stopping propagation" is in the model; no clinical outcome test; EZ hypotheses are clinicians'; links in a parcellated tractography matrix are not individual surgically accessible tracts; the LSA result reduces largely to the strongest EZ links (ranking baseline nearly as good). Results reported mostly for one patient (CJ). Number of cuts vs graph measure correlations computed across EZ placements within one connectome (non-independent samples).

## Relevance to this project
- Axis: Synchrony/networks (spread pathways) and Chaos (linear stability, positive eigenvalues/Lyapunov vector as propagation direction - related to our Lyapunov-exponent indices in `edge_of_chaos/`).
- PPR: patient CJ is an occipital-onset epilepsy with spread to fusiform, inferior temporal, parietal, lingual and pericalcarine cortex - a ventral/dorsal visual-stream spread pattern that is a useful template for how a PPR beginning in occipital cortex could spread (posterior -> parietal/temporal, later frontal for generalized grades). In model terms the IPS raises occipital excitability (x0) transiently; whether the PPR stays occipital (Waltz grade 1-2) or generalizes (3-4) would depend on the unstable directions from occipital nodes.
- EEG limits: our ~19 AC-coupled scalp channels, volume conduction and 5-ICA reconstruction cannot separate LOC from fusiform/lingual sources; at best posterior vs parietal vs frontal sensor groups; region-level propagation claims would need source imaging with individual MRI (not available).
- Copy: the comparison with random and "strongest link" baselines is a good habit for any model-based claim.

## Key equations / definitions
- dx_i/dt = -x_i^3 - 2x_i^2 + 1 - z_i + I; dz_i/dt = (1/τ)[4(x_i - x0_i) - z_i - Σ_j K_ij (x_j - x_i)]
- Linearization: dδx_i/dt = (-3x_i^2 - 4x_i)δx_i - δz_i; dδz_i/dt = (4/τ)δx_i - δz_i/τ - Σ_j K_ij(δx_j - δx_i); PZ = largest components of the eigenvector of the maximal eigenvalue.

## Related papers cited that we should know
(Reference list not in the PMC XML; * = identified from context.)
- *Proix et al. 2017 (Brain) - same cohort, PZ prediction by LSA (note in this folder).
- *Jirsa et al. 2014 (Brain) - Epileptor; *Proix et al. 2014 (J Math Neurosci) - permittivity coupling.
- *Sritharan & Sarma 2014 (PLoS Comput Biol) - fragility in dynamic networks: finite perturbations destabilize an ECoG-derived network (ref 50).
- *Spencer 2002 - network theory of epilepsy.
