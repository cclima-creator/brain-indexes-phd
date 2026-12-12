# Ch. 1 - Medically Intractable Epilepsy (J. Milton), pp. 1-14

- Book: Milton J, Jung P (eds.) 2003. *Epilepsy as a Dynamic Disease*. Springer (Biological and Medical Physics Series). DOI 10.1007/978-3-662-05048-4.
- Read status: FULL (text of pp. 1-14 read; Fig. 1.3/1.4 only via captions).

## Sections
1.1 Temporal lobe epilepsy - 1.2 Prevalence of MIE - 1.3 The evolving epileptic syndrome - 1.4 Lesional epilepsy - 1.5 Do seizures beget seizures? - 1.6 Neuronal re-organization - 1.7 Epilepsy as a learning disorder - 1.8 Dynamical aspects of epilepsy - 1.9 Conclusions.

## Main ideas (own words)
- Scope of the whole book: medically intractable epilepsy (MIE), operationally temporal-lobe epilepsy (TLE) because it is the surgically best-studied syndrome. Seizure classification (partial/generalized; simple/complex) is hard to apply in practice; "temporal lobe epilepsy" is used loosely so as to leave room for a distributed "epileptic system" (Ch. 3).
- Clinic data (1851 TLE patients, Chicago): 84% have 1-4 seizures/month, only 7% seizure-free for 6 months, 9% > 4/month. "Good control" for the physician is not good control for the patient.
- **Disease evolves through stages** (Fig. 1.1): Stage 1 low frequency, good drug response; Stage 2 "boom-bust" cycles (a new drug works, seizures break through, intervals shorten); Stage 3 MIE, where seizure rate is constant per patient and insensitive to drug changes (cumulative seizure counts are straight lines, Fig. 1.2). Patients at different stages are effectively different diseases -> a confound in clinical and basic literature.
- Lesions (mesial temporal sclerosis in ~2/3 of resections) cannot themselves generate seizures; surviving neurons, glia and ionic micro-environment must carry the paroxysmal dynamics.
- "Seizures beget seizures": strong in animal kindling/secondary epileptogenesis, weak in human data (seizure rate does not keep increasing; aggressive febrile-seizure treatment does not prevent MIE).
- Re-organization: mossy-fiber sprouting, dendritic stunting; even small morphological change can alter excitability a lot. Amygdala->hippocampus evoked responses are present in all non-epileptic patients, hippocampus->amygdala only in 3/16 non-epileptic vs 34/44 epileptic patients (single-pulse stimulation as a probe of network plasticity; precursor of CCEP work).
- **Toy model (2-D leaky integrate-and-fire network with a periodic central pacemaker)**: connection probability falls with distance (eq. 1.1, P(r) ~ beta exp(-alpha r)). Control parameter E = strength of excitatory input.
  - Small E (0.45): target waves that exist only while the pacemaker fires (stop when source switched off).
  - Larger E (0.58, 0.72): spiral waves and more complex patterns that are **self-maintaining** after the source stops.
  - Looser connectivity with re-firing in the refractory trough -> bulk synchronous oscillations that may stop spontaneously; a subcritical Hopf bifurcation is suggested.
  - Spiral-wave probability rises with "tightness" of connectivity at fixed total connections (Fig. 1.4); spirals need a relative refractory period (IF neurons with absolute refractory 1-3 ms and relative refractory 50-150 ms).
- Inhibition is an enigma: GABAergic cells are relatively spared, inhibition may even be increased in epileptogenic cortex, and inhibition is crucial for synchrony. Inhibition behaves like a refractory period; standing waves when inhibition range > excitation range, travelling waves in the converse case. PRCs have advance and delay regions, so inhibition can act as excitation depending on phase -> morphology alone cannot predict dynamics.
- Epilepsy as a **learning disorder**: neurons cannot tell an epileptic spike from a "meaningful" one; back-of-envelope (10^6 repetitions to learn a skill; one interictal spike every 6 min -> ~11 years) matches the years-long latency to MIE. Corollary: if seizures can be learned they might be unlearned (behavioural/sensory seizure abortion, biofeedback).
- **Dynamic disease (Sect. 1.8)**: a seizure is a qualitative change in neuronal firing dynamics caused by a control parameter entering a critical range, i.e. a bifurcation in model terms. Because only a few bifurcation types exist, therapy could target the dynamics (move parameter back; brief perturbations for multistable systems, Ch. 16; chaos control, Ch. 17).

## Key equations / parameters
- P(r) ~ beta exp(-alpha r) (connection probability vs distance).
- IF neuron: absolute refractory ~1-3 ms, relative refractory ~50-150 ms; E = 0.45 / 0.58 / 0.72 in Fig. 1.3.
- Up to 35% recurrence within 5 years after apparently successful surgery.

## Evidence type
Clinical cohort (descriptive, single centre), animal kindling literature, IF network simulations (Milton/Chu et al.), human single-pulse stimulation data.

## Limits
- Single-centre, retrospective staging scheme with no quantitative definition of stages.
- Simulations are qualitative; "subcritical Hopf" is suggested, not demonstrated.
- The "learning" argument is an analogy, not tested.
- "Dynamic disease" is stated as a bifurcation in a parameter; it does not yet distinguish bifurcation-, noise- or rate-induced transitions (this came later: Lopes da Silva 2003, Ashwin 2012, Jirsa 2014, Saggio 2020).

## Relevance to our project
- **PPR as a transition**: the target-wave vs spiral-wave contrast is a useful conceptual model. A PPR that stops when the flash train stops is "target-wave like" (driven, stimulus-locked); a PPR that outlasts the stimulus (self-sustained, prolonged/"propagated" PPR, higher seizure risk) behaves like the self-maintaining regime that appears when excitability E is higher. Test: post-stimulus persistence of the response (decay time of power/synchrony after train offset) as an excitability index in PS vs NPS.
- **Excitability measures**: single-pulse asymmetric evoked responses as network-plasticity probes; in our scalp data the analogue is the flash-evoked response (VEP/SSVEP) and its nonlinearity across flash frequencies.
- **Axes**: Synchrony (bulk oscillations, waves), Avalanches/criticality (control parameter E crossing a threshold where activity becomes self-sustained is exactly what branching-ratio/avalanche-size cut-offs quantify), Chaos (complex self-maintained patterns).
- **Disease stage confound**: our PS patients differ in syndrome, drugs and disease duration; treat as covariates when interpreting group differences.
- **Scalp constraint**: travelling/spiral waves on mm-cm scale are not resolvable with 19 channels rebuilt from 5 ICA components; we can at most see global synchrony and slow large-scale phase gradients.
