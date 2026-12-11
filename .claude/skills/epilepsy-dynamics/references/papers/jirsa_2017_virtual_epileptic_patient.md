# The Virtual Epileptic Patient: Individualized whole-brain models of epilepsy spread
- Jirsa VK, Proix T, Perdikis D, Woodman MM, Wang H, Gonzalez-Martinez J, Bernard C, Bénar C, Guye M, Chauvel P, Bartolomei F. 2017. NeuroImage 145:377-388. DOI: 10.1016/j.neuroimage.2016.04.049. Drive: https://drive.google.com/file/d/1E_w8YVbUj9m9CDMffBYzu9j8r9g-KxvE/view
- Type: model (single-patient methods demonstration)
- Read: full (all 11 pages incl. tables, figure captions, discussion; figures themselves not visible; minus signs/subscripts in the equations were garbled by extraction and are written below in the standard Epileptor form - check against the PDF)

## Question
How to build, explore, fit and use a personalized whole-brain network model (VEP) from non-invasive structural data of one patient, to reproduce seizure propagation and test interventions?

## Data and methods
- One patient: 41-year-old right-handed woman, bitemporal epilepsy, hypothalamic hamartoma on MRI. SEEG: 9 electrodes (7 left, 2 right; one in the hamartoma), 10-15 contacts each (2 mm long, 0.8 mm diameter, 1.5 mm apart); 128-channel Deltamed, 512 Hz, hardware band-pass 0.16-97 Hz. Two weeks of recording: 6 simple seizures in right hippocampus, 2 complex seizures (right hippocampus -> left hippocampus -> left temporal lobe -> hamartoma), plus a seizure triggered by stimulating the left hippocampus (spread in left temporal lobe, not to the right).
- MRI 3T Siemens Verio: T1 MPRAGE 1 mm isotropic; DTI 64 directions, b = 1000 s/mm², 2 mm isotropic.
- Structural pipeline SCRIPTS (FreeSurfer, FSL, remesher, MRtrix) -> parcellated connectivity (streamline counts) and tract lengths for The Virtual Brain (TVB).
- Node model: Epileptor (5 variables, 3 timescales; x1,y1 fast discharges; x2,y2 spike-wave and interictal spikes; z slow permittivity linked to ions, energy, oxygen). Onset by saddle-node, offset by homoclinic bifurcation, with DC shift. Parameters x0 = -1.6 (default), τ0 = 2857, τ2 = 10, I1 = 3.1, I2 = 0.45, γ = 0.01. LFP = -x1 + x2.
- Excitability x0 is the key personalized parameter: isolated node is epileptogenic (seizes autonomously) if x0 > x0c = -2.05.
- Coupling: "permittivity coupling" (Proix 2014): fast discharges x1 of region j act on slow variable z of region i through K_ij = G·C_ij (C = connectome, G global scaling); time delays neglected (only slow spread modelled, not fast synchronization).
- Zones by clinical criteria (regions involved, seizure length, recruitment delays, seizure frequency per region): EZ x0 ≥ x0c + 0.4; PZ x0c < x0 < x0c + 0.4; others x0 < x0c. Table 2 values Δx0 (from x0c): right hippocampus 1.3 (EZ), left hippocampus 0.4, left and right hypothalamus 0.4 (EZ); brainstem 0.31, left parahippocampal 0.27, left thalamus 0.24, left temporal pole 0.16 (PZ); others -0.2.
- Hamartoma: local connectivity of hypothalamus scaled by G_hyp (topology kept).
- Forward model to SEEG: point dipole in homogeneous medium, orientation ignored (Sarvas 1987); lead field sparse, most contacts see one region.
- Parameter exploration (4-D): G, G_hyp, Δx0 right hippocampus, Δx0 of other regions; output = number of recruitments of a region per fixed simulation time (Fig. 4 "navigation charts").
- Simulation: Euler-Maruyama, dt = 0.05, additive Gaussian noise only on x2,y2 (variance 0.0025), 256 steps = 1 s; output band-passed 0.16-97 Hz (Butterworth order 5) like SEEG. Stimulation = rectangular pulse on z of the stimulated region (amplitude 0.5, 2 s).
- Bayesian inversion: reduced (2-D) Epileptor, data reduced to log power above 10 Hz per contact over time (windowed Fourier, baseline-corrected to preictal, log, detrended); contacts with more high-frequency activity than neighbours; 3 nodes per contact; non-recruited nodes approximated by a constant connectivity sum; observation model x1 -> log HF power with Gaussian error; uninformative priors on initial states, x0 (bounds -4 to -1), baseline, scale, noise; seizure length free; gamma prior on connectivity from SC; Stan, automatic differentiation variational inference (ADVI).

## Main results
- With G = 10, G_hyp = 10, Δx0(right hippocampus) = 1.3, Δx0(others) = -0.2, 20 simulated seizures reproduced simple and complex seizure spread and the stimulation-triggered left-temporal seizure (qualitative match; no quantitative goodness-of-fit reported).
- Parameter maps: changing EZ excitability had little effect on seizure numbers; lowering excitability of non-EZ/PZ regions reduced seizures in left thalamus and hypothalamus; reducing hypothalamic connectivity always increased hypothalamic seizures; raising global G with high G_hyp is the only way to increase left thalamic seizures; effects are non-trivial and differ by region. Larger G_hyp with large G stabilizes thalamus, hypothalamus, parahippocampus via the residual network ("stabilization through the residual network").
- Inversion on one complex seizure: high posterior x0 for right amygdala (seizure-start contact B2); left entorhinal (propagation contact TP'2) ambiguous around threshold (stated as -2.1 here); bilateral mesial temporal EZ, consistent with clinicians. Some posteriors hit the prior bounds.
- Discussion cites Proix et al. (then under review; = Proix 2017) with N = 15 showing VEP EZ/PZ predictions correlate with clinical SEEG judgement and that individual connectomes improve prediction.

## Claims about criticality / dynamics and the evidence behind them
- Neural mass models need to be "realistic" in their dynamical repertoire, not in biophysical bottom-up detail; Epileptor derived "purely" from mathematical reasoning and claimed to give "a complete taxonomy" of seizures (strong claim; later Saggio 2020 shows more dynamotypes).
- Seizure spread is governed by slow permittivity coupling; network effects can stabilize or destabilize nodes depending on connectivity.
- Cites Deco 2014: structure-function relation maximal near criticality of global dynamics, as a justification for connectome models.
- Non-bijective mapping between model parameters (x0) and physiology (E/I balance, ions, glia): many therapies could move the same parameter, but identification is ambiguous.

## Limitations and criticisms
- Stated: inversion of nonlinear high-dimensional models is hard (multistability, noise, need long observations); neglecting delays loses fast synchronization; lesion-to-parameter translation is not obvious; HF observation lumps spike-wave and fast oscillation states.
- Own: n = 1; EZ/PZ initially set by clinicians (circular when compared with clinical opinion); fit is qualitative; posterior bounded by prior; Epileptor is a focal-onset (saddle-node/homoclinic) model with no explicit mechanism for generalized spike-wave or sensory-evoked seizures; a stimulation pulse on z is a phenomenological stand-in for electrical stimulation.

## Relevance to this project
- Axis: Chaos/dynamics and Synchrony (spread). Methodologically: model inversion and "navigation charts" (parameter maps of seizure propensity).
- PPR: the VEP shows how a stimulation-triggered seizure can be reproduced by a pulse on the slow variable of the stimulated node; analogous experiment for us would be a periodic perturbation of an occipital node and asking which parameter range (excitability, coupling to frontal/thalamic nodes) converts photic drive into a spreading generalized discharge (PPR grade 3-4) vs a confined occipital response (grade 1-2). Waltz grades map naturally onto "recruitment of PZ" in this framework.
- Inversion idea worth copying in a light form: fit a reduced model to log high-frequency/band power time courses rather than raw signals.
- Constraints: VEP depends on SEEG sparse lead fields and individual dMRI; we have neither. With ~19 scalp channels, volume conduction (dense lead field: every channel sees many regions) and 5-ICA reconstruction, regional x0 is not identifiable; AC-coupled EEG cannot show the DC shifts on which the Epileptor onset classification rests. PPR (generalized spike-wave, often stimulus-locked and self-limited) is closer to the absence-type dynamics than to Epileptor focal seizures.

## Key equations / definitions
Epileptor at node i (standard form; check signs in PDF):
- dx1/dt = y1 - f1(x1,x2) - z + I1; dy1/dt = 1 - 5x1² - y1
- dz/dt = (1/τ0)(4(x1 - x0) - z - Σ_j K_ij (x1,j - x1,i))
- dx2/dt = -y2 + x2 - x2³ + I2 + 0.002 g(x1) - 0.3(z - 3.5); dy2/dt = (1/τ2)(-y2 + f2(x1,x2))
- f1 = x1³ - 3x1² if x1 < 0; (x2 - 0.6(z - 4)²) x1 if x1 ≥ 0. f2 = 0 if x2 < -0.25; 6(x2 + 0.25) x1 otherwise. g(x1) = ∫ e^{-γ(t-τ)} x1(τ) dτ.
- EZ: origin and early organization of seizures (Talairach & Bancaud 1966); PZ: recruited but not epileptogenic by itself.

## Related papers cited that we should know
- Jirsa et al. 2014 - Epileptor (read).
- Proix et al. 2014 - permittivity coupling and the 2-D reduced Epileptor.
- Proix et al. 2017 - VEP predicts propagation in 15 patients (read).
- El Houssaini et al. 2015 - bifurcation analysis of Epileptor parameters.
- Bartolomei, Chauvel & Wendling 2008 - epileptogenicity index from SEEG.
- Deco et al. 2014 - structure-function maximal near criticality (read elsewhere).
- Burns et al. 2014 - EZ from network centrality of iEEG.
- Sanz Leon et al. 2013 - The Virtual Brain platform.
