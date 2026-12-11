# Individual brain structure and modelling predict seizure propagation
- Proix T, Bartolomei F, Guye M, Jirsa VK. 2017. Brain 140(3):641-654. DOI: 10.1093/brain/awx004. Source: PubMed Central PMC5837328 (full text XML). Commentary: Lytton 2017 (Brain, awx018).
- Type: model + empirical (SEEG, diffusion MRI) - Virtual Brain / Epileptor network
- Read: full main text and figure captions; supplementary material (linear stability derivation, Suppl. Tables 1-3, Suppl. Figs 1-8) not available, so per-patient and group scores are not in the text

## Question
Can personalized large-scale brain network models (Epileptors coupled through each patient's diffusion-MRI connectome) predict which regions a focal seizure recruits (the propagation zone, PZ) given the epileptogenic zone (EZ), and does that relate to surgical outcome?

## Data and methods
- 15 drug-resistant focal epilepsy patients (7 M, mean age 33.4, range 22-56), SEEG with clearly defined EZ; 2/3 operated. 5 healthy controls (MRI only).
- MRI: 3T Siemens Verio; T1 MPRAGE 1 mm; DTI 64 directions, b = 1000 s/mm^2, 2 mm. SEEG: 10-15 contacts per electrode, 128-channel Deltamed, 256 Hz, hardware band-pass 0.16-97 Hz.
- Connectome (SCRIPTS pipeline: FreeSurfer, FSL, MRtrix3): Desikan-Killiany 70 cortical + 17 subcortical regions, also subdivided to 157 and 297 regions (the text also says 140/280 cortical); CSD + ACT tractography, 5 x 10^6 streamlines, SIFT to 2.5 x 10^6; matrix normalized to max = 1, density 45.7%, no thresholding. Weights follow a truncated power law.
- EZ: clinical expert (visual SEEG: low-voltage fast activity at onset; Epileptogenicity Index). PZ reference 1: clinician estimate. PZ reference 2: SEEG quantification - bipolar, Butterworth 1-50 Hz, energy E = Σx^2; contact in PZ if energy >= 30% of the max over non-EZ contacts.
- Scores: binary overlap S1 and distance score S2 (1 - |predicted - energy|), chance level from hypergeometric drawing.
- Model: N coupled 5-variable Epileptors (τ0 = 2857, τ2 = 10, I1 = 3.1, I2 = 0.45, γ = 0.01) with slow "permittivity" difference coupling in the z equation: dz_i/dt = (1/τ0)(4(x1_i - x0_i) - z_i - Σ K_ij (x1_j - x1_i)). Excitability Δx0 = x0 - x0c, x0c = -2.1 (Δx0 > 0 autonomous seizures). For the systematic predictions the text gives "Δx0" = -2.2 for EZ regions and -2.5 for all others; with x0c = -2.1 these are most likely x0 values (EZ just below threshold), the notation in the paper is inconsistent. TVB, Heun, dt 0.04 ms, noise variance 0.0025 on x2, y2.
- Prediction of PZ: linear stability analysis of the 2D reduced Epileptor (Jacobian) -> dominant unstable direction (centre manifold argument); also 1D slow-manifold reduction.
- Surrogate models: fast coupling, no time-scale separation (τ0 = 1), generic saddle-node normal form. Surrogate connectomes: controls' connectomes, degree/strength-preserving shuffles (Rubinov-Sporns), ±20%/40% weight noise, log weights, Erdos-Renyi and Watts-Strogatz.
- Stats: Kruskal-Wallis then Mann-Whitney.

## Main results
- Simulations of patient CJ reproduce both a propagating (symptomatic) and an EZ-confined (asymptomatic) seizure with no parameter change (noise-dependent recruitment).
- Linear-stability-predicted PZ matches clinical and SEEG-energy PZ above chance (individual examples CJ, GC, ML; group numbers only in supplementary).
- Size of predicted PZ in regions not explored by SEEG relates to poor outcome: Kruskal-Wallis p = 0.064; Engel I vs III p < 0.05; II vs III p < 0.1.
- Patient-specific connectomes beat control connectomes in 9/15 patients but group difference not significant; shuffled connectomes always worse (p < 0.01); random/small-world networks very poor; ±20-40% weight noise no change; log weights worse.
- Under weak coupling the PZ is essentially determined by connection weights from the EZ (with equal excitability elsewhere); fast coupling, no time-scale separation and generic saddle-node all degrade predictions; weak coupling is crucial.

## Claims about criticality / dynamics and the evidence behind them
- Recruitment happens on a slow time scale (seconds to tens of seconds) through a slow permittivity variable (ions, oxygen, metabolism), not fast synaptic coupling. Evidence: delays seen clinically and better predictions with slow coupling than fast coupling in the model; no direct biophysical measurement.
- Propagation = the network direction closest to instability (excitability x structural weights). Interpretation: biomarkers like the Epileptogenicity Index depend on network coupling and threshold, so "epileptogenicity" is not a purely local property.

## Limitations and criticisms
- Stated: cannot estimate the EZ itself (only tests EZ hypotheses); streamline counts are a controversial weight; sparse SEEG sampling; individual connectome not significantly better than controls'.
- Own: the result is largely "regions strongly connected to the EZ get recruited" - a simple weight-ranking baseline may perform as well (the authors show this is analytically what the model reduces to). Outcome result is weak (p = 0.064, n = 15, 3 Engel classes). The PZ reference based on energy >= 30% is sensitive to volume conduction in SEEG near the EZ. Excitability values set by hand rather than fitted.

## Relevance to this project
- Axis: Synchrony/networks and Chaos (slow-fast dynamics, distance to bifurcation).
- PPR: in photosensitive patients the PPR starts in occipital (visual) cortex and may spread anteriorly/generalize (Waltz grades 1-4). The Proix logic suggests spread follows the strongest structural paths from the occipital "EZ" and the excitability of target regions, so the spread pattern (posterior-only vs generalized) would depend on both a stimulus-raised occipital excitability and thalamocortical/fronto-occipital connections. That is a model hypothesis worth stating, but our ~19-channel AC-coupled scalp EEG with volume conduction and 5-ICA-component reconstruction cannot resolve region-level recruitment orders; at most a coarse posterior-to-anterior delay of PPR onset could be measured.
- Slow permittivity coupling: the PPR often appears after several seconds of IPS and stops soon after the train ends (self-limited by stimulus); in Epileptor terms that is a stimulus-driven excursion with slow-variable build-up. AC coupling removes the DC shifts that would be the natural proxy for slow variables (z), so we cannot measure them.
- Do not copy: region-level personalised modelling needs MRI/DTI that our datasets lack; generic connectome TVB models would be the only option.

## Key equations / definitions
- 2D reduced Epileptor: dx1/dt = -x1^3 - 2x1^2 + 1 - z + I1; dz/dt = (1/τ0)(4(x1 - x0) - z - Σ_j K_ij (x1_j - x1_i)).
- 1D: dz/dt = (1/τ0)(-4x0 + 4F(z) - z - Σ K_ij (F(z_j) - F(z_i))), F(z) = 1/4(-16/3 - sqrt(8z - 629.6/27)).
- Δx0 = x0 - (-2.1).

## Related papers cited that we should know
- Jirsa et al. 2014 (Brain) - Epileptor, onset/offset bifurcations (note exists in this folder).
- Proix et al. 2014 (J Math Neurosci) - permittivity coupling and seizure recruitment.
- Jirsa et al. 2017 (NeuroImage) - The Virtual Epileptic Patient.
- Bartolomei et al. 2008 (Brain) - Epileptogenicity Index.
- Terry et al. 2012; Taylor et al. 2013; Hutchings et al. 2015 - network models of propagation (absence, TLE).
- Rubinov & Sporns 2011 - degree/strength-preserving randomization.
- El Houssaini et al. 2015 (eNeuro) - Epileptor reproduces status epilepticus and depolarization block.
