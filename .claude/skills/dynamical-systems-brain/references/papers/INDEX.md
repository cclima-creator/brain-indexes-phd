# Reading notes: index

| file | authors year | title | type | takeaway |
|---|---|---|---|---|
| scheffer_2009_early_warning_signals.md | Scheffer et al. 2009 | Early-warning signals for critical transitions | review | Critical slowing down (variance, lag-1 AC, recovery time) before bifurcations; none for noise-induced jumps → test before PPR to separate mechanisms. |
| lopesdasilva_2003_epilepsy_dynamical_disease.md | Lopes da Silva et al. 2003 | Epilepsies as dynamical diseases | review/model | Three routes to seizure; photosensitive epilepsy is the mixed reflex route (gamma-harmonic phase clustering higher before paroxysm). |
| saggio_2020_seizure_dynamotypes.md | Saggio et al. 2020 | A taxonomy of seizure dynamotypes | empirical + model | 4×4 onset/offset bifurcations from ISI/amplitude scaling; SubH onsets act as resonators (PPR frequency dependence). |
| stefanescu_2012_computational_models_epilepsy.md | Stefanescu et al. 2012 | Computational models of epilepsy | review | Suffczynski 2004 bistable thalamocortical model: brief stimulus triggers, phase-timed one stops spike-wave. |
| iasemidis_1990_lyapunov_ecog_seizures.md | Iasemidis et al. 1990 | Phase space topography and Lyapunov exponent of ECoG | empirical (n=1) | λmax drops at onset; no surrogates; reflects rhythmicity. |
| espinoso_2022_phase_irregularity_eeg.md | Espinoso & Andrzejak 2022 | Phase irregularity in epilepsy EEG | method | Hilbert phase-velocity measures + IAAFT surrogates; cheap univariate entrainment index to add. |
| glaba_2023_phase_synchronization_absence.md | Glaba et al. 2023 | EEG phase synchronization during absence seizures | empirical | Scalp phase synchrony 0.28 → 0.79 in absences; inflated by volume conduction and reference. |
| yakovleva_2020_lyapunov_lzc_mse_focal_epilepsy.md | Yakovleva et al. 2020 | Nonlinear dynamics in structural focal epilepsy | case study (n=1) | Cautionary: Lyapunov estimators disagree; no statistics. |
| hodgkin_1952_membrane_current_excitation.md | Hodgkin & Huxley 1952 | Membrane current and excitation | model | (see note) |
| hansel_1993_phase_dynamics_hh.md | Hansel et al. 1993 | Phase dynamics for weakly coupled HH neurons | model | (see note) |
| carlu_2019_mean_field_hh.md | Carlu et al. | Mean-field approach from IaF to HH | model | (see note) |
| fulcher_2013_highly_comparative_tsa.md | Fulcher, Little & Jones 2013 | Highly comparative time-series analysis | method | 200 of 9,613 methods reproduce the full set; ApEn/SampEn/LZ/entropy cluster together; DFA on self-affine series ~ simple linear statistics: check any new complexity index for redundancy. |
| fulcher_2017_hctsa_software.md | Fulcher & Jones 2017 | hctsa: automated time-series phenotyping | method | 7,749 features with permutation/FDR selection; SampEn(2, 0.15) a top feature, our MSE setting. |
| fulcher_2013_2017_hctsa_riassunto.md | the author's summary (no date) | Riassunto tecnico hctsa | summary | Secondary summary with some errors; catch22 = fast option, hctsa = exploratory. |
| stilo_nd_sax_symbolic_representation.md | Stilo (no date) | SAX symbolic representation (slides) | method | Our LZ median binarization is the 2-letter no-averaging case of SAX: a way to test LZ sensitivity to symbolization. |
| cofre_2025_entropy_complexity_review.md | Cofré & Destexhe 2025 | Entropy and complexity tools across scales | review | Catalogue of entropy/complexity measures with pitfalls (noise, filtering, parameters, non-stationarity); no redundancy analysis. |
| lau_2022_eeg_complexity_review.md | Lau, Pham, Chen & Makowski 2022 | Complexity measures for EEG | review | Predictability vs regularity measures; Katz FD and LZC robust on short noisy EEG; consistent consciousness findings, mixed psychiatric ones; high values may mean randomness. |
| steeghsturchina_2025_macroscopic_var_eeg.md | Steeghs-Turchina, Srinivasan, Nunez & Nunez 2025 | Slow-wave EEG from simple statistical models of long-range connections | model | A linear 5-region VAR with tractography delays reproduces alpha peaks and coherence: a natural linear null model for Chaos indices. |
