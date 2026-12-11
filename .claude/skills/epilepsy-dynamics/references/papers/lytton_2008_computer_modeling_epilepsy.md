# Computer modeling of epilepsy
- Lytton WW. 2008. Nature Reviews Neuroscience 9(8):626-637. DOI: 10.1038/nrn2416. Source: PubMed Central PMC2739976 (author manuscript, full text incl. boxes and figure legends)
- Type: review
- Read: full

## Question
How can computer models at different levels (stochastic, lumped/mean-field, detailed network) tie together the multiscale, multifactorial causes of epilepsy, focusing on childhood absence epilepsy and mesial temporal lobe epilepsy (MTLE)?

## Data and methods
No new data. Model classes reviewed: static models (databases, ontologies, graphs), stochastic models (Poisson, Markov, hidden Markov), lumped deterministic models (Wilson-Cowan-type; Lopes da Silva 2003 absence model; Wendling 2002 MTLE model), detailed compartmental network models (dentate gyrus sprouting; van Drongelen 2005 neocortical model, 656 neurons, 4 cell types).

## Main results (points worth keeping)
- Epilepsy as "dynamical disease": disorder of the brain's own dynamics.
- "River of epilepsy" (Fig. 1): multifactorial causes; combining two epilepsy genes can reduce seizure propensity; a single mutation gives different phenotypes in different brains.
- Seizure timing: Poisson for some, but clustering/cyclicity in others; two-state (seizure-prone vs resistant) models; an HMM with Normal / Pre-seizure / Seizure states (only Seizure observable) shows frequent Pre-seizure <-> Seizure transitions (a cause of clustering) and that prediction is only meaningful if a pre-seizure state exists.
- Clinical course: 3-state Markov (initial / remission / relapse) fit to 602 children: ~20% never remit; ~70% in remission after 4-5 years (Berg et al. 2004).
- Two routes to seizure in lumped models: (1) absence (Lopes da Silva 2003, Fig. 3): bistability, normal and seizure attractors separated by a separatrix; in the epileptic brain the attractors are closer so noise triggers transitions -> no pre-seizure state, unpredictable; (2) MTLE (Wendling 2002, Fig. 4): a slow parameter (dendritic slow inhibition) drifts through parameter space from normal through pre-seizure patterns to seizure -> predictable. A drifting parameter is really a slow state variable.
- Detailed models: dentate gyrus sprouting yields maximal activation at intermediate pathology (sprouting + hilar cell loss); a few surviving mossy cells suffice for propagation; sprouting makes the graph more small-world (hubs).
- Disexcitatory ictogenesis: in van Drongelen's neocortical model, REDUCING excitatory strength produced seizure-like bursting; later confirmed in mouse slices. E/I balance is not a universal explanation; in absence, inhibition is effectively excitatory via thalamic rebound bursts.
- Drug "dirtiness" (multiple targets) may be essential for efficacy.

## Claims about criticality / dynamics and the evidence behind them
- Brain dynamics live on low-dimensional attractors (justification for lumped models), supported by the existence of distinct EEG rhythms (argument, not test).
- Predictability depends on transition type (noise-induced in bistable vs parameter-driven): conceptual, from models.
- "Critical periods" in development mentioned in the sense of vulnerable windows, not criticality.

## Limitations and criticisms
- Stated: detailed models are opaque (attractors not visualizable); no wiring diagram; computational cost.
- Own: older review (2008), no network/whole-brain personalized models; the claim that noise-induced seizures have no precursor ignores possible slow modulation of the barrier height (later work on multiday rhythms shows risk does vary).

## Relevance to this project
- PPR: the absence/bistable picture (Lopes da Silva 2003) is the classic frame for the PPR as an input-triggered jump between coexisting attractors; flashes act as perturbations rather than noise. Distinguishing this from a parameter-drift route (Wendling 2002) is exactly what could be probed by looking for pre-PPR changes in our IPS trials (variance, autocorrelation, spectral shifts).
- Chaos/criticality axes: an attractor-switching (bistable) mechanism predicts no critical slowing before the PPR; a bifurcation route predicts slowing. Our indices (autocorrelation, avalanche statistics) during the seconds before PPR onset in PS patients are the test, with the caveat that IPS-locked responses dominate and must be removed first.
- Scalp limits: ~19 channels and 5-ICA reconstruction cannot isolate thalamocortical loops; lumped models should be fitted at component level.

## Key equations / definitions
- Dynamical system = equations + parameters + initial conditions; attractor; separatrix; noise-induced vs parameter-induced transition.
- Disexcitatory ictogenesis: seizure-like activity from reduced excitation.

## Related papers cited that we should know
- Lopes da Silva et al. 2003 - bistable absence model (noted in dynamical-systems-brain).
- Wendling et al. 2002 - MTLE lumped model; slow dendritic inhibition reduction (no full text in our list).
- van Drongelen et al. 2005 - disexcitatory seizure transition in a detailed neocortical model.
- Berg et al. 2004 - 3-state Markov model of childhood epilepsy course.
- Ref. 162 (authors not named in text) - hidden Markov model (Normal, Pre-seizure, Seizure) to evaluate seizure-prediction algorithms.
