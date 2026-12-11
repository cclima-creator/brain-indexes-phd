# Network neuroscience
- Bassett DS, Sporns O. 2017. Nature Neuroscience 20(3):353-364. DOI: 10.1038/nn.4502. Source: PubMed Central PMC5485642 (full text incl. figure captions; reference list not in the PMC text)
- Type: review / perspective
- Read: full

## Question
What is "network neuroscience" (graph and network-science tools applied to relational neural data from molecules to societies), and which frontiers (network dynamics, prediction, control, crossing levels) will shape it?

## Data and methods
No new data. Surveys: connectome mapping (EM, tract tracing, diffusion MRI), functional networks from imaging and electrophysiology, graph measures (clustering, path length, modules, hubs, rich club), generative network models, algebraic topology (simplicial complexes, cliques, cavities, persistent homology, Betti curves), edge estimators (correlation, partial correlation, Granger causality, transfer entropy, DCM effective connectivity), whole-brain simulators (TVB, NEURON, OpenWorm), multilayer networks, network control theory.

## Main results (conceptual points)
- Graph descriptions are reproducibly non-random (small world, modules, hubs, rich club), but graph measures are sensitive to node/edge definition, resolution and reliability.
- Correlation-based edges suffer from transitive closure: indirect couplings get "filled in", making networks too dense, clustered and modular; partial correlation gives sparser but unstable, hard-to-interpret networks needing many samples.
- Two kinds of dynamics: dynamics ON networks (activity on a fixed structure) and dynamics OF networks (edges reconfigure; multilayer networks, "flexibility" = how often a node changes module).
- Prediction requires mechanistic (first-principles) models or machine learning; they cite seizure prediction in refractory epilepsy and energy landscapes of brain-state transitions as examples.
- Control: model x' = f(x, A, C u); optimal control energy to move between states in time T; the A recovered by system identification need not equal anatomy.
- Epilepsy (Fig. 6): a multiscale network disorder; ECoG shows push-pull synchronization/desynchronization suggesting a seizure-generating and a seizure-regulating network outside it (two intervention targets); Wilson-Cowan control models: distributed control works on random networks but less well on small-world ones.

## Claims about criticality / dynamics and the evidence behind them
- No criticality claim. Main dynamical claim: structure constrains a manifold of possible dynamics but topology alone cannot explain the variance; node biophysics matters. Supported by citations, not by new analysis.

## Limitations and criticisms
- Stated: diffusion tractography and dense reconstruction errors; graph metrics depend on construction choices.
- Own: programmatic and optimistic; does not address how volume conduction and reference choice create spurious edges in EEG/MEG networks, nor null models for graph metrics beyond a mention.

## Relevance to this project
- Synchrony axis: our scalp networks (~19 channels, after 5-ICA reconstruction) are maximally exposed to the transitive-closure problem plus volume conduction: 5 components back-projected to 19 channels give a rank-5 covariance, so correlation networks are almost fully determined by the mixing. Graph metrics on such networks are not interpretable; prefer lag-insensitive measures (wPLI, imaginary coherency) and report results per ICA component rather than per channel graph.
- PPR: the "dynamics of networks" view (multilayer, flexibility) fits IPS blocks (layers = flash frequencies), but with rank-5 data any module structure is trivially low-dimensional.
- Control framing: IPS is an external input u(t) to occipital nodes; the PPR as a failure of the "regulating network" (push-pull) is a testable idea at the level of posterior vs anterior components.

## Key equations / definitions
- Dynamics on vs of networks; multilayer network with identity links between layers; network flexibility; control energy for state transfer in time T.

## Related papers cited that we should know
- Ching, Brown & Kramer 2012 (Phys Rev E 86:021920) - distributed control of seizure-like Wilson-Cowan networks depends on small-world vs random structure.
- Muldoon et al. 2015 (Brain 138:2875) - GABAergic inhibition shapes interictal dynamics in awake epileptic mice (microscale network).
- Ref. 116 (push-pull seizure-generating vs regulating networks, ECoG; authors not given in the PMC text).
