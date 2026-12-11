# Phenomenological mesoscopic models for seizure activity
- Saggio ML, Jirsa VK. Book chapter (ch. 41) in *A Complex Systems Approach to Epilepsy*, Cambridge University Press 2022. Read as the author preprint (arXiv 2007.02783, 2020), obtained as open-access PDF via Undermind (workspace "Epilepsy dynamics – Dallmer-Zerbe 2023 reading", cite key Sag20). The published chapter may differ slightly from the preprint.
- Type: review (book chapter, theory)
- Read: full preprint text (sections 1-4 and figure captions; reference list skimmed)

## Question
Which phenomenological (dynamics-first rather than physiology-first) neural mass models of a single brain region can generate seizures, which dynamical mechanisms of onset/offset they embody, and how they are used inside patient-specific large-scale brain network models (Virtual Epileptic Patient, VEP).

## Data and methods
- Review; no new data. Conceptual tools: state space, attractors (fixed point = interictal, limit cycle = ictal), separatrix, bifurcation diagram, bistability, slow-fast decomposition, excitability parameter.
- Figure 5 taxonomy of onset mechanisms:
  - Single node, movement in state space: bistability + noise/stimulus crossing the separatrix ("noise-induced transition").
  - Single node, movement in parameter space: bifurcation (fixed point loses stability), attractor deformation; driven manually, by an independent slow wave ("slow-wave"), or by feedback from fast variables ("hysteresis loop", requires bistability), or mixed.
  - Network-requiring: excitability (nodes near SNIC/saddle, transient spikes become sustained through coupling) and deterministic intermittency (heterogeneous network bursts spontaneously; seen only in generalized-seizure models).
- Models reviewed: subcritical Hopf/Bautin normal form and Z6 model (bistable, noise-driven onset; λ = excitability = distance to subcritical Hopf); Epileptor (Jirsa 2014: fast subsystem + intermediate subsystem for spike-wave and preictal spikes via SNIC + slow "permittivity" variable with negative feedback; SN onset / SH offset); Saggio 2017/2020 model of all onset/offset bifurcation classes; Wang et al. minimal three-variable two-timescale "dictionary" of EEG patterns; Wendling-type 4-population physiological NMM used in large-scale models (SNIC excitability; Sinha 2017); Wang Y, Trevelyan et al. (spatial heterogeneity within a region -> low-amplitude fast vs high-amplitude slow onsets).

## Main results (conceptual)
- Three ingredients determine single-region seizure dynamics: (1) bifurcation structure (even when no bifurcation is crossed, it sets excitability), (2) noise (internal fluctuations and stimuli: causes onset/offset in bistable regimes, preictal spikes near onset, sustains oscillations in coupled excitable nodes; excessive noise can prevent termination), (3) multiple timescales (fast oscillation, intermediate spike-wave, slow seizure-length permittivity, ultra-slow modulators such as hormones, sleep, circadian/multidien rhythms).
- Excitability is the unifying parameter: the distance to the bifurcation that destabilizes the interictal state; it holds for both noise-driven and bifurcation-driven onsets. In bistable Bautin-type models, higher excitability = separatrix closer to the fixed point = shorter mean escape time; but then the separatrix is far from the limit cycle so seizures may not terminate by noise.
- Offset: the distribution of seizure durations points to a deterministic negative-feedback (slow variable) mechanism for offset. Onset: interictal interval distributions are mixed - highly periodic in vitro (slow variable), heterogeneous in rats with absences and in patients (more compatible with noise-induced). Both mechanisms likely coexist with patient-specific weights; ultra-slow rhythms (Baud 2018) may move the system toward the bifurcation or bring the separatrix closer.
- Dynamotypes: 16 onset/offset classes for two fast variables; SN/SH dominant in Jirsa 2014 but ~20% of patients differ; larger cohort (Saggio 2020) shows several classes needed and patients can change class over time.
- Status epilepticus: either an extra attractor coexisting with the ictal one (Epileptor bifurcation analysis, El Houssaini 2015) or failure of the slow offset mechanism when noise overrides it; or, in a physiologically inspired NMM of seizure termination (their ref. 28, Kramer et al. 2012), repeated approach to the critical transition without crossing, with frequency, power and autocorrelation changes seen in EEG/iEEG.
- Applications: VEP with patient connectome, EZ/PZ inference (Bayesian), virtual resections, multi-site minimal lesions, stimulation to push the state out of the ictal basin or to modify excitability; "steering" slow variables into safe regions of the bifurcation diagram (outside bistability). Network measures alone are not predictive; dynamics are needed. Positive results do not strictly depend on the specific node model (possibly due to coarse metrics).
- Healthy "units" with pathological connectivity can produce seizures (Terry 2012), so node and network abnormality need not be independent.

## Claims about criticality / dynamics and the evidence behind them
- Claims are theoretical, supported by cited modelling and data (Jirsa 2014, Saggio 2020, Baud 2018, Kalitzin/Suffczynski interval distributions). Seizure = emergent low-dimensional collective dynamics (collapse of degrees of freedom, "enslaving", Haken-style synergetics); slow/ultra-slow variables shape the manifold; links to "Structured Flows on Manifolds".
- No statistical-physics criticality claims; "critical transition" used only in the bifurcation sense.

## Limitations and criticisms
- Stated: phenomenological variables lack a clear physiological correlate; identifying and manipulating real slow variables is hard; validation of VEP-type models only retrospective; unclear how much dynamical realism is needed.
- Own: chapter is a perspective, not a systematic review; little discussion of how to estimate excitability from scalp EEG; the emphasis on focal epilepsy leaves reflex/generalized (e.g., photosensitive) seizures to one line ("intermittency in generalized models").

## Relevance to this project
- Axes: Chaos/dynamics (attractor landscape, timescales), Power, Synchrony.
- PPR: gives the cleanest vocabulary for framing the photoparoxysmal response under IPS. Three candidate mechanisms map onto testable predictions: (a) stimulus as a state-space kick in a bistable visual cortex (each flash is a perturbation; PPR when the cumulative kicks cross the separatrix; abrupt onset, no early-warning signals); (b) stimulus as a parameter change (flash frequency/intensity moves cortex toward a bifurcation; graded approach with growing responses, possible critical slowing); (c) network excitability (coupled visual and frontal/thalamic nodes sustain discharges that a single node cannot). Excitability = distance to the bifurcation, so PS vs NPS differences in indices (e.g., response gain, autocorrelation, avalanche branching ratio) can be read as different distances to an instability. Ultra-slow modulators (sleep deprivation, time of day) are explicitly part of the picture and should be recorded as covariates.
- What to do: classify PPR onsets in our data (abrupt vs gradual, change in baseline, frequency trends at onset/offset) as a dynamotype-like description; frequency and amplitude trajectories at PPR offset could test SH (log frequency slowing) vs other offsets. Our scalp EEG (19 channels, 5-ICA-component reconstruction, AC-coupled) cannot see DC shifts, so the SN "baseline jump" signature is not observable.
- Avoid: equating "excitability" in these models with our avalanche "criticality" (branching ratio ≈ 1): the former is distance to a bifurcation of mean activity, the latter a property of fluctuation statistics.

## Key equations / definitions
- Generic slow-fast: dx/dt = f(x, z, µ), τ dz/dt = g(x, z, α), τ >> 1 (fast variables = ictal oscillation; slow = permittivity).
- Excitability = distance of the control parameter from the onset bifurcation (e.g., λ in Bautin normal form, bistable range -1 < λ < 0 in their Fig. 3).
- Escape time = mean time for noise to carry the state across the separatrix.

## Related papers cited that we should know
- Jirsa et al. 2014 (Brain) - Epileptor, SN/SH class.
- Saggio et al. 2017 (J Math Neurosci, "Fast-slow bursters in the unfolding of a high codimension singularity") and 2020 (dynamotypes) - bifurcation classes.
- Jirsa et al. 2017 (NeuroImage) - Virtual Epileptic Patient.
- Proix et al. 2017 (Brain) - patient connectome predicts propagation.
- Kalitzin et al. 2014 ("Multiple oscillatory states in models of collective neuronal dynamics", Int J Neural Syst) - Z6 model.
- Goodfellow et al. 2016 (Sci Rep); Terry et al. 2012 (Epilepsia); Benjamin et al. 2012 (J Math Neurosci) - bistable network ictogenicity, escape time.
- Sinha et al. 2017 (Brain) - predicting surgical outcome with network models.
- Wang, Goodfellow, Taylor & Baier 2012 ("Phase space approach for modeling of epileptic dynamics") - minimal two-timescale model, dictionary of EEG patterns.
- Wang, Trevelyan, Valentin et al. 2017 ("Mechanisms underlying different onset patterns of focal seizures", PLoS Comput Biol) - LAF vs HAS onset and surgical outcome.
- El Houssaini et al. 2015 (eNeuro) - Epileptor bifurcation map, status epilepticus.
- Kramer, Truccolo, Eden et al. 2012 (PNAS) - human seizures self-terminate across spatial scales via a critical transition.
- Suffczynski, Lopes da Silva, Parra et al. 2006 - dynamics of epileptic phenomena from statistics of ictal transitions (interval distributions).
- Baud et al. 2018 (Nat Commun) - multidien rhythms.
- Proix et al. 2014 (J Math Neurosci) - permittivity coupling across regions.
