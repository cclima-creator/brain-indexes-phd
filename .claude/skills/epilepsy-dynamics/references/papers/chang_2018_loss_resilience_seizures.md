# Loss of neuronal network resilience precedes seizures and determines the ictogenic nature of interictal synaptic perturbations
- Chang W-C, Kudlacek J, Hlinka J, ... Jefferys JGR, Jiruska P (full author list not in the retrieved text). 2018. Nature Neuroscience 21:1742-1752. DOI: 10.1038/s41593-018-0278-y. Source: PubMed Central PMC7617160 (author manuscript, full text XML)
- Type: empirical (in vitro, in vivo rat, human iEEG) + model
- Read: full main text, online methods and figure legends; supplementary figures/videos not available

## Question
What dynamical route leads to focal seizures - is there a progressive loss of network stability (critical slowing down, CSD) before onset? And can this explain why interictal epileptiform discharges (IEDs) are sometimes anti-seizure and sometimes pro-seizure?

## Data and methods
- In vitro: rat hippocampal slices (400 µm) in high-K+ ACSF (8-10 mM). 73 isolated CA1 slices (CA3 cut) and 67 intact slices. Field potentials (25 µm Pt/Ir wires, 5 kHz), tetrodes (20 kHz), DC micropipettes; current source density; spike sorting (700-5000 Hz, 7 SD threshold).
- Early-warning signals (EWS) of interictal high-frequency activity (HFA, ~180-190 Hz): in 0.75 s epochs - variance, amplitude, summed power, first spectral moment in 100-500 Hz (Morlet wavelets), autocorrelation (lag 5 ms, after removing 5 ms sectional means), spatial cross-correlation between electrodes, unit firing; interictal period normalized to 100 segments; one-way ANOVA for trends.
- Active probing: Schaffer collateral stimulation (200 µs pulses) - evoked response line length across the interictal period; 1 Hz trains early in interictal period; single pulses (100-300 µA) early (< 25% of expected interictal duration) vs late (> 75%).
- In vivo: tetanus toxin model of TLE (6 rats, CA3 injection 10 ng), bilateral hippocampal and motor cortex electrodes, 4 weeks video-EEG, resampled to 100 Hz; properties of "epileptic bursts" between seizure clusters (1-49 Hz).
- Human: NeuroVista long-term ECoG (16 electrodes, 400 Hz), 12 patients with > 10 seizures, 1890 pre-ictal periods; low-pass 150 Hz; lag-1 autocorrelation averaged in 10 s bins (50% overlap) normalized by variance (ACC); linear slope from 35 to 5 min pre-seizure; one-tailed Wilcoxon signed-rank on slopes. Heralding spikes vs IEDs (Motol SEEG/subdural): normalized sum-of-squared-differences template matching on the 10 strongest channels (mean < 0.5 and no channel > 1).
- Models: (1) slow-fast toy model dv/dt = -τx (v^3 + v^2 - a), da/dt = τa tanh(c(h - v)), h = -0.44 + 1.6 a; Euler dt 0.1, noise variance 0.003, 19000 time units; IEDs as brief kicks in v with quasi-periodic intervals (CV 0.2); amplitude and rate varied. (2) Modified Epileptor (slow variable z with tanh, r = 0.0024, s = 0.2, u = 1, x0 = 0.2; threshold closer to normal branch), dt 0.01 s, 10000 s, kicks (Δx1, Δy1) = (0.04, 1).

## Main results
- Isolated CA1: seizures 14.3 ± 0.8 s, interictal 50.3 ± 2.4 s (n = 114/17). Intact: seizures 44.4 ± 1.3 s, interictal 69.8 ± 2.1 s (n = 83/15). HFA = low-amplitude population spikes of small pyramidal groups.
- Before seizures: HFA variance increases (F(1,7500) = 154), first spectral moment decreases ("slowing", F = 336), autocorrelation increases (F = 1821), spatial correlation increases (F = 206), firing increases, negative DC shift; evoked response to constant stimulation grows -> loss of resilience, CSD-like approach to a fold bifurcation.
- IEDs from CA3 (1.2 ± 0.1 Hz, 68.9 ms, 1.7 mV) transiently boost then suppress HFA for > 300 ms. Removing CA3 or blocking IEDs (NBQX + APV: 53.6 -> 41.4 s) shortens interictal periods -> IEDs are anti-ictogenic. But IEDs also trigger seizures with a synchronous "heralding" onset (spread delay 10.4 ms vs 639 ms in isolated CA1).
- Model: kicks far from the fold push the system to lower excitability (delay seizures); near the fold even weak kicks cross the separatrix (premature seizure); rare large kicks increase seizure rate; frequent large kicks can abolish seizures. All known IED effects reproduced by amplitude x rate x timing.
- Experiment confirms: 1 Hz early stimulation prolongs interictal period (n = 213/8); single 300 µA early pulses trigger seizures in 38% (3/8) while late pulses trigger in all cases at 200-300 µA and 36% at 100 µA.
- Tetanus toxin: between clusters, burst duration, line length, burst rate and spatial correlation increase; autocorrelation, variance, spectral moment do not (p = 0.93, 0.81, 0.13).
- Humans: ACC increased before seizures in 4/12 patients, decreased in 4/12, variance increased in 2/12, n.s. in 3/12. Heralding spikes matched (> 98%) earlier IEDs that did not trigger seizures in 4 patients (8 spikes) -> same perturbation, different state.

## Claims about criticality / dynamics and the evidence behind them
- Claim: focal seizures arise from a slow drift of excitability toward a fold (saddle-node) bifurcation in a bistable system with CSD; most "causes" of seizures are only perturbations that act on a network already close to the tipping point. Strong in vitro evidence (multiple EWS + active probing); in vivo only indirect (evoked-like burst measures, not variance/AC); human evidence mixed (4/12 increase, 4/12 decrease).
- Claim: the effect of a perturbation depends on the dynamical state (distance to the bifurcation): stabilizing far from it, destabilizing near it. Shown in model and slices.
- "Critical" here = bifurcation/tipping point, not avalanche criticality.

## Limitations and criticisms
- Stated: in humans other processes (epileptogenesis, multiday fluctuations, clusters) modulate the route; CSD not expected if a large perturbation triggers the seizure; CSD may not be the only route; mechanisms of slow variable unknown.
- Own: high-K+ slices give a very regular, strongly driven slow-fast cycle (an "easy" case); trends tested with ANOVA on many epochs (pseudo-replication: n = epochs, not slices); no surrogate tests of EWS; human analysis uses a single linear slope over 30 min and splits into increases and decreases - the decreases are as frequent as increases, so the human data do not support CSD as a general rule; first spectral moment and AC are related to each other (both reflect spectral shift).

## Relevance to this project
- Axes: Chaos (autocorrelation, spectral slowing), Power (variance), Synchrony (spatial correlation), all as EWS.
- PPR: this is the clearest experimental template for "stimulus-provoked transition depends on the state". IPS flashes are periodic perturbations; Chang's model predicts that the same flash train can be stabilizing or seizure-triggering depending on the distance to the fold, and that PPR probability should increase with time in the train or with flash rate if excitability drifts. It also suggests an active-probing measure: the evoked response to each flash (VEP amplitude, line length, recovery time) should grow and recover more slowly in PS as PPR approaches - this is the "response to perturbation" version of CSD and is more robust than passive variance/AC.
- What to compute: flash-locked response amplitude/line length and decay time across the train, separately for PS (trains with/without PPR) and NPS; trend tests (Kendall tau) with trial-shuffled surrogates. Existing tools: `descriptive_analysis/amplitude.py`, `descriptive_analysis/snr.py` (SSVEP SNR), `synchrony_criticality/plv.py` (phase locking to flash), `edge_of_chaos/chaos_indexes.py::compute_dfa`.
- Caveats: scalp EEG at ~19 channels with 5-ICA-component reconstruction cannot see HFA; "spatial correlation" in our data is dominated by volume conduction and by the rank-5 reconstruction; SSVEP itself raises variance and autocorrelation at the flash frequency.

## Key equations / definitions
- Slow-fast model: dv/dt = -τx (v^3 + v^2 - a); da/dt = τa tanh(c(h - v)); h = -0.44 + 1.6 a.
- Human ACC(n) = mean[(X_i - µ)(X_{i-1} - µ)] / variance, in 10 s bins.
- Modified Epileptor z-equation: dz/dt = r tanh(s(x1 - x0) + u z) (parameters above).

## Related papers cited that we should know
- Scheffer et al. 2009 (Nature) - early warning signals (ref. 16 in the paper; exact reference list not in retrieved text).
- Jirsa et al. 2014 (Brain) - Epileptor, saddle-node onset / homoclinic offset.
- Lopes da Silva et al. 2003 (Epilepsia) - bistable route vs deterministic route to seizures.
- Kalitzin et al. 2010 (Epilepsy Behav) - stimulation-based probing of excitability.
- Meisel & Kuehn 2012 (PLoS ONE) - CSD at seizure termination.
- Barbarosie & Avoli 1997 (J Neurosci) - CA3-driven interictal discharges control limbic seizures (the reference list was not in the retrieved text; identity inferred from the Dallmer-Zerbe reading list).
- Librizzi & de Curtis 2003 (Ann Neurol) - periodic interictal spiking prevents ictal discharges (same caveat).
- Jiruska et al. 2010 (Epilepsia) - effects of stimulation depend on seizure dynamics.
- Kuehn 2011 (Physica D) - CSD in fast-slow systems.
