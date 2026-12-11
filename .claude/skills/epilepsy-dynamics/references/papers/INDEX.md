# Reading notes — epilepsy dynamics

One file per paper (template: same as the other skills: claim, methods, key results with numbers,
limits, relevance to our 4 axes and the PPR dataset). Already read in other skills:
- Lopes da Silva et al. 2003 → `../../../dynamical-systems-brain/references/papers/`
- Saggio et al. 2020 → `../../../dynamical-systems-brain/references/papers/`
- Stefanescu et al. 2012 → `../../../dynamical-systems-brain/references/papers/`
- Scheffer et al. 2009 → `../../../dynamical-systems-brain/references/papers/`
- Iasemidis 1990 → `../../../dynamical-systems-brain/references/papers/`
- Millán 2024 (epidemic spreading), Ghosh/Dallmer-Zerbe 2025 (amplitude entropy), Makaram 2026 (low-entropy zones), Deco 2014 (FIC) → `../../../dynamical-systems-brain/references/papers/`
- Meisel 2012, Zimmern 2020 → `../../../criticality-literature/references/papers/`

| file | paper | one line |
|---|---|---|
| jirsa_2014_epileptor_seizure_dynamics.md | Jirsa et al. 2014 | On the nature of seizure dynamics | model + empirical | Onset/offset bifurcations give 16 classes; saddle-node onset / homoclinic offset dominates (20/24 patients) and is modelled by the 5-variable Epileptor; stimulation, noise and osmolarity are separate routes to onset; there is a post-seizure refractory period. |
| baud_2018_multiday_rhythms_seizure_risk.md | Baud et al. 2018 | Multi-day rhythms modulate seizure risk in epilepsy | empirical | Interictal activity has circadian and multidien (mostly 20-30 d) cycles in 37 patients; seizures cluster on the rising phase (risk ratio about 6.8). |
| maturana_2020_critical_slowing_seizure_susceptibility.md | Maturana et al. 2020 | Critical slowing down as a biomarker for seizure susceptibility | empirical + model | Autocorrelation and variance of iEEG cycle daily and over multiple days and forecast seizures (sensitivity 77-84%); no surrogate test and not specific to an approaching seizure. |
| chang_2018_loss_resilience_seizures.md | Chang et al. 2018 | Loss of neuronal network resilience precedes seizures | empirical + model | Slices show critical slowing down before seizures; the same perturbation delays seizures far from the bifurcation and triggers them near it; human data split 4 vs 4 of 12. |
| perezcervera_2021_perturbations_slowfast_prc.md | Pérez-Cervera & Hlinka 2021 | Perturbations both trigger and delay seizures (slow-fast oscillators) | model | Whether pulses delay or trigger seizures depends on the slow vector field; models with identical seizures can respond to stimulation very differently. |
| saggio_2022_phenomenological_mesoscopic_seizure_models.md | Saggio & Jirsa 2022 (arXiv 2020 preprint) | Phenomenological mesoscopic models for seizure activity | review | Onset routes: noise-induced, slow-variable bifurcation, network-dependent; excitability = distance to bifurcation; vocabulary for Virtual Epileptic Patient-style models. |
| wilkat_2019_no_critical_slowing_seizures.md | Wilkat, Rings & Lehnertz 2019 | No evidence for critical slowing down prior to human epileptic seizures | empirical | 28 patients, 105 seizures, ROC and surrogates: no general slowing before seizures (mostly speeding up, 24 h cycle dominates); suggests noise- or rate-induced tipping. |
| petkov_2014_network_degree_ictogenicity.md | Petkov, Goodfellow, Richardson & Terry 2014 | Network structure in seizure onset | model on scalp EEG | 19-channel EEG networks of IGE have higher degree and higher BNI in bistable nodes; degree inflated by volume conduction. |
| lopes_2018_ictal_bni_surgery.md | Lopes et al. 2018 | Ictal brain network ictogenicity | model + iEEG | BNI rises at onset in 8/16 patients; in those it separates outcome; small n. |
| goodfellow_2016_bni_surgery_outcome.md | Goodfellow et al. 2016 | BNI predicts surgery outcome | model + ECoG | Node ictogenicity and ΔBNI separate outcome (AUC 0.87, n = 16); discharges do not show where the mechanism is. |
| proix_2017_connectome_seizure_propagation.md | Proix, Bartolomei, Guye & Jirsa 2017 | Structure and modelling predict propagation | model + SEEG/DTI | Epileptor on connectomes predicts propagation above chance; reduces to EZ link weights; patient connectomes not clearly better. |
| schroeder_2020_seizure_pathways_timescales.md | Schroeder et al. 2020 | Seizure pathways change on circadian and slower timescales | empirical iEEG | Each patient has a spectrum of pathways; closer seizures more alike; slow drift (77%) and circadian (32%) components. |
| cook_2014_long_memory_seizure_times.md | Cook et al. 2014 | Long-memory processes in the epileptic brain | empirical iEEG | Inter-seizure intervals slope −1.5, H 0.66-0.77; no MLE or rate surrogates: not evidence of criticality. |
| zaveri_2020_network_theory_controversies.md | Zaveri et al. 2020 | Controversies on the network theory of epilepsy | debate | Six pro/contra debates incl. Meisel (SOC fails) vs Lehnertz (resilience rises, no CSD). |
| olmi_2019_controlling_seizure_propagation.md | Olmi et al. 2019 | Controlling seizure propagation | model | Cutting a few links found by linear stability stops simulated spread; in silico only. |
| an_2019_vep_surgery_outside_ez.md | An, Bartolomei, Guye & Jirsa 2019 | Surgery outside the EZ in the VEP | model | Modularity-based targets suppress simulated spread 85-96%; edge cuts safer than node removal. |
| lytton_2008_computer_modeling_epilepsy.md | Lytton 2008 | Computer modeling of epilepsy | review | Noise-induced seizures have no pre-seizure state, parameter-drift ones do; seizures can arise from reduced excitation. |
