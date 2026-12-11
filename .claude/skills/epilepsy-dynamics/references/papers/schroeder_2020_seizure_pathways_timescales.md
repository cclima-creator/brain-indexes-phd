# Seizure pathways change on circadian and slower timescales in individual patients with focal epilepsy
- Schroeder GM, Diehl B, Chowdhury FA, Duncan JS, de Tisi J, Trevelyan AJ, Forsyth R, Jackson A, Taylor PN, Wang Y. 2020. PNAS 117(20):11048-11058. DOI: 10.1073/pnas.1922084117. Source: PubMed Central PMC7245106 (full text XML)
- Type: empirical (iEEG) + method + phenomenological model of variability
- Read: full main text and methods; SI Appendix (Texts S1-S12, Table S10, Figs S10.x) not available

## Question
How variable are the network evolutions ("pathways") of seizures within one patient, and do these pathways change systematically over time (circadian vs slower)?

## Data and methods
- 31 patients with refractory focal epilepsy (13 IEEG Portal: Mayo + UPenn; 18 UCLH), recordings 43-382 h; 511 seizures (mean 16.5/patient; >= 6 required). Subclinical seizures included; stimulation-triggered, noisy, status and continuous discharges excluded.
- Preprocessing: downsample to lowest fs; remove noisy channels; interpolate gaps < 0.05 s; common average reference; 4th-order zero-phase Butterworth 1-150 Hz; notch 60/120 or 50/100/150 Hz.
- FC: 10 s sliding windows, 9 s overlap; band-averaged coherence (Welch, 2 s windows, 1 s overlap) in delta 1-4, theta 4-8, alpha 8-13, beta 13-30, gamma 30-80, high gamma 80-150 Hz. Upper triangle vectors L1-normalized to sum 1 (pattern not global level), 6 bands concatenated.
- Denoising: nonnegative matrix factorization (stability NMF to choose rank), reconstruct V* = WH, renormalize. Visualization: Sammon MDS on L1 distances.
- Seizure dissimilarity: dynamic time warping (L1) between each pair of seizure FC trajectories, then mean L1 distance across warped time points.
- Temporal analysis: Spearman correlation of dissimilarity vs time between seizures; Mantel test (10,000 permutations), Benjamini-Hochberg FDR across 31 patients. Temporal correlation pattern: same correlation restricted to pairs within timescale T (0.25 d steps; >= 7 pairs).
- Models of variability: linear drift f_l = t/7 (one unit per week), circadian f_c = sin 2πt, noise N(0,1); Diss = sqrt((l D_l)^2 + (c D_c)^2 + (n D_n)^2); 1000 noise realizations per parameter set; good match MSE <= 0.02185 (5th percentile); likelihood = % good matches; decision rules with factor-2 margins.

## Main results
- Every patient shows within-patient variability; most show a continuum (spectrum) of pathways rather than discrete clusters; all frequency bands contribute. Example patient 931: dissimilarities 0.49 (similar), 1.75 (partly shared), 3.21 (distinct).
- Same clinical seizure type -> more similar, but large variability within type. No association of variability with surgical outcome or onset site.
- Dissimilarity correlates positively with time between seizures in almost all patients (ρ range -0.10 to 0.83, mean 0.45); significant in 21/31 (67.7%) after FDR. Patient 931: ρ = 0.69, p = 0.001. Not explained by medication reduction (χ^2 p = 0.96).
- Model classification: linear 17, circadian 3, linear + circadian 7, indeterminate 4. 77.4% need a slow (linear) component; 32.3% a circadian component. Some unexplained patients suggest multidien fluctuations.

## Claims about criticality / dynamics and the evidence behind them
- Claim: seizures from the same tissue do not follow one characteristic pathway; the pathway is shaped by a slowly varying background brain state (circadian and slower modulators, e.g. sleep, hormones, medication). Evidence: correlational temporal structure; mechanism not tested. They speculate about "decision points" on a framework of possible pathways and mention multistability as an alternative model.
- Implications: prediction algorithms and stimulation may need to handle multiple seizure types/pre-ictal signatures.

## Limitations and criticisms
- Stated: medication tapering and implantation effects confound slow drift; short monitoring and limited coverage; within-patient only (layouts differ).
- Own: the "linear" model is only a monotonic drift over a few days of monitoring - it cannot distinguish drift due to recovery from implantation/AED taper from genuine slow modulation; coherence with common average reference is affected by volume conduction and by reference changes; L1 normalization removes global synchrony (one of the main ictal features); DTW can align very different seizures with very different durations; threshold MSE chosen partly visually.

## Relevance to this project
- Axis: Synchrony (coherence networks per band), and state-space trajectories (`avalanches_dynamics/state_space.py`, `transitions.py`): this is exactly the trajectory-comparison logic we use for participants' trajectories in 4-axis space. Copy: DTW-based trajectory dissimilarity + Mantel test with FDR for comparing matrices; L1-normalized FC to separate pattern from level.
- PPR: within a PS patient, repeated PPRs across flash frequencies/trains could be compared as pathways; Schroeder predicts that PPRs closer in time (same session, consecutive trains) are more similar than across sessions/days, and that state (drowsiness, time of day, sleep deprivation, AED) changes the PPR pathway, not only its probability. This supports recording time of day/vigilance as covariates.
- EEG limits: with ~19 scalp channels, volume conduction and a 5-ICA-component reconstruction the coherence matrices are low-rank, so an NMF basis of rank <= 5 will be imposed by the reconstruction rather than discovered; use lag-insensitive coherence (imaginary part) or work directly on ICA source time courses. AC coupling removes slow drifts but coherence from 1 Hz upward is unaffected. Our PPR episodes are seconds long, much shorter than their 10 s windows: windows of 1-2 s would be needed.

## Key equations / definitions
- Band-averaged coherence: C_ij = |Σ_f P_ij(f)|^2 / (Σ_f P_ii(f) Σ_f P_jj(f)) over f1..f2.
- Diss(i,j) = sqrt([l D_l(i,j)]^2 + [c D_c(i,j)]^2 + [n D_n(i,j)]^2), D(i,j) = |f(t_i) - f(t_j)|.

## Related papers cited that we should know
(The PMC XML has numbered citations without the reference list: authors named in the text are certain; items marked * are identified from context.)
- *Burns et al. 2014 (PNAS) - network dynamics of the brain and influence of the epileptic seizure onset zone (finite network states during seizures).
- *Karoly et al. 2016/2018 and Baud et al. 2018 - circadian and multidien cycles of seizures and IEDs.
- Ung et al. 2016 (Brain) - variability in canine seizure onset and interictal bursts after implantation.
