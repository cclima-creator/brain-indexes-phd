# Predicting Surgery Targets in Temporal Lobe Epilepsy through Structural Connectome Based Simulations
- Hutchings F, Han CE, Keller SS, Weber B, Taylor PN, Kaiser M. 2015. PLoS Computational Biology 11(12):e1004642. DOI: 10.1371/journal.pcbi.1004642. Source: PubMed Central PMC4675531 (full text; S1-S4 tables/figures listed but not read). Authors verified against PubMed record PMID 26657566.
- Type: model applied to empirical structural data
- Read: full (main text and methods; supporting tables not available)

## Question
Can a noise-driven bistable network model built on each patient's diffusion-MRI connectome (plus regional surface-area atrophy) reproduce higher seizure propensity and ipsilateral temporal onset in left TLE, and predict which resections reduce simulated seizure likelihood?

## Data and methods
- 22 left mesial TLE with unilateral hippocampal sclerosis, 39 age-matched controls (Bonn); 3 T; DTI 2 mm, 64 directions, b = 1000; FreeSurfer Desikan atlas, 82 ROIs (14 subcortical); deterministic FACT tractography (angle 35°, FA > 0.2); weights = streamline counts, M = log(S)/max(log(S)); delays from mean fibre length at 7 m/s.
- Node model (Kalitzin / Benjamin et al. 2012 bistable normal form, complex z): dz_i = [f(z_i) + β Σ_j M_ji (z_j(t - τ_ij) - z_i)] dt + α dW_i; f(z) = (λ_i - 1 + iω) z + 2 z|z|² - z|z|⁴. λ_i = -D_i/ψ + 0.5, D_i = z-score of regional surface area vs controls (leave-one-out for controls), ψ = 15 (0 < λ < 1, bistable). ω = 15 (3 Hz seizure rhythm), β = 0.01, α = 0.05; Euler-Maruyama; 100 noise seeds.
- "Escape time": first t with |z_i| > 1; seizure onset = time until 3 nodes escaped.
- Virtual surgery (node isolated): random (a node + 2 strong neighbours), clinical (ipsilateral hippocampus, amygdala, parahippocampal gyrus), patient-specific (top-3 fastest escaping nodes). Stats: Mann-Whitney U, Kruskal-Wallis, Bonferroni; paired t-test per patient over iterations for "significant improvement".

## Main results
- Patients escape faster than controls (p < 0.001; also for first/second escape).
- Top-10 escaping nodes in patients are left temporal/subcortical (temporal pole, amygdala, putamen, thalamus) and stereotyped (top-10 nodes 60.6% of the time vs 30.7% in controls); left amygdala in the top 3 in 54% of patients.
- Five nodes fast in both groups (bilateral thalamus, bilateral insula, contralateral superior frontal) are hubs (high strength, degree, eigenvector centrality, low clustering).
- Simulated clinical resection significantly reduced seizure likelihood in 72.7% (16/22) patients (within literature range 47-93.6%); patient-specific top-3 resection in 100%; random resection rarely significant.
- Ipsilateral hippocampus never in the top escaping nodes (possibly parcellation problems).

## Claims about criticality / dynamics and the evidence behind them
- Seizure onset modelled as noise-induced escape from a bistable regime; excitability (λ) tied to atrophy; hubs escape early because they receive more input. Evidence is internal to the model; no clinical outcome validation.

## Limitations and criticisms
- Stated: no outcome data; bidirectional DTI edges; deterministic tractography; atlas and weighting choices; healthy controls also "seize" in the model; n = 22.
- Own: "success" = statistically significant change over 100 noise seeds, which depends on the number of iterations, not on clinical seizure freedom; patient-specific resection is optimal by construction (circular). The surface-area-to-λ mapping is an arbitrary linear choice (ψ = 15).

## Relevance to this project
- PPR: this bistable normal form (Kalitzin model) is the standard toy for photosensitivity-style transitions; IPS could enter as periodic forcing on occipital nodes, and "escape time" under forcing at different flash frequencies would be a model analogue of PPR probability. λ (distance between basins) is the natural "photosensitivity" parameter.
- Avalanche/criticality axes: in this framework the healthy regime is a fixed point with noise; proximity to the seizure basin is a barrier height, not criticality. Our avalanche/branching indices may not map onto λ at all; worth stating when interpreting PS vs NPS differences.
- Scalp EEG (19 channels, volume conduction, 5-ICA): no structural connectome available for our participants; a template connectome with a few nodes is the only option and node-level inference is not possible.

## Key equations / definitions
- f(z) = (λ - 1 + iω) z + 2 z|z|² - z|z|⁴ (bistable fixed point / limit cycle for 0 < λ < 1).
- Escape time = min t such that |z_i(t)| > 1.

## Related papers cited that we should know
- Kalitzin et al. (ref. 39) / Benjamin et al. 2012 - bistable phenomenological model and escape time as ictogenicity.
- Sinha et al. 2017 (Brain) - same model with ECoG functional networks, overlap with resection in 5/6 (preprint cited).
- Ref. 26 (authors not named in text) - stimulation simulations on patient-derived connectivity to abate seizures.
