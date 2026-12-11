# Patient-Specific Network Connectivity Combined With a Next Generation Neural Mass Model to Test Clinical Hypothesis of Seizure Propagation
- Gerster M, Taher H, Škoch A, Hlinka J, Guye M, Bartolomei F, Jirsa V, Zakharova A, Olmi S. 2021. Frontiers in Systems Neuroscience 15:675272. DOI: 10.3389/fnsys.2021.675272. Source: PubMed Central PMC8440880 (full text; Supplementary Material, including patient tables and the extension to periodic/bursting dynamics, not included). Authors verified against PubMed record PMID 34539355.
- Type: modelling study (whole-brain network of exact mean-field neural masses on individual connectomes)
- Read: partial (introduction, methods, healthy-subject results, patient recruitment results and discussion read; section 3.2.1 on patient bifurcation diagrams only skimmed; supplementary not available)

## Question
Using a "next-generation" neural mass model (exact mean field of quadratic integrate-and-fire neurons, Montbrió-Pazó-Roxin 2015) on individual diffusion-MRI connectomes, how do excitability and network topology shape recruitment of regions after a brief perturbation, and does the simulated recruitment order match the clinically and SEEG-defined propagation zone (PZ)?

## Data and methods
- Connectomes: 20 healthy subjects (Prague, 30-direction DTI, AAL 90 regions) and 15 drug-resistant focal epilepsy patients (Marseille, 64-direction DTI, 88 regions; the text names both Desikan-Killiany and AAL2 for the patient parcellation).
- Node model: two variables per region, population rate r and mean voltage v (Eq. 5), excitatory only, instantaneous synapses, Lorentzian heterogeneity Δ = 1, τ_m = 20 ms. Coupling J_kk = 20 (recurrent), J_kl = 5·σ·normalized SC. Each node is bistable between low-activity (LA, stable node) and high-activity (HA, stable focus) states; no limit cycle.
- Protocol: adiabatic up/down sweeps of mean excitability η̄ (-50 to 10) to map hysteresis; then a rectangular current pulse (I_S = 10, 0.4 s) to one node (or all clinical EZ nodes) and count/time recruitments to HA. Excitability homogeneous or Gaussian (SD 0.1).
- PZ references: clinicians' PZ (PZ_Clin) and SEEG PZ (PZ_SEEG: ≥ 30% of maximal 1-50 Hz signal energy, not in EZ). Graph measures: strength, weighted clustering, shortest path, betweenness.

## Main results
- Network shows hysteresis wider than the single node; between the LA and HA thresholds there is complex multistability among many LA/HA configurations, so a kick to one node can trigger a cascade ("domino") of recruitments.
- Low η̄ (e.g. -9.54): stimulated node stays in HA alone ("asymptomatic" event). Higher η̄ (e.g. -6.3): generalized recruitment. Generalization threshold fluctuates in (-7, -5) across nodes and subjects; thresholds correlate with node strength, clustering and shortest path ("a region well connected is a region well recruited").
- Healthy, averaged: first recruited area has weight ~0.25 to the EZ and is recruited within ~156 ms. Recruitment time falls with stimulus amplitude (saturating near I_S ≈ 40) but not with pulse duration; recruitment order nearly stable.
- Patients (η̄ = -7.5, σ = 1.25; E1 and E11 needed higher η̄): PZ_Clin and PZ_SEEG among the earliest recruited for most patients; all PZ_Clin among the first 10 for 5 patients (E4, E5, E6, E9, E15), all PZ_SEEG for 3 (E2, E3, E6). Poor matches (E1, E8, E11, E14) were patients the authors judge to have a misidentified EZ given surgical outcome.
- First recruited area always has the strongest weight to the EZ; later recruitment follows a chain reaction through already-recruited areas.
- Recruitment faster and higher-frequency gamma (>200 Hz) in patients than in controls at the same η̄ (confounded by different scanners/pipelines, as authors note).

## Claims about criticality / dynamics and the evidence behind them
- Seizure-like event = stimulus-induced jump from LA to HA in a multistable network (a perturbation-driven transition between coexisting attractors, not a bifurcation). The authors stress it is not a true seizure: no self-sustained oscillation, only damped oscillations toward a focus.
- They link this to stimulation-induced self-terminating responses in an excitable medium as an alternative to slow parameter-modulation accounts. Evidence: simulation only.
- They mention near-critical neuronal cascades in a related delayed model (Rabuffo 2020) but do not test criticality here.

## Limitations and criticisms
- No inhibition, no synaptic kinetics, no limit cycle: cannot reproduce depth-EEG seizure waveforms, by the authors' own statement.
- Excitability chosen by hand (and changed for two patients) to obtain ≥ 90% recruitment; no fitting to data, no statistical model comparison against a trivial "strongest connection to EZ" predictor, which the results suggest would do nearly as well.
- Healthy and patient connectomes come from different scanners/pipelines; small cohort (15); validation qualitative (first-10 lists).
- The "exact" micro-macro link is not exploited in this study.

## Relevance to this project
- Most directly relevant mechanism for PPR: IPS is literally a repeated external current pulse to (visual) nodes. In this model a perturbation either stays local (asymptomatic) or recruits a cascade, depending on excitability. This maps naturally onto PS vs NPS: same stimulus, different background excitability or coupling, different spread. A minimal occipital-driven multistable network with flicker-rate pulse trains is a testable model class for PPR.
- Predicts that recruitment order follows the strongest connections from the stimulated node (occipital → parietal/temporal → frontal), and that recruitment latency drops with stimulus intensity but not duration. Latency vs flash intensity/frequency is in principle measurable in IPS trials.
- Spread here is fast (~100s of ms); with 19 scalp channels and volume conduction, lag estimates between neighbouring electrodes are unreliable; analyses on 5 ICA components can only resolve coarse posterior vs anterior timing.
- The model has no oscillatory attractor, so it cannot by itself explain the rhythmic spike-wave content of a PPR; it gives a recruitment skeleton, not waveforms.

## Key equations / definitions
- τ_m dr_k/dt = Δ/(τ_m π) + 2 r_k v_k
- τ_m dv_k/dt = v_k² + η̄_k + I_B + I_S^(k)(t) − (π τ_m r_k)² + τ_m Σ_l J_kl r_l
- J_kl = σ·5·J̃_kl (k ≠ l), J_kk = σ·20; J̃ = SC normalized by its maximum.
- Asymptomatic event: only stimulated node stays in HA; generalized event: (nearly) all nodes reach HA.

## Related papers cited that we should know
- Montbrió, Pazó & Roxin 2015 (exact QIF mean field); Ott & Antonsen 2008.
- Proix et al. 2017, 2018; Olmi et al. 2019 (same Marseille data, Epileptor-based propagation predictions).
- Rabuffo et al. 2020 (delayed next-generation network, near-critical cascades at rest).
- Goodfellow et al. 2011, 2012 (spatio-temporal transients in excitable media as alternative to parameter modulation).
- Creaser et al. 2020 (domino-like recruitment).
