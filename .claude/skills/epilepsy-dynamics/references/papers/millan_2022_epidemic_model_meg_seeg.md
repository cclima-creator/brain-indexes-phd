# Epidemic models characterize seizure propagation and the effects of epilepsy surgery in individualized brain networks based on MEG and invasive EEG recordings
- Millán AP, van Straaten ECW, Stam CJ, Nissen IA, Idema S, Baayen JC, Van Mieghem P, Hillebrand A. 2022. Scientific Reports 12(1):4086. DOI: 10.1038/s41598-022-07730-2. Source: PubMed Central PMC8904850 (full text; Supplementary Information with alpha-band tables, EDR fit and optimization algorithm not included). Authors verified against PubMed record PMID 35260657.
- Type: modelling study (SI epidemic spreading on MEG-derived networks) with retrospective SEEG/surgical validation
- Read: partial (main text full up to the final limitations paragraph; supplementary not available)
- Note: the later Millán 2024 paper from the same group already has a note in dynamical-systems-brain; this is the 2022 predecessor.

## Question
Can a one-parameter epidemic (susceptible-infected, SI) model, run on patient-specific resting-state MEG networks, reproduce SEEG seizure propagation order, and can it find smaller or alternative resections that cut propagation?

## Data and methods
- 10 operated patients (Amsterdam UMC, 2016-2019), Engel ≥ 1 year: 7 seizure-free (Engel 1A) and 3 not. Heterogeneous temporal/extratemporal locations and aetiologies.
- MEG: 306-channel Elekta, eyes-closed rest; tSSS; atlas-based scalar beamformer to 246 Brainnetome ROI centroids; on average 53 artefact-free interictal epochs; broadband 0.5-48 Hz and alpha 8-13 Hz.
- Network: amplitude envelope correlation (AEC) deliberately NOT corrected for volume conduction/leakage, so that it resembles structural connectivity; rescaled to [0,1]; thresholded (not binarized) to density θ. Checked against an exponential distance rule (EDR) model of structural connectivity.
- SEEG: clinician-marked activation steps of contact points in one typical seizure, mapped to nearest ROI, converted to ranks.
- SI model: each infected node infects neighbour j with probability β·w_ij per step; no recovery. For fitting, slow limit (one new infection per step); mean activation time per ROI from Monte-Carlo (10^4 runs). Rank correlation with SEEG order; θ chosen per patient to maximize it. Seeds: resection area (RA) or SEEG seizure onset zone (SOZ).
- Virtual resection: disconnect nodes (within 2 hops of seed), measure infected fraction I(t0 = 50) with βθ = 4·10^-4; simulated annealing guided by mean effective distance; find smallest resection giving ≥ 90% reduction (R90) or 100% (R100).

## Main results
- AEC-MEG vs EDR structural model: r = 0.51 ± 0.06 (literature exponent) and 0.71 ± 0.08 (refit exponent).
- RA seed: significant reproduction of SEEG order in 9/10 patients; mean optimal C = 0.41 (broadband), 0.38 (alpha). SOZ seed: significant in 10/10; C = 0.51 and 0.47; SOZ better than RA (broadband p = 0.04).
- Individual networks vs group-average network: small, non-significant advantage (e.g. broadband RA 0.41 vs 0.36, p = 0.08). Both much better than a fully connected network (difference 0.18-0.29, p ≤ 0.013).
- Using a single group-optimal density instead of per-patient fitting lost < 15% correlation (n.s.).
- No significant SF vs NSF differences in fit quality.
- R90 smaller than the actual resection in 7/10 patients (mean relative size 74%, range 33-100%); R100 smaller in 4/10 (mean 90%). Best single-node resection reduced spread by 58% on average (range 4-97%). Larger/more connected seeds needed relatively larger resections (s90 vs number of seed links r = 0.81, p = 0.005). Optimal resections extended outside the RA in 1 patient (R90) and another (R100).

## Claims about criticality / dynamics and the evidence behind them
- Claim: early seizure spread is captured by a pure propagation process on the network; hubs act as super-spreaders, community structure can trap spread (theoretical epidemic results, not tested here).
- Explicit criticality framing in the discussion: the SI model is the "highly super-critical" case where spread always reaches every connected node; an SIR model would allow a sub/supercritical epidemic threshold, and the ideal resection would push the system from supercritical to subcritical. Not implemented; the authors note this would need extra parameters fitted to data.
- Leakage-inflated AEC is argued to be a feature (proxy for structure), not a bug. Evidence: correlation with an EDR model, which itself is distance-based, so the agreement may largely reflect shared distance dependence.

## Limitations and criticisms
- n = 10, only 3 NSF; one typical seizure per patient; coarse step-wise SEEG order.
- Seed is given, not inferred; removing the seed always stops spread, so the model cannot propose better targets for NSF patients.
- No deactivation; 90% reduction criterion ad hoc; t0 = 50 arbitrary.
- Patient-specific connectivity advantage not significant: much of the fit may come from distance/geometry shared by all brains.
- Correlation tested via a Mann-Whitney U test as described, which is an unusual choice for a rank correlation.

## Relevance to this project
- Directly relevant for scalp EEG: it uses uncorrected envelope correlation on purpose, embracing volume conduction as a structural proxy. For our 19-channel EEG this means: leakage-inflated FC mostly reflects electrode distance; any "network" result in PS vs NPS must be checked against a distance-only null (EDR-like) and against an average network.
- The super-critical vs subcritical epidemic language gives a clean bridge to the criticality axis: PPR spread under IPS could be framed as an SIR-like branching process whose reproduction number depends on excitability; PS would be closer to or above threshold. With 19 channels/5 ICs, only a coarse branching estimate (e.g. how often posterior activation spreads to anterior channels per flash train) is feasible.
- IPS gives a known seed (occipital cortex) and known onset times (flashes), which removes the main weakness of this paper (unknown seed). Activation order of PPR across channel groups could be compared with SI predictions on an average or distance-based network.
- Caution: their finding that individual networks barely beat an average network suggests that individual EEG FC differences may add little beyond geometry.

## Key equations / definitions
- SI update: P(j infected by i in one step) = β·w_ij.
- Mean activation time t_i = Σ_{t=0}^{T} p_i(t) (as written in the paper), ranked over SEEG-sampled ROIs.
- C = Pearson correlation of SEEG and SI activation ranks.
- Resection efficacy i_R = I_R(t0)/I(t0); R90 = smallest resection with i_R ≤ 0.1.

## Related papers cited that we should know
- Ref. 41 (same group's earlier SI/SIR virtual-resection study using eigenvector centrality as surrogate; authors not named in the text read).
- Hebbink et al. (Ref. 31): resecting the pathological hub is not necessarily best.
- Lopes et al. (Ref. 32): fraction of resected rich-club nodes correlates with outcome.
- Refs. 54, 57-59 (epidemic theory: hubs, immunization, epidemic threshold).
- Refs. 64-69 (exponential distance rule for structural connectivity).
