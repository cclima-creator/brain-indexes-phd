# Failure of Adaptive Self-Organized Criticality during Epileptic Seizure Attacks
- Meisel C, Storch A, Hallmeyer-Elgner S, Bullmore E, Gross T (2012). PLoS Computational Biology 8(1): e1002312. DOI: 10.1371/journal.pcbi.1002312
- Drive: https://drive.google.com/file/d/1TsLNMdMz-QEHDZccl5SdGVm27h8dlUXJ/view
- Type: empirical (human ECoG) + model (adaptive Boolean network)
- Read: full (8 pages incl. methods, figure captions; supplementary figures S1-S2 only described)

## Question
Is the power-law distribution of phase-locking intervals (PLI; Kitzbichler et al. 2009) present in human ECoG, and does it break down during focal seizures? Can an adaptive self-organized-critical network model explain the breakdown?

## Data and methods
- 8 patients with intractable focal epilepsy, presurgical subdural grids/strips; 30-45 channels; sampled 200 Hz (P1-7) or 256 Hz (P8, EPILEPSIAE database); clinical band-pass 0.53-70 Hz. Each recording contains ≥1 seizure.
- Sliding windows of 150 s, overlap 100 s (step 50 s).
- Phase synchronization (after Kitzbichler 2009): Hilbert wavelet pairs (Whitcher 2005); scales 2, 3, 4 = 50-25, 25-12.5, 12-6 Hz (P1-7) or 64-32, 32-16, 16-8 Hz (P8). Complex phase vector between channel pairs, averaged over Δt = 2^k·8 samples; phase locking when |Δφ| < π/4 and |⟨C⟩|² > 0.5. PLI = duration of uninterrupted locking. Cumulative distribution of PLI per window.
- Power-law test: Clauset et al. 2009 KS statistic and likelihood ratios ("could not be rejected for most pre-ictal data sets"); no table of p-values given.
- Deviation measure Dp = (1/N) Σ_x [P_orig(x) - P_theo(x)], with P_theo the power law fitted to the first (pre-ictal) window; positive = longer locking than reference.
- Model: Bornholdt-Rohlf adaptive Boolean threshold network, N = 1024 nodes, states ±1, parallel update; every 1000 time steps one random node gains a link if frozen or loses one if active (adaptive self-organisation, aSO). Iterations 0-8000 with aSO on; then aSO off and links added/deleted at random (p_add = 0.9/p_del = 0.1, or 0.1/0.9) for iterations 8001-12000. PLI computed among 20 random nodes over 100 consecutive iterations (scale 1).

## Main results
- Pre-ictal PLI cumulative distributions follow a power law with exponent between about -2 and -3.5 (Fig. 1 example: -3.1, P1 scale 3, 25-12.5 Hz).
- Ictal windows: excess of long PLIs (a "shoulder"), power law lost, in all 8 patients and across scales (Fig. 2). Post-ictal: slow relaxation back; Dp ≈ 0 pre-ictally, rises to positive values during seizures, decays slowly after (Fig. 3). Goodness of the power law varies by region/time (e.g. poor for P7).
- Model: connectivity self-organises to K ≈ 2.55 (N = 1024; K_c → 2 for N → ∞), where the frozen-component transition occurs; PLI is power-law distributed only at the self-organised K (exponent ≈ -1.5 guide line); lower K (ordered/frozen) gives longer PLIs, resembling seizures; higher K gives shorter PLIs.

## Claims about criticality and the evidence
- Claim: normal human cortex is near criticality (PLI power law); seizures are a deviation to an ordered, hyper-synchronised regime caused by a failure of adaptive SOC. Evidence: qualitative/visual departure of PLI distributions plus Dp, and similarity to a toy model. No direct evidence of the "failure of a homeostatic mechanism" in the data; it is an interpretation by analogy.
- The authors themselves say power laws are indicative, not proof (filtering, Bédard 2006; other generative mechanisms, Newman 2005), but argue that absence of a power law is strong evidence against criticality.

## Limitations and criticisms
- Own/literature: (1) Zimmern 2020 reports that the PLI-power-law evidence of Kitzbichler 2009 and this paper "has been challenged" by Botcharova et al. 2012 (not read here; to be checked). No surrogate (phase-randomised or filtered noise) was used here. (2) Fixed thresholds (π/4, 0.5) and averaging window shape the distribution; seizures increase amplitude and narrowband power, which mechanically lengthens locking periods. (3) The reference power law is fitted on the first window only; Dp is a signed area, not a test. (4) Model is a Boolean network with a frozen/chaotic (edge-of-chaos type) transition, not an avalanche/branching transition; mapping "frozen phase" to seizures is loose (seizures are high-activity states). (5) n = 8, focal epilepsy, invasive, medicated patients; no controls. (6) Results show "not all regions critical at all times", which weakens the generic claim.

## Relevance to this project
- Axis: Synchrony (phase-locking statistics as a criticality marker; "edge of synchrony"). Our `synchrony_criticality/` computes PLV, Kuramoto R and metastability (`kuramoto.py`, `plv.py`, `phase_coherence.py`, `lag_insensitive.py`) but no phase-locking-interval distribution. If PLI distributions are added, they must be compared with phase-randomised / filtered-noise surrogates (`circular_shift_surrogate` exists only for Kuramoto) and fitted with `avalanche_criticality/power_law.py` (Clauset + LR), not by eye.
- PS vs NPS under IPS: supports the hypothesis that a PPR/ictal-like response is a move toward an ordered, hyper-synchronised regime: expect longer locking intervals and higher mean R with lower variance (metastability) in PS during IPS. But IPS imposes an external periodic drive; long locking to the flicker frequency in both groups is entrainment, not loss of criticality. Compare PS vs NPS at matched stimulation frequencies and separate stimulus-locked from non-locked synchrony.
- Ayahuasca: no direct implication; the PLI-power-law marker could be tested as a secondary synchrony index, with the same surrogate caveat.
- EEG constraints: scalp EEG with volume conduction produces spurious zero-lag locking that lengthens PLIs; use lag-insensitive measures (`lag_insensitive.py`) or source/ICA-based signals, and be aware that the 5-component ICA reconstruction strongly increases inter-channel phase coherence.

## Key equations / definitions
- C_ij(t) = W_k(F_i) W_k*(F_j) / (|W_k(F_i)||W_k(F_j)|); Δφ_ij = Arg(⟨C_ij⟩_Δt); locked if |Δφ| < π/4 and |⟨C⟩|² > 0.5.
- Dp = (1/N) Σ_x [P_orig(x) - P_theo(x)].

## Related papers cited that we should know
- Kitzbichler et al. 2009 PLoS Comput Biol: broadband criticality of phase synchronization (PLI and GLI), MEG/fMRI.
- Bornholdt & Rohlf 2000 PRL: adaptive SOC in Boolean networks.
- Levina, Herrmann & Geisel 2007 Nat Phys; Meisel & Gross 2009 PRE: dynamical synapses / adaptive SOC.
- Hobbs, Smith & Beggs 2010 J Clin Neurophysiol: aberrant avalanches in tissue from juvenile epilepsy.
- Bédard, Kröger & Destexhe 2006 PRL: 1/f from filtering, not SOC.
- Clauset, Shalizi & Newman 2009: power-law testing.
- (Critic, not cited in the paper; cited by Zimmern 2020 as challenging it) Botcharova et al. 2012: to be retrieved and read.
