# Optimization of surgical intervention outside the epileptogenic zone in the Virtual Epileptic Patient (VEP)
- An S, Bartolomei F, Guye M, Jirsa V. 2019. PLoS Computational Biology 15(6):e1007051. DOI: 10.1371/journal.pcbi.1007051. Source: PubMed Central PMC6594587 (full text XML)
- Type: model / method (personalized TVB Epileptor networks + modularity analysis)
- Read: full main text, methods, supplementary figure captions; supplementary tables (TZ lists, clinical data) not available

## Question
When the EZ cannot be resected (eloquent or multifocal), can personalized brain network models find target zones (nodes to resect or tracts to cut) outside the EZ that stop seizure propagation while preserving normal network function?

## Data and methods
- 7 drug-resistant patients from the Marseille VEP cohort (structural data; clinical details from Proix 2017). Connectome: SCRIPTS pipeline, Desikan-Killiany 68 cortical + 16 subcortical = 84 nodes; streamline counts and tract lengths (delays).
- Target-zone (TZ) derivation: Newman spectral modularity (B_ij = A_ij - α k_i k_j / 2m; Q), resolution α swept 0.5-1.5 in steps of 0.25, plus a constraint forcing inoperable nodes and neighbours into the same module; EZ module split again into sub-modules; target nodes/edges = those linking the EZ sub-module to others.
- Effectiveness: 6D Epileptor (TVB) with permittivity coupling and delays; x0 = -1.6 in EZ; all other nodes x0 between -2.150 and -2.095 (PZ-like, worst case: almost whole brain recruitable); I1 = 3.1, I2 = 0.45, γ = 0.01, τ0 = 6667, τ2 = 10; Gaussian noise SD 0.0003 on x2, y2. Suppression ratio SR = (N_before - N_after)/N_before x 100 (recruited nodes).
- Safety: replace Epileptors by generic 2D oscillators near a supercritical Andronov-Hopf (damped oscillations; τ = 1, a = -0.5, b = -15, c = 0, d = 0.02, e = 3, f = 1, g = 0); 2.5 s pulse at sites reproducing 8 resting-state networks (Spiegler et al.); PCA (3 PCs) of responses before surgery (mode-level cognitive subtraction); similarity coefficient per node; unsafe if mean similarity < 0.75 -> "critical node" added to inoperable set and modularity repeated (feedback loop).

## Main results
- Patient IL (EZs: right lingual and right parahippocampal): modular structure Q = 0.3912 (7 modules), initial TZ 3 nodes / 8 edges; SR 95.65% (nodes), 91.30% (edges). Removing initial target nodes disrupted the memory network (left cerebellar cortex critical: mean similarity 0.58 with stimulation of lateral occipital). After feedback (Q = 0.3995, 8 modules): SR 89.86% (3 nodes), 85.51% (5 edges), all RS networks similarity > 0.75. Random removal of 3 nodes: SR 31.88%.
- Multiple TZ variants per patient (IL: final 7 node variants, 9 edge variants). Edge disconnections are generally safer than node resections. Some patients have no safe node target, only edges (CJ, CV).
- Systematic EZ placement (patient CV): most frequent target node right postcentral; edge left supramarginal-postcentral. Frequency of initial target nodes correlates with node strength (r = 0.7842) but final (safe) ones less so (r = 0.3059). Superior frontal cortex is often the critical (unsafe) node - high strength, removal distorts visual, working-memory, ventral-stream and default-mode responses.

## Claims about criticality / dynamics and the evidence behind them
- Normal function is operationalized as the network's transient response to perturbation around a stable focus near a Hopf bifurcation ("working distance to the critical point" set by connectivity): nodes near criticality show longer damped responses. This is a bifurcation-proximity (not avalanche) notion of criticality.
- Seizure spread can be confined by cutting inter-module hubs; evidence purely in silico.

## Limitations and criticisms
- Stated: no clinical validation (interventions outside EZ are outside routine); uniform excitability for all non-EZ nodes (cerebellum appears as target although it is rarely recruited); one node per region; changed responses after surgery assumed harmful although cognition can improve.
- Own: worst-case near-threshold excitability everywhere makes nearly any hub important; safety threshold 0.75 and 3 PCs are arbitrary; similarity of simulated stimulus responses is a weak proxy for cognition; modularity of tractography matrices is resolution-dependent.

## Relevance to this project
- Axis: Synchrony/networks and the criticality axis (distance to Hopf bifurcation; perturbation-response as a probe of dynamics - analogous to how IPS probes the visual system).
- PPR: the "safety" paradigm is conceptually what IPS does: a periodic stimulus to visual cortex with a network response. In PS patients the visual node behaves as if closer to an instability (response grows into a PPR instead of a damped/entrained response). The model suggests measuring the decay of the stimulus-evoked response (damping, after-discharge duration after the flash train stops) as a distance-to-instability marker in PS vs NPS - feasible with scalp EEG (posterior channels; post-train decay of SSVEP).
- Patient IL has lingual/parahippocampal EZs and lateral occipital stimulation probes the "memory" network in their table (note: the Table 1 layout in the XML is ambiguous about which site corresponds to which RS network).
- EEG limits: no region-level resolution in our 19-channel AC-coupled, volume-conducted, 5-ICA-reconstructed data; useful only as a conceptual/model reference.

## Key equations / definitions
- Modularity: B_ij = A_ij - α k_i k_j/(2m); Q = (1/4m) Σ_ij B_ij s_i s_j.
- SR = (N_bef - N_af)/N_bef x 100%.
- Generic 2D oscillator: dv/dt = dτ(-f v^3 + e v^2 + g v + w + Σ K_ij (v_j(t - τ_ij) - v_i)); dw/dt = (d/τ)(c v^2 + b v - w + a). (As printed the coupling term reads v_i(t - τ_ij) - v_i; presumably v_j.)

## Related papers cited that we should know
(Reference list not in the PMC XML; * = identified from context.)
- Spiegler et al. 2016 (eNeuro) - stimulating single regions reproduces resting-state networks in TVB (named in text).
- Hutchings et al. 2015 (PLoS Comput Biol) - predicting surgery targets by transition times in structural-connectome models (named in text).
- Sinha et al. 2017 (Brain) - functional-network model predicts surgical outcome (named in text).
- Baxendale et al. - memory improvement after temporal lobe surgery (named in text).
- *Proix et al. 2017 (Brain); *Jirsa et al. 2017 (NeuroImage) - VEP framework.
- *Olmi et al. 2019 / *Goodfellow et al. 2016 / *Lopes et al. 2017 - non-EZ removal can reduce seizures (refs 40, 42).
