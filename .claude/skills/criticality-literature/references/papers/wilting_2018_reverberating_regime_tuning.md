# Operating in a reverberating regime enables rapid tuning of network states to task requirements
- Jens Wilting, Jonas Dehning, Joao Pinheiro Neto, Lucas Rudelt, Michael Wibral, Johannes Zierenberg, Viola Priesemann, 2018, Frontiers in Systems Neuroscience 12:55. DOI 10.3389/fnsys.2018.00055. Not on Drive (Undermind, cite key Wil18).
- Type: review / perspective (theory, no new data)
- Read: full
- Reading-list entry #91.

## Question
If cortex is not exactly critical, what is gained by sitting slightly below criticality? Proposal ("dynamic adaptive computation"): in the reverberating regime small changes of the effective efficacy m produce large changes of timescale, sensitivity and amplification, so the network can be retuned quickly to task demands while staying safe from runaway activity.

## Data and methods
- No new data or simulations with stated N, K, h. Quantity of interest: neural efficacy m = mean number of extra spikes triggered by one spike (lumps E and I). Generic models: branching process, AR(1), Ornstein–Uhlenbeck.
- Measures discussed: intrinsic timescale τ, sensitivity ∂r/∂h, amplification, response duration, spatial correlation length, trial-to-trial variability, active information storage, avalanche statistics.
- Reviews in vivo estimates of m (largely from Wilting & Priesemann 2018/2019 with the MR estimator) and timescale hierarchies (Murray et al. 2014), perturbation experiments (London et al. 2010; barrel cortex stimulation).

## Main results
- Reviewed in vivo m ≈ 0.9–0.995, median ≈ 0.98, across visual, somatosensory, motor, frontal cortex and hippocampus; barrel-cortex responses lasting ≥ 50 ms imply m ≳ 0.92; intrinsic timescales ≈ 100 ms (somatosensory) to ≈ 300 ms (frontal) in macaque.
- τ = −Δt/ln m ≈ Δt/(1 − m); sensitivity ∂r/∂h ∼ (1 − m)^(−1).
- Nonlinearity near m = 1: raising m from 0.94 to 0.99 multiplies sensitivity by six; the same step 0.50 → 0.55 adds only ≈ 11%. Same for amplification and τ.
- Safety margin: with synaptic variability σ_w ≈ 0.5 w and k ≈ 10^4 synapses, efficacy fluctuations σ_mi ≈ 0.5 m_i/√k; a distance ≈ 1.5% from criticality gives stability (three-SD margin, stable 99.9% of the time). Brief slightly supercritical excursions are rarely catastrophic.
- Task-weighted goal function Φ_α = Φ+ − αΦ− ∝ (1 − m)^β+ − α'(1 − m)^β−, giving a task-dependent optimal m* (illustrative, not fitted).
- Tuning mechanisms: neuromodulation, attention, disinhibition, gain changes, up/down states (fast, ~hundreds of ms) vs homeostatic plasticity/LTP/LTD (hours or more).

## Claims about criticality / dynamics and the evidence
- Cortex sits in the reverberating regime (between AI and critical): evidence from reviewed MR estimates; not new.
- Being slightly subcritical is advantageous, not a failure to reach criticality: argued from the steep dependence of τ and sensitivity on 1 − m and the safety margin estimate. No experimental demonstration of task-linked changes of m in this paper.

## Limitations and criticisms
- Authors: perspective; m is an abstraction; the goal function is simplified; linking measured changes to task requirements is an open challenge; subsampling complicates estimation.
- Own: the "rapid tuning" hypothesis predicts measurable state- or task-dependent shifts of τ; few direct tests at the time. The safety-margin estimate assumes uncorrelated synaptic fluctuations; in epilepsy correlated changes could erase the margin.

## Relevance to this project
- Axis: Avalanches (and interpretation of all four axes). Gives the frame for our hypotheses: PS vs NPS under IPS = possibly a smaller safety margin (ε = 1 − m) in PS, where a stimulus-driven increase of effective m could cross into runaway (photoparoxysmal response); ayahuasca = a neuromodulatory shift of m (5-HT2A gain), expected to change τ and sensitivity.
- Because effects are nonlinear in ε, report ε or τ, not σ; compare log τ or 1/(1 − m) between groups. A small difference in m near 1 (e.g. 0.98 vs 0.99) is a doubling of τ.
- EEG link not given in the paper: our analogues would be autocorrelation time of event counts (MR), LRTC/DFA (synchrony axis), and evoked-response duration to photic flashes.

## Key equations / definitions
- τ = −Δt/ln m ≈ Δt/(1 − m)
- ∂r/∂h ∼ (1 − m)^(−1)
- σ_mi ≈ 0.5 m_i/√k
- Φ_α ∝ (1 − m)^β+ − α'(1 − m)^β−

## Related papers cited that we should know
- Wilting & Priesemann 2018 Nat Commun: MR estimator.
- Wilting & Priesemann 2019 Cereb Cortex: reverberating model of spike propagation.
- Murray et al. 2014: hierarchy of intrinsic timescales.
- London et al. 2010: sensitivity to perturbations in vivo.
- Dahmen, Diesmann & Helias 2016 (later 2019 PNAS): covariance distributions reveal operating regime.
- Priesemann et al. 2014: driven, slightly subcritical spike avalanches.
