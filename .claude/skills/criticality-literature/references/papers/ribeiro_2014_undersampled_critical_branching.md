# Undersampled critical branching processes on small-world and random networks fail to reproduce the statistics of spike avalanches
- Tiago L. Ribeiro, Sidarta Ribeiro, Hindiael Belchior, Fábio Caixeta, Mauro Copelli, 2014, PLoS ONE 9(4):e94992. DOI 10.1371/journal.pone.0094992. Not on Drive (Undermind, cite key Rib14).
- Type: model + empirical comparison
- Read: full
- Reading-list entry #72.

## Question
If a critical branching-like network is observed through an MEA-like subset of neurons, does it reproduce the power-law-with-cutoff spike-avalanche statistics reported in anesthetized animals and in vitro?

## Data and methods
- Excitable cellular automaton on L×L lattice, L = 100–300; n = 4 states (quiescent, excited, refractory); K = 16 outgoing synapses; transmission probability p per synapse; local synapse distance exponential with r0 = 5 sites; rewiring p_r: 0 (2D), 0.01 (small world), 1 (random graph).
- Critical points from response ρ(h): p_c ≈ 0.0656 (2D), 0.065 (SW), 0.0625 (RG). Avalanches started from one central site in a quiescent network (isolated events, STS), stopped at T_max = 10^3 steps.
- Subsampling: centred square of virtual electrodes, size L_m = 2–30, spacing d_m = 2–20, each sampling 0–3 of 9 nearest sites. Comparison configuration L_m = 4, d_m = 16 (16 electrodes, ≈ 24 neurons).
- Data: 4 anesthetized rats (ketamine–xylazine), 32-electrode MEAs, 500 µm spacing, 4×4 subset analysed.
- Bins: one time step, and "optimal bin" = mean IEI (both model and data). Fit: P(s) ∝ s^(−τ) exp[−(s/s0)^γ].

## Main results
- Fully sampled critical: τ = 3/2 (SW, RG); 2D crosses over to τ = 1.268 for large sizes; ρ ∼ h^(1/δ) with 1/δ ≈ 0.285 (2D), 0.5 (SW, RG).
- Under MEA-like sampling, no tested topology/regime gave a power law. Critical distributions get heavier-tailed with more or denser electrodes, but the power law is not recovered. 2D and SW more sensitive to density than RG.
- Subcritical: more electrodes do not help, density does; supercritical: density matters little.
- Optimal (IEI) binning brings the model closer but still no power law with cutoff; critical model shows avalanches up to s ≈ 100 with only ≈ 24 sampled neurons and no cutoff at system size. Rat data: well fitted by power law with cutoff at the number of neurons; model fits have large errors and small s0.

## Claims about criticality / dynamics and the evidence
- The simple critical branching picture plus undersampling cannot explain observed spike avalanche power laws; something else (inhibition, modular/hierarchical topology, other ingredients) is needed. Limited to the tested models.
- LFP avalanches may be less vulnerable to undersampling (conjecture, untested).

## Limitations and criticisms
- Authors: simple automaton; isolated avalanches (no ongoing drive); only anesthetized rats as data; size distributions only.
- Own: data come from anesthesia, where power laws are reported; awake data look lognormal (Ribeiro 2010), so the "target" itself is state-dependent. Combined with Priesemann 2009 and Wilting & Priesemann 2019 this shows that matching a subsampled model is model-dependent: a power law in sparse data is not the expected signature of a critical system.

## Relevance to this project
- Axis: Avalanches. Supports caution for our 19-channel data: a clean power law with cutoff at N channels is not what a subsampled critical branching network gives; it may reflect volume-conducted common sources. Sampling density (electrode spacing) and number of electrodes have different effects: our 10–20 montage has large spacing, so even a critical cortex would not be expected to produce a power law at scalp.

## Key equations / definitions
- P(s) ∼ s^(−3/2) exp(−s/s0) (experimental benchmark)
- ρ(h; p_c) ∼ h^(1/δ)
- P(s) ∝ s^(−τ) exp[−(s/s0)^γ] (fit)

## Related papers cited that we should know
- Beggs & Plenz 2003; Ribeiro et al. 2010; Priesemann et al. 2009, 2013.
- Girardi-Schappo et al. 2013: subsampling in map-based networks.
- Poil et al. 2012: CROS model, E/I balance.
- Moretti & Muñoz 2013: Griffiths phases.
