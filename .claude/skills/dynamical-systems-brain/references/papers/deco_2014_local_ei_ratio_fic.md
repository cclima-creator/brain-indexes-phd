# How Local Excitation-Inhibition Ratio Impacts the Whole Brain Dynamics
- Authors: Gustavo Deco, Adrián Ponce-Alvarez (equal contribution), Patric Hagmann, Gian Luca Romani, Dante Mantini, Maurizio Corbetta. 2014, The Journal of Neuroscience 34(23):7886-7898. DOI 10.1523/JNEUROSCI.5068-13.2014
- Drive: https://drive.google.com/file/d/1ZZ306zYtthqIJtSqahDUqq5VrrNnPQ8_/view
- Type: model (fitted to empirical fMRI and DSI)
- Read: full (text extraction of equations partly garbled; reference list skimmed)

## Question
Long-range excitatory coupling in whole-brain models destroys the low-rate, weakly correlated (asynchronous) local state. Does a local feedback inhibition control (FIC), which clamps each region's excitatory rate at ~3 Hz, reconcile local decorrelation with structured long-range FC, and what does it do to resting FC fit, evoked responses and information capacity?

## Data and methods
- SC: DSI tractography from 5 healthy male subjects (Hagmann et al. 2008), 998 ROIs grouped in 66 cortical regions (33/hemisphere), non-symmetric, normalised by number of ROIs, self-connections 0.
- fMRI: 24 healthy volunteers (15 F, 20-31 y), 2 x 10-min resting runs with fixation (48 sessions); TR 2 s; 300 volumes per run; SPM5 preprocessing; ICA artifact removal (GIFT); no global-signal regression; regional averages; sessions concatenated for FC.
- Single-area spiking model (Deco & Jirsa 2012): 160 E + 40 I integrate-and-fire neurons, AMPA/NMDA/GABA-A, external Poisson 2.4 kHz; isolated rates 2.92 Hz (E), 7.54 Hz (I). Two-area example shows coupling raises intra-area correlation.
- Whole-brain Dynamic Mean Field (Wong & Wang 2006 reduction): Eqs. 5-10; aE = 310 nC^-1, bE = 125 Hz, dE = 0.16 s, aI = 615, bI = 177, dI = 0.087, tau_NMDA = 100 ms, tau_GABA = 10 ms, gamma = 0.641/1000, w+ = 1.4, J_NMDA = 0.15 nA, I0 = 0.382 nA, WE = 1, WI = 0.7, sigma = 0.01 nA; isolated E rate 3.0631 Hz. Three variants: E-E (only long-range E->E), FIC (J_i tuned per region), FFI (long-range feedforward inhibition E->I, lambda = 1). No conduction delays.
- FIC algorithm: simulate 10 s, compare mean input to E pool with target (I_E - bE/aE = -0.026, tolerance +/-0.005, i.e. rate 2.63-3.55 Hz), up/down-regulate J_i by a step, repeat until all 66 regions satisfy it.
- Analytics: fixed points (fsolve); linearised moments method, covariance from the Lyapunov equation AP + PA^T + Q = 0 via eigen-decomposition of the Jacobian; linear power spectrum Phi(omega) = sigma^2 (A + i omega)^-1 (A^T - i omega)^-1.
- Fit: BOLD via Balloon-Windkessel; uncentered Pearson correlation of Fisher-z FC upper triangles (bootstrap 1000); first-PC projection; jackknife leave-one-session-out prediction; Meng's z test.
- Evoked: 1000 stimuli, I_ext = 0.02 to 10% random regions; binarised evoked patterns with threshold theta*SD (theta 2.5, 3, 4); entropy with Treves-Panzeri quadratic bias correction; entropy reduction Delta H = (H_max - H)/H_max. Fisher information (mean + covariance terms) for a "visual" stimulus to bilateral lateral occipital cortex, Delta I = 0.02-0.1. Betweenness centrality of SC binarised at 0.05.

## Main results
- Two-area spiking example: within-pool pairwise correlation 0.11 +/- 0.06 with FIC vs 0.23 +/- 0.05 without (p < 1e-10); correlation between pool mean rates 0.35 vs 0.63: FIC decorrelates neurons but lets population rates covary.
- Bifurcations: E-E model has a bifurcation at G = 1.47 (new unstable fixed point); FIC model has a single stable low-rate state up to G = 4.45, then activity diverges; FFI rate increases monotonically with G.
- E-E fits SC and empirical FC best at the edge of the bifurcation ("near criticality"); FIC and FFI fit over a much broader G range. Optimal G: 1.3 (E-E), 3.3 (FIC), 4.7 (FFI). FIC fit significantly better than E-E and FFI (Meng's z, p < 1e-7), also for single sessions (ANOVA p < 1e-7).
- First-PC projection with empirical FC: 0.57 +/- 0.05 (E-E), 0.87 +/- 0.02 (FIC), 0.71 +/- 0.03 (FFI).
- Linear analysis: FIC keeps high power of slow (< 1 Hz) fluctuations for all G; others only at small G.
- Evoked: without FIC, stimuli systematically activate high-betweenness hub regions (default-mode network members). FIC gives larger evoked-pattern entropy (smaller Delta H) and higher Fisher information (graded local responses without hub saturation).

## Claims about criticality / dynamics and the evidence behind them
- Claim: previous resting-state models fit data only at the "edge of criticality" (near a bifurcation), which requires fine tuning; FIC removes this need by widening the good-fit region, and inhibitory plasticity could implement it homeostatically. Evidence: fit-vs-G curves of three model variants. This is an important counterpoint to "the brain must sit at the bifurcation": with local E/I homeostasis, good FC fits do not single out a critical point.
- Claim: local E/I regulation increases information capacity (entropy of evoked repertoire) and discrimination (Fisher information). Evidence: model-only; entropy depends on the binarisation threshold (tested at three values).
- Dynamic regime: fluctuations around a stable fixed point (noise-driven, linearisable), not oscillations or chaos.

## Limitations and criticisms
- Authors: tractography misses inter-hemispheric and subcortical connections; no conduction delays (so no oscillations, multistability, lagged coherence); FC assumed stationary; uniform low spontaneous rates across cortex assumed; only the I->E weight was regulated (other E/I knobs might work similarly).
- Own: FIC adds 66 tuned parameters (though tuned to a rate target, not to FC); only 5 SC subjects; fit statistic is static FC (later work in the same group moved to FCD); evoked-response "tasks" are artificial; the entropy-of-evoked-patterns result depends on threshold and on the 66-region binarisation.

## Relevance to this project
- Axes: Avalanches/criticality and Synchrony (the paper explicitly addresses whether whole-brain fits require being at a bifurcation) and E/I balance, which links to our aperiodic slope (`compute_spectral_slope` in `edge_of_chaos/chaos_indexes.py`) as an E/I proxy and to the FEI index (`compute_fei_ratio`).
- Photosensitive dataset: PPR is often framed as a local occipital E/I imbalance. This model predicts that, if local inhibition fails to compensate long-range input (no FIC), stimulation of occipital nodes spreads to and saturates hubs, collapsing the repertoire of evoked patterns. On our EEG this suggests testing during IPS (a) spread of evoked activity from occipital to other regions (occipito-frontal propagation of SSVEP/PPR), (b) a reduced repertoire / entropy of spatial patterns in PS vs NPS. Constraint: with ~19 channels and 5-ICA-component reconstruction the spatial repertoire is small and volume conduction mixes "spread" with field spread; prefer source-level or lag-insensitive measures and compare against channel-shuffled surrogates.
- Ayahuasca/psychedelics: this DMF with FIC is the base model later used for 5-HT2A gain modulation (Deco et al. 2018; Herzog et al. 2023). Its claim that FIC widens the good-fit region means "distance to bifurcation" estimated from such models is weakly identified, so model-based criticality claims about psychedelic states should be treated cautiously.
- Copy: bias-corrected entropy of binarised patterns (Treves-Panzeri quadratic extrapolation) if we compute pattern entropy of thresholded EEG events (e.g. in `avalanches_dynamics/patterns.py`): entropy of binary patterns is strongly biased with limited samples.

## Key equations / definitions
- I_E,i = WE I0 + w+ J_NMDA S_E,i + G J_NMDA sum_j C_ij S_E,j - J_i S_I,i + I_ext; I_I,i = WI I0 + J_NMDA S_E,i - S_I,i + lambda G J_NMDA sum_j C_ij S_E,j.
- r = (a I - b) / (1 - exp(-d (a I - b))).
- dS_E/dt = -S_E/tau_NMDA + (1 - S_E) gamma r_E + sigma nu; dS_I/dt = -S_I/tau_GABA + r_I + sigma nu.
- Stationary covariance: A P + P A^T + Q = 0. Fisher information FI = mu'^T P^-1 mu' + 1/2 Tr[(P' P^-1)^2].
- Pattern entropy H = -sum p_i log2 p_i, corrected by H(f) = H0 + k1/(fK) + k2/(fK)^2.

## Related papers cited that we should know
- Wong & Wang 2006: reduced NMDA mean field (basis of the DMF).
- Deco & Jirsa 2012: ongoing cortical activity at rest, criticality, multistability and ghost attractors.
- Deco et al. 2013 (a, b): resting-state spiking/mean-field whole-brain models.
- Honey et al. 2007, 2009; Ghosh et al. 2008; Deco et al. 2009: resting-state models fitting best near criticality.
- Renart et al. 2010: asynchronous state via E/I balance; Tetzlaff et al. 2012: decorrelation by inhibitory feedback.
- Shew et al. 2011: information capacity maximised when excitation is balanced by inhibition (criticality).
- Hagmann et al. 2008: structural core of human cortex.
- Abbott & Dayan 1999: Fisher information with correlated variability.
- Treves & Panzeri 1995: entropy bias correction.
