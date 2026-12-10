# Whole-Brain Multimodal Neuroimaging Model Using Serotonin Receptor Maps Explains Non-linear Functional Effects of LSD
- Authors: Gustavo Deco, Josephine Cruzat, Joana Cabral, Gitte M. Knudsen, Robin L. Carhart-Harris, Peter C. Whybrow, Nikos K. Logothetis, Morten L. Kringelbach. 2018, Current Biology 28, 3065-3074 (+ STAR Methods e1-e6). DOI 10.1016/j.cub.2018.07.083
- Drive: https://drive.google.com/file/d/13eZE8CxmOdGKEmiKdlOINCimYrVcrCkq/view
- Type: model (fitted to empirical fMRI, dMRI, PET)
- Read: full (main text, figure captions, STAR Methods; Supplementary Figure S1 not in the file)

## Question
Can a whole-brain dynamic mean-field model fitted to placebo fMRI explain the LSD state by changing only the neural gain of each region in proportion to its PET-measured 5-HT2A receptor density, and is that specific receptor map necessary?

## Data and methods
- Structural connectivity: dMRI (probabilistic tractography, FSL probtrackx, 5000 streamlines/voxel) from 16 healthy adults (Aarhus; 5 women, 24.8 +/- 2.5 y); AAL90; thresholded at 0.1%; symmetrised; averaged.
- fMRI: 15 participants (4 women, 30.5 +/- 8.0 y), placebo vs 75 ug LSD i.v., within-subject, >= 14 days apart, participants blind; scanning ~70 min post-dose; eyes-closed rest, three 7-min runs, the second with music. Main analysis uses the music condition (larger effect); non-music condition confirmed in Fig. S1. TR = 2 s, 3.4 mm voxels; MELODIC preprocessing; AAL90 average time series; band-pass 0.01-0.1 Hz.
- PET: 5-HT2A density from the Beliveau et al. 2017 atlas (Cimbi database, 210 individuals, 232 scans, [11C]Cimbi-36 agonist tracer); normalised to max = 1. Other maps tested: 5-HT1A, 5-HT1B, 5-HT4, 5-HTT, uniform.
- Model: DMF (Deco et al. 2014 J Neurosci, from Wong & Wang): E and I pools per region, NMDA/GABA gating, Abbott-Chance F-I curve, feedback inhibition control clamping r_E ~ 3 Hz; parameters gE = 310, gI = 615 nC^-1, I_thr = 0.403/0.288 nA, dE = 0.16, dI = 0.087, tau_NMDA = 0.1 s, gamma = 0.641, tau_GABA = 0.01 s, I0 = 0.382 nA, WE = 1, WI = 0.7, w+ = 1.4, J_NMDA = 0.15 nA, noise 0.01 nA; dt = 1 ms. Balloon-Windkessel hemodynamics (Stephan et al.) to simulated BOLD.
- Neuromodulation: gain of the excitatory F-I curve only: g = 1 + s_E * d_5HT2A_n (Eq. 12). s_E = 0 is placebo.
- Fitting: G swept 0-2.5 (step 0.025), 200 simulations of 435 s per G. Fit metrics: static FC (Pearson correlation of upper triangles) and FCD (sliding-window FC, 30 TR windows, 2 TR steps; KS distance between distributions of FCD upper-triangle values, lower = better).
- Controls: shuffled receptor maps (200 permutations), other receptor maps, uniform map, 50% train / 50% test split of participants.

## Main results
- Placebo optimum by FCD: G = 2.1 (static FC fit is less informative).
- At G = 2.1, scaling the gain with the 5-HT2A map gives an optimum for the LSD condition at s_E ~ 0.2 (KS ~ 0.045 from the Fig. 3B caption); the same manipulation makes the placebo fit monotonically worse (no optimum).
- Shuffled 5-HT2A maps fit significantly worse (p < 0.0016). 5-HT1A, 5-HT1B, 5-HT4, 5-HTT maps all fit worse than 5-HT2A; 5-HT1A is the best of the others; the uniform map is worst. Train/test halves give similar performance.
- Modelled and empirical FCD histograms differ between LSD and placebo in the same way (Fig. 3E).

## Claims about criticality / dynamics and the evidence behind them
- Claim: the model gives a "causal" mechanistic explanation of LSD effects via receptor-weighted gain, with non-linear interaction between anatomy and receptor distribution. Evidence: better FCD fit with the real map than with shuffled/other/uniform maps. Note: the evidence is a goodness-of-fit comparison on one summary statistic (FCD distribution), not an independent prediction.
- The model is operated at its "optimal working point" (G maximising FCD fit), which in this DMF family lies near the bifurcation where the low-activity state loses stability; the paper does not quantify distance to criticality.
- The discussion mentions that brain-state patterns "may be eventually used to predict approaching criticalities" (citing transitions preceded by reorganisation), but no criticality analysis is performed.

## Limitations and criticisms
- Authors: AAL parcellation is coarse and not functionally homogeneous (defended on computational grounds); only the gain of E pools is modulated; multimodal data come from different cohorts.
- Own: (1) n = 15 fMRI participants, group-level FCD distribution; train/test split on 7-8 participants is weak validation. (2) Single summary metric (KS on FCD) for a model with one extra parameter; no penalty for model complexity and no comparison with alternative mechanisms (e.g. global gain change, change in G, noise). (3) Shuffled-map null keeps the distribution of values but not spatial autocorrelation (no spin/spatially-constrained null), which inflates significance for smooth maps. (4) Music condition chosen because effect is larger. (5) LSD binds also 5-HT1A and dopamine receptors; the 5-HT1A result is interpreted post hoc. (6) BOLD at 0.01-0.1 Hz says nothing about alpha or fast dynamics.
- Note an inconsistency across papers in this lineage: here gain modulates E only with G = 2.1, s_E ~ 0.2; Herzog et al. 2023 report applying modulation to both E and I with G = 2.4, s_NM = 0.025 "following our fitting procedure". Check which version is meant before reusing parameters.

## Relevance to this project
- Axis: Synchrony (FCD is a metastability/dynamic-connectivity index) and model background for Chaos and Power.
- Ayahuasca/psychedelics: ayahuasca's DMT is a 5-HT2A (and 5-HT1A, sigma-1) agonist; the model's mechanism (receptor-weighted increase in excitatory gain) predicts the strongest changes in high-5-HT2A regions (posterior/visual and association cortex). For our EEG we can borrow the FCD idea: compute sliding-window phase-based connectivity (e.g. our PLV/wPLI in `synchrony_criticality/`) and compare the distribution of window-to-window similarity between ayahuasca and placebo (a KS distance, as here). Constraints: with ~19 channels after 5-ICA-component reconstruction, the effective rank of connectivity matrices is about 5, so FC matrices are highly redundant and zero-lag measures are inflated; use lag-insensitive measures (`synchrony_criticality/lag_insensitive.py`) and report FCD on a reduced set of regions. Windows must be long enough for stable connectivity (several cycles of the band) and FCD values depend on window/step; fix them a priori.
- Photosensitive dataset: no direct implication. The gain-modulation framing (region-specific excitability change in a network) is however the same formal ingredient one would use to model occipital hyperexcitability in PS patients under IPS.
- Copy: null with shuffled regional maps (but prefer spatially constrained nulls); train/test split. Avoid: claiming "causal" from a fit improvement on one metric.

## Key equations / definitions
- Excitatory current: I_E = WE I0 + w+ J_NMDA S_E + G J_NMDA sum_p C_np S_E,p - J_n S_I.
- F-I with gain modulation: r_E = g gE (I - I_thr) / (1 - exp(-dE g gE (I - I_thr))), g = 1 + s_E d_5HT2A_n.
- FCD(tx, ty) = corr(FC(tx), FC(ty)); fit = KS distance between model and empirical FCD-value distributions.

## Related papers cited that we should know
- Deco, Ponce-Alvarez et al. 2014 (J Neurosci): How local excitation-inhibition ratio impacts whole brain dynamics (DMF with FIC; see deco_2014 note).
- Wong & Wang 2006: reduced NMDA-based mean field underlying the DMF (year not given in the extracted text; check).
- Hansen et al. 2015: functional connectivity dynamics (FCD) for model fitting.
- Deco, Kringelbach, Jirsa & Ritter 2017: metastability and its dynamical cortical core.
- Shine et al. 2018 (eLife): neural gain modulation shifts segregation vs integration.
- Beliveau et al. 2017 (J Neurosci): high-resolution PET atlas of the serotonin system.
- Carhart-Harris et al. 2016 (PNAS): neural correlates of the LSD experience (source of the fMRI data).
- Atasoy et al. 2017 (Sci Rep): connectome-harmonic decomposition under LSD.
- Preller et al. 2017 (Curr Biol): LSD subjective effects depend on 5-HT2A activation.
