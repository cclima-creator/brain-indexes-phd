# A new neuroinformatics approach to personalized medicine in neurology: The Virtual Brain
- Falcon MI, Jirsa V, Solodkin A. 2016. Current Opinion in Neurology 29(4):429-436. DOI: 10.1097/WCO.0000000000000344. Source: PubMed Central PMC5536184 (full text; reference list not in the PMC text)
- Type: review (with short worked examples in epilepsy and stroke)
- Read: full

## Question
Can a multiscale whole-brain simulator built on an individual's connectome (The Virtual Brain, TVB) turn "big data" neuroimaging into patient-specific mechanistic models usable for diagnosis and therapy planning?

## Data and methods
- TVB ingredients: (1) structural connectivity from T1w MRI (surfaces) and diffusion MRI (tractography); (2) a neural mass model at each node (library of local models); (3) lesions; simulated signals (rsfMRI, EEG) are compared to empirical functional data to fit parameters.
- Epilepsy example (Virtual Epileptic Patient, after Jirsa et al. 2016/2017): Epileptor nodes (5 state variables; fast excitatory bursters, regular spiking inhibitory population, shared slow "extracellular" variable). Excitability x0 is expressed as deviation Δx0 from the critical value x0C for seizure onset; parameter sweeps over global coupling G, a hypothalamic local coupling Ghyp, hippocampal and "other region" excitability (Fig. 2), counting seizure-like events. EZ vs propagation zone shown as a heat map of excitability.
- Stroke example ("The Virtual Therapy"): Stefanescu-Jirsa 3D model (population Hindmarsh-Rose); 20 patients; parameters previously found altered (global coupling, conduction velocity, E-I coupling) reset to control averages; gain G% = (C_vt - C_bl)/C_bl x 100, where C = Pearson correlation of simulated FC with average control empirical FC.

## Main results
- Epileptor status-epilepticus simulations: as synaptic strengths vary, spike-wave complexes shift in time relative to fast discharges; gap-junction coupling dominates synchronization; the slow variable organizes seizure progression; large spike-wave components arise from synchronized inhibitory interneuron discharges (no quantitative stats given).
- Stroke: damage vs tract count (degree) linear (precentral t = -4.35, P = 0.01; putamen t = -6.6, P = 0.003). After virtual therapy 17/20 patients' simulated FC moved closer to controls (gain 5-85.7%); biggest effect from global coupling and local excitatory-to-inhibitory coupling.

## Claims about criticality / dynamics and the evidence behind them
- Claim: a patient's brain can be represented as a dynamical system whose parameters (excitability relative to a bifurcation threshold, global coupling) are biomarkers. Evidence here is illustrative only (one modelling sketch for epilepsy, a correlation-based "therapy" for stroke).
- "Distance to seizure onset" is explicitly parametrized as Δx0 from a critical value: the conceptual basis of the VEP's epileptogenicity map.

## Limitations and criticisms
- Stated: other physiological organizations can produce the same dynamics (non-uniqueness); the global coupling parameter lacks a clear biological meaning.
- Own: promotional review; epilepsy part has no validation against outcome; the stroke "therapy gain" measures similarity of simulated FC to a group-average FC, which is circular (parameters were chosen because they differed from controls) and says nothing about behaviour. FC-fit with Pearson correlation is a weak target (many parameter sets fit equally).

## Relevance to this project
- Axis: Chaos/edge of chaos and Synchrony (whole-brain model with a single global coupling G whose sweep crosses a transition).
- PPR: a TVB-style model of IPS would drive occipital nodes periodically and ask which excitability Δx0 makes the drive trigger a seizure-like event (driven excitable system). With scalp EEG only (~19 channels, volume conduction, 5-ICA reconstruction) we cannot fit node-level x0; at most a few-region model (occipital, parietal, frontal, thalamus) fitted to sensor spectra or SSVEP responses through a forward model.
- Avoid: judging model fit by FC correlation alone; insist on dynamical features (spectra, responses to the photic drive).

## Key equations / definitions
- Excitability x0 = x0C + Δx0; Δx0 > 0 means more excitable (closer to/through the onset bifurcation).
- Virtual therapy gain G = (C_vt - C_bl)/C_bl x 100.

## Related papers cited that we should know
- Jirsa et al. 2016/2017 - The Virtual Epileptic Patient (individualized whole-brain Epileptor models).
- Jirsa et al. 2014 - Epileptor (already noted here).
- Ref. 44 (the authors' earlier stroke TVB work; names not in the PMC text) - local hyperexcitability, lower conduction velocity and local/global imbalance relate to poor motor recovery.
- Stefanescu & Jirsa (population Hindmarsh-Rose 3D model) - local model used for fMRI simulations.
