# Computer modeling of epilepsy
- Lytton WW. 2008. Nature Reviews Neuroscience 9(8):626-637. DOI: 10.1038/nrn2416. Source: PubMed Central PMC2739976 (author manuscript, full text XML)
- Type: review
- Read: full (text, boxes, figure captions)

## Question
How can computer models at different scales (stochastic, lumped/neural mass, detailed neuronal networks, static database/graph models) help understand, classify, predict and treat epilepsy, illustrated with childhood absence epilepsy and medial temporal lobe epilepsy (MTLE)?

## Data and methods
- Narrative review; no new data. Worked examples taken from published models:
  - Stochastic: Poisson vs clustered seizure times; two-state (seizure-prone/resistant) Markov models; 3-state hidden Markov model (Normal, Pre-seizure, Seizure; only Seizure observed) to evaluate prediction algorithms (Wong et al. 2007); 3-state Markov model (initial, remission, relapse) of clinical course in 602 children (Berg et al. 2004).
  - Lumped deterministic: Wilson-Cowan basis; Lopes da Silva et al. 2003 bistable absence model (Fig. 3); Wendling et al. 2002 MTLE model (Fig. 4: slow vs fast inhibition parameter plane, route to seizure by reducing slow dendritic inhibition).
  - Detailed networks: dentate gyrus sprouting/hilar cell loss with graph analysis (Dyhrfjeld-Johnsen/Morgan & Soltesz type models); van Drongelen et al. 2005 656-neuron neocortical model (4 cell types) where reducing excitatory coupling produces seizure-like bursting ("disexcitatory ictogenesis"), later confirmed in mouse slices.

## Main results (as reviewed)
- Childhood epilepsy Markov model: ~20% never remit; ~70% in remission after 4-5 years; remission persistence similar for 1-3 years to remit, slightly lower at 4 years.
- HMM of prediction: frequent pre-seizure <-> seizure transitions explain clustering; meaningful prediction requires a pre-seizure state.
- Absence (bistable) model: attractors close together -> noise triggers seizures -> no pre-seizure state -> not predictable from EEG, but triggers can be identified and avoided.
- MTLE (Wendling): parameter drift through normal -> pre-seizure -> seizure regions -> predictable seizures (slow parameter must be promoted to a slow state variable).
- DG model: maximal activity at intermediate pathology (sprouting + hilar cell loss); few surviving mossy cells suffice for propagation; sprouting makes the network more small-world (hubs).
- Detailed neocortical model: seizures from reduced excitation, contrary to the E/I-imbalance view; inhibition can be effectively excitatory (thalamic rebound bursts in absence).

## Claims about criticality / dynamics and the evidence behind them
- Epilepsy as a "dynamical disease" (Mackey & Glass); brain dynamics confined to low-dimensional attractors, justifying lumped models.
- Two routes to seizure: noise-induced transition between coexisting attractors (unpredictable) vs slow parameter change (predictable pre-ictal state). Different mechanisms can coexist even within one patient.
- No avalanche-type criticality discussed; "critical periods" only in a developmental sense.

## Limitations and criticisms
- Stated: many works omitted; detailed models are hard to interpret in terms of attractors; lack of wiring diagrams and computing power.
- Own: 2008 vintage - predates Epileptor (2014), dynamotypes, VEP, BNI and the critical-slowing-down debate; claims about unpredictability of bistable seizures were later nuanced (excitability fluctuations and multidien cycles make even noise-driven seizures partly forecastable).

## Relevance to this project
- Axes: Chaos/dynamics (attractors, bistability) and Power (Wendling model parameters map to spectral changes).
- PPR: the photoparoxysmal response is a reflex, stimulus-triggered transition; in the Lytton/Lopes da Silva framing the IPS acts as the perturbation (or as a slow drive that deforms the attractors). Photosensitive patients would be those whose seizure attractor lies close to the normal one (small barrier) so a periodic visual input pushes the state across; this predicts no pre-PPR warning in the bistable case but a dependence on stimulus parameters (flash frequency, duration). The "disexcitatory" and "inhibition can excite" examples are a reminder that "cortical hyperexcitability" in photosensitivity need not mean simply more excitation (e.g. GABAergic rebound or resonance).
- Scalp EEG limits (19 channels, volume conduction, 5-ICA reconstruction, AC-coupled) do not affect the conceptual message; but low-dimensional attractor reconstructions from our data are bounded by the ~5 independent components.

## Key equations / definitions
- None explicit (conceptual; Markov and HMM state descriptions; Wilson-Cowan excitatory/inhibitory populations).

## Related papers cited that we should know
- Lopes da Silva et al. 2003 (Epilepsia) - bistable absence model (Fig. 3).
- Wendling et al. 2002 (Eur J Neurosci) - MTLE neural mass model (Fig. 4).
- van Drongelen et al. 2005 (J Clin Neurophysiol / Prog Brain Res) - seizures from decreased excitation in a detailed model.
- Berg et al. 2004 - Markov model of childhood epilepsy outcome.
- Wilson & Cowan 1972 - population model basis.
- Mackey & Milton / Glass - epilepsy as dynamical disease (ref 59).
(Names above are given in the figure captions/text; exact years of some are from captions.)
