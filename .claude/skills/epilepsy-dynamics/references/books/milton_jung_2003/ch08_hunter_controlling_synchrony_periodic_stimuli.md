# Ch. 8 - Controlling Neural Synchrony with Periodic and Aperiodic Stimuli (J.D. Hunter, J. Milton), pp. 115-129

- Read status: PARTIAL. Read pp. 115-119 (intro, 8.1 Arnold tongue diagrams, 8.1.1 entrainment vs synchrony, 8.1.2 synaptic inputs, start of 8.1.3 epileptic hippocampal slices). Not read: rest of 8.1.3 (Jerger & Schiff Fig. 8.4), 8.2 aperiodic current inputs, 8.3 rate-dependent control, 8.4 inhibitory control, 8.5 periodically stimulated inhibitory networks, 8.6 discussion. For those, only the editors' Roadmap synopsis (pp. XXIII-XXIV) was available; marked [synopsis] below.

## Main ideas (own words)
- Periodic electrical or sensory stimulation can **trigger** seizures; the chapter asks whether periodic stimulation can **abort** them, either directly at the focus (field-based desynchronization, Ch. 15/18) or remotely by enhancing intrinsic inhibition or by pushing a synchronized population into incoherence.
- Deep brain and vagal stimulation were (in 2002) used empirically, ignoring forcing theory.
- **Arnold tongue diagram** (Fig. 8.1): axes stimulus amplitude A vs frequency ratio f/f0. Stable n:m phase-locking zones at low-integer ratios; higher-order tongues disappear with noise; 1:1 most robust in IF models; irregular (quasiperiodic, chaotic) dynamics between tongues. Measured in excitable cells, neurons, epileptic hippocampus (Hayashi & Ishizuka), respiratory rhythm.
- **Entrainment is not synchrony**: in uncoupled populations with common input, n:m locking with n != 1 allows several time solutions depending on initial conditions, so entrainment is necessary but not sufficient for synchrony. **1:m tongues give the highest population synchrony.**
- **Synchrony statistic S**: for each spike t_ij, find nearest spike in each other train, s_ij = exp(-lambda |t_ij - t_k|), sum and normalize by S_max = (N-1) sum N_i; lambda = 5/d with d = half the interspike interval. S maps (Fig. 8.2) for uncoupled Morris-Lecar neurons: highest in 1:m regions.
- **Synaptic vs current input**: synapses are dynamic (depression/facilitation), conductance-based (reversal potential matters). Periodic inhibitory input slows the target (mean IPSC), so for f/f0 > 1 target cannot follow; high-frequency, high-amplitude inhibition silences firing; for excitatory input the picture mirrors about f/f0 = 1. Synaptic amplitude effects small below 20 Hz.
- Epileptic hippocampal slices (high K+): CA3 bursts (< 50 ms) show n:1 Arnold tongues under mossy-fibre stimulation with complex dynamics between tongues (stimulation below burst frequency not studied); Jerger & Schiff compared mossy-fibre vs Schaffer-collateral stimulation for > 1 s CA1 "seizures" (text cut here).
- [synopsis] Hyperpolarizing current or IPSCs lower f0, shifting the tongue diagram rightward (excitatory shifts left); rate control can raise or lower synchrony (invertebrate neurons); inputs that synchronize also give precise, reliable spike timing, so aperiodic inputs can act as rate controllers too; laterally inhibited networks with delay T amplify inputs at 1/(2T), which with rate control may explain why certain mossy-fibre stimulation frequencies reduce slice seizures. Conclusion: a brain defibrillator could use periodic deep stimulation with designed frequency.

## Key equations
- phi = t/T0 (mod 1): phase at which inputs arrive.
- S = (1/S_max) sum_i sum_j sum_{k != i} exp(-lambda |t_ij - t_k(nearest)|), lambda = 5/d.

## Evidence type
Simulations (Morris-Lecar populations), slice experiments (literature), invertebrate neurons [synopsis].

## Limits
Uncoupled populations with common input (no recurrent coupling); 2-D frequency-amplitude maps without noise analysis in the part read; no in vivo validation.

## Relevance to our project (high)
- **IPS = periodic forcing; PPR = a forcing-induced transition.** The book frames periodic sensory stimulation as both a seizure trigger and a potential treatment. Our IPS protocol samples a 1-D cut through the Arnold-tongue plane (fixed flash intensity, varying frequency). Expected structure: harmonic (n:1) and subharmonic (1:m) photic driving; regions of irregular response between tongues; PS may show wider tongues or a tongue that leads to a different attractor (spike-wave) rather than locked alpha/beta.
- **Entrainment vs synchrony**: photic driving (phase locking to flashes, SSVEP power) and inter-channel synchrony are different quantities. Measure both: stimulus-brain locking (ITC/PLV to the flash train) and brain-brain synchrony (lag-insensitive). The book predicts the largest inter-channel synchrony when the brain response is subharmonic or 1:1 locked.
- **Spike-time synchrony statistic S** is analogous to event synchronization; it could be applied to binarized scalp events (the same events used for avalanches) to give an event-based synchrony index on the Synchrony axis.
- **Shift of tongues with baseline frequency**: a lower individual alpha frequency (or drug effects) shifts which flash frequencies fall into the 1:1 tongue. Normalize flash frequency by individual alpha peak frequency (f/f0) when comparing PS vs NPS - a direct practical recommendation.
- Ayahuasca: altered alpha frequency/power would shift entrainment properties too, if any photic paradigm is ever used.
