# Computational modeling of epilepsy for an experimental neurologist
- Holt AB, Netoff TI. 2013. Experimental Neurology 244:75-86. DOI: 10.1016/j.expneurol.2012.05.003. Source: PubMed Central PMC3769176 (author manuscript, full text incl. Fig. 1 legend)
- Type: review (tutorial)
- Read: full

## Question
Why and how should an experimentalist use computational models of epilepsy, and which model classes (by spatial scale and by level of abstraction) answer which questions?

## Data and methods
No new data. Organized on a 2D map (Fig. 1): scale (cell -> network -> cortical region/whole brain -> seizure timing) x abstraction (realistic vs abstract). Covers Hodgkin-Huxley models (channel mutations, h-current, ion concentrations, glial K+ buffering, drug effects), reduced neurons (Morris-Lecar, LIF, QIF, theta, FitzHugh-Nagumo, Izhikevich), realistic and abstract networks (CA3 bursting, gap junctions and HFOs, thalamic GABA-A paradoxes, random/small-world/scale-free topologies, motifs), corticothalamic and mean-field models (Destexhe 1998; Wilson-Cowan; Robinson et al.), EEG graph analysis, statistical models of seizure timing (Poisson, two-state Markov, quasi-likelihood regression); list of simulators (NEURON, Brian, NEST, XPP, PyDSTool, ModelDB, NeuroML).

## Main results (points worth keeping)
- Retrospective vs prospective modelling: the true test is prospective prediction; a model should match several data types; failure of a model to reproduce data is informative.
- Transitions between behaviours are bifurcations (loss of stability of equilibria); drugs and mutations can be understood by how they move bifurcations.
- Ethosuximide example: only a shift of the T-current activation curve (not a block) reproduces the resting depolarization (Lytton & Sejnowski 1992).
- Extracellular K+ rises 5-10x during seizures; glial buffering near saturation produces epileptiform activity; Krishnan & Bazhenov 2011: reduced Na+/Cl-/K+ concentration model explains termination via bifurcations (rest, bursting, depolarization block).
- Topology: in a small-world model (Netoff et al. 2004), increasing the fraction of random rewiring moves the network from normal -> seizing -> bursting, reducible to two rate equations. Hub neurons increase dentate gyrus excitability after injury (Morgan & Soltesz 2008) even without a power-law degree distribution.
- Robinson mean-field corticothalamic model: one model reproduces many EEG patterns with small parameter shifts; instability boundaries in 3D parameter space; higher conduction velocity (myelination) can reproduce petit-mal patterns around age 4; "inverse modelling" = classify EEG by fitted parameters.
- EEG networks: Kramer et al. 2008 report a global connectivity decrease and growing importance of a few nodes before seizures.
- Seizure timing: >= 50% of patients' seizures look Poisson (Milton et al. 1987), but clustering is common (risk within 1 h after a seizure 10x baseline, Hopkins 1985); two-state Markov chains fit intervals better than Poisson; trial statistics that assume independence may be wrong.

## Claims about criticality / dynamics and the evidence behind them
- Claim: seizures are emergent network events; abstract models clarify the bifurcations behind them. Criticality is mentioned only via a random-network example: < 1 connection per neuron stable, ~1 seizure-like, > 1 bursting, with scale-free event sizes at exactly 1 (attributed to Beggs & Plenz 2003). Note: this is the branching-ratio picture; Beggs & Plenz did not model seizures this way, so the attribution is loose.
- "Epilepsy may be a pathological deviation from normal complex, possibly chaotic, activity" - cited, not tested.

## Limitations and criticisms
- Stated: topology data are scarce; HH channels are deterministic approximations (no channel noise); risk of studying models instead of physiology.
- Own: tutorial-level, dated (pre-2012); no discussion of parameter identifiability or model fitting to data; the branching-ratio/criticality paragraph conflates critical branching with seizure onset (a supercritical branching ratio is not a seizure model).

## Relevance to this project
- Avalanche axis: the "branching ratio ~1 = scale-free, > 1 = bursting/seizure-like" picture is exactly the naive link between our avalanche index and epilepsy; flag it as a simplification (see criticality-literature notes on quasi-criticality and null models). A PS vs NPS difference in branching ratio under IPS would not by itself mean "closer to seizure".
- Chaos axis: the Robinson corticothalamic mean-field model and "inverse modelling" (classify EEG by fitted parameters) are the most realistic route for scalp EEG with ~19 channels: fit spectra rather than node-level dynamics; volume conduction and 5-ICA reconstruction make fitting per-channel models meaningless, but per-component spectral fits are feasible.
- PPR: photic drive as an input to a corticothalamic model whose instability boundary is crossed for some flash frequencies is the natural modelling frame.
- Statistics: seizure/PPR occurrence should not be treated as independent events when trials repeat within a session (clustering).

## Key equations / definitions
- Bifurcation: change in number/stability of equilibria or limit cycles as a parameter varies.
- Retrospective vs prospective modelling.

## Related papers cited that we should know
- Netoff et al. 2004 (J Neurosci 24:8075) - small-world rewiring drives normal -> seizing -> bursting transitions.
- Robinson, Rennie & Rowe 2002 (Phys Rev E 65:041924) - corticothalamic mean-field model of seizures and instability boundaries.
- Destexhe 1998 (J Neurosci 18:9099) - spike-and-wave in a corticothalamic network depends on thalamic GABA-B.
- Krishnan & Bazhenov 2011 - ion concentration dynamics in seizure termination.
- Morgan & Soltesz 2008 (PNAS 105:6179) - hub neurons and dentate hyperexcitability.
- Kramer et al. 2008 - EEG network changes before seizures.
- Hopkins et al. 1985; Milton et al. 1987 - statistics of seizure timing (clustering vs Poisson).
