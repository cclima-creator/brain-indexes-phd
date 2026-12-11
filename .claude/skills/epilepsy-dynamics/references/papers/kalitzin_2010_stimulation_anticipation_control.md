# Stimulation-based anticipation and control of state transitions in the epileptic brain
- Kalitzin SN, Velis DN, Lopes da Silva FH. 2010. Epilepsy & Behavior 17:310-323. DOI: 10.1016/j.yebeh.2009.12.023. Drive: https://drive.google.com/file/d/1ovUTlCq3XyMatqTb_nwEMRWNe_Xmbt5T/view
- Type: model + method (conceptual/theoretical with simulations and one clinical case)
- Read: full (14 pages, all sections, Table 1, references 1-36; equations partly garbled by extraction and reconstructed below; figures not visible, only captions)

## Question
What do different dynamical scenarios of seizure generation imply for (a) whether seizures can be predicted, (b) how to detect closeness to a transition, and (c) how to stop seizures by stimulation? Can an "active observation" paradigm (probing the brain with stimulation) estimate seizure risk when passive EEG cannot?

## Data and methods
- Three generic scenarios: (2.1) attractor deformation by parameter fluctuations ("random walk" of a parameter turns the fixed point into a limit cycle); (2.2) interstate transitions in multi-attractor (bistable) systems, triggered by external perturbations (reflex epilepsies given as an example) or internal noise, with no parameter change (the authors call this the "bifurcation" scenario, following Lopes da Silva 2003); combinations, including slow parameter dynamics with multiple operating points ("pro-ictal" states); (2.3) intermittency (deterministic, autonomous) illustrated by a 5-unit cellular automaton (Lyapunov spectrum) and "dynamic billiards" (two tables joined by a narrow channel).
- Model (3.1), "in-plane complex model" (later called Z6): dZ/dt = 3a|Z|⁴Z + 2b|Z|²Z + cZ + iωZ + λ Z̄² (term written as λ|Z|² in extraction - check) + η(t). Depending on (c, λ) it has a fixed point, a limit cycle, or both (bistable domain, Fig. 4).
- Model (3.3) with DC shift (3-D): dZ/dt = Z(|Z|² - u) + iωZ (sign as extracted), du/dt = -k u(u² - 1). Attractors: u = -1, Z = 0 (steady state) and u = 1, |Z| = 1 (limit cycle); separatrix = plane u = 0.
- Validation of stochastic scenario: fit gamma distribution y = C x^(a-1) e^(-x/b) to fractions of intervals without transitions (Suffczynski 2006 data). a = 1: Poisson, memoryless; a < 1: transition more likely right after the previous one (close to separatrix); a > 1: process that pushes the system out of its current state over time.
- Predictability defined as: a set of measurements during any finite interictal interval that is significantly associated with the time to the next seizure. Association index h² (nonlinear correlation ratio; Kalitzin 2007): h² = 1 - Σ_f var(TS | F = f) / var(TS) (binned features F, TS = time to next seizure; exact normalization garbled). Significance by surrogates permuting measurement time points while keeping TS fixed.
- Active observation: Phase Clustering Index. Stimulus-triggered response R_s(t) = S(t + t_s); FFT over one inter-stimulus period T gives Z_s,f at harmonics f·f0 of the stimulation frequency. PCI_f = |<Z_s,f>_s| / <|Z_s,f|>_s; A_f = <|Z_s,f|>_s, so that the averaged spectral evoked response = PCI_f · A_f. Generalized PCI^q with q-norm of magnitudes; q = 2 equals magnitude-squared coherence (Dobie & Wilson 1989); only q = 1 is independent of magnitude spread. For a linear system Z = T·x + Q, PCI(q=2) = (1 + S²/D²)^(-1/2) with D² = driving power and S² = background variance.
- Relative PCI: rPCI = max_f(PCI_f) - PCI_1 (harmonic phase clustering relative to the fundamental "base driving"). Significance: keep A_f, randomize phases; 95th percentile = p < 0.05 threshold.
- Clinical case: 20-year-old woman, perinatal asphyxia, drug-resistant localization-related epilepsy since age 11; discordant noninvasive data (bitemporal independent seizures on video-EEG, left mesial temporal sclerosis on MRI, right anterior temporal hypometabolism on PET); bilateral hippocampal depth electrodes. Afterdischarge stimulation (40 Hz monophasic, 0.3 ms, 5-15 mA) triggered seizures in both hippocampi. Probing stimulation for rPCI: biphasic 20 Hz, 0.2 ms, 0.5 mA, repeated over the monitoring period.
- Control: Simulink implementation of (3.1) with nonlinear feedback (filtered output, pointwise nonlinearity tolerant to small values and increasingly cancelling large ones, gain = feedback coupling); pulse version (bipolar thresholds -> counter-phase pulse); for (3.3), monopolar pulses against the DC shift.

## Main results
- Cellular automaton: number of positive Lyapunov exponents and the maximal exponent increase before the laminar-to-turbulent transition; more than one positive exponent = point of no return. But intermittency is judged rare and fine-tuned (probability infinitesimal in random networks, Ohayon 2004), though possibly relevant to some human seizures (Velazquez 1999, type III intermittency).
- Model (3.1) traces mimic: gradual amplitude/periodicity build-up (c changes; like TLE onset), spikes merging into a limit cycle (λ changes; like low-Mg2+ slices), and sudden jumps from a single perturbation in the bistable regime (like idiopathic absence seizures).
- Interval statistics: for interictal intervals a ≤ 1 dominates -> pure stochastic transitions cannot be rejected; for seizure durations a > 1 is more frequent -> a state-dependent termination mechanism. Osorio 2009: interictal-interval pdf power-law in 51/60 patients (consistent with gamma, whose exponential factor only affects the tail); some patients violate the power law at certain scales ("preferred" durations).
- Model (3.3) resembles a human hippocampal seizure with a large DC shift preceding fast oscillations (acquisition high-pass 0.016 Hz returns trace to baseline).
- Random-walk parameter model: distance from centre is significantly but very weakly associated with time to next "seizure" (h² < 0.1) -> even noise-driven transitions are "weakly predictable" in a statistical sense; in a pure multistable system with noise, risk is unobservable until the transition, so predicting the exact time is "futile".
- rPCI was previously shown (Kalitzin 2002; Parra 2003) to identify impending transitions to epileptiform activity in photosensitive patients under periodic visual stimulation (gamma-band phase clustering of harmonics). In the realistic model (Suffczynski 2008) rPCI tracks the E/I parameters that deform the attractor.
- Clinical case: rPCI over time vs time-to-next-seizure: h² = 0.48 (right, ipsilateral) and 0.50 (left, contralateral), both p < 0.01. Speculation: right-hippocampal seizures occur only when rPCI is high in BOTH hippocampi -> network, not purely focal, phenomenon. n = 1, seizure count not given in text.
- Control: nonlinear continuous feedback prevents entry into the limit cycle while leaving interictal (point attractor) dynamics and autocorrelation almost unchanged; the pulse version keeps the trajectory near the centre of the Z plane; the DC-directed pulses work for (3.3).
- Topological result: a seizure can be reversed only if the stimulation direction can cross the separatrix. In (3.3), if measurement/stimulation lies only in the Z plane, the separatrix (u = 0) is never reached -> no algorithm can abort the seizure, whereas in (3.1) the separatrix is a circle in the same plane and can be crossed. Two seizures that look the same can differ completely in controllability.
- Table 1 (scenario x control strategy): seizure abortion at onset - deformation No, multistable Yes, intermittent Possibly; continuous input/"seizure capture" - deformation Yes, multistable No, intermittent No; plasticity-induced "phase-space engineering" - Yes for all three. Note: multistable (and maybe intermittent) systems allow acute, onset-localized intervention resetting the system; deformation needs continuous stimulation to reduce the ictal attractor to a steady state; plasticity could remove or disconnect ictal patterns from phase space.

## Claims about criticality / dynamics and the evidence behind them
- Seizures are mainly interstate transitions in multistable systems (a priori assumption, supported by interval statistics in which pure stochastic onset cannot be rejected; Osorio & Frei 2009 single DC pulse abatement as possible evidence for (3.3)).
- In multistable systems passive EEG cannot reveal risk; perturbation can, because the response reflects the hidden landscape (e.g. emergence of a nearby attractor shows as phase clustering at harmonics). This is the core argument for active probing.
- Lyapunov-type indicators are appropriate only for intermittent (deterministic) scenarios.
- "Spontaneous" seizures just indicate an unknown precipitating factor; the brain is an open system.

## Limitations and criticisms
- Stated: nonempirical approach; other scenarios (parameter change, intermittency) may hold in some epilepsies; control prescriptions need experimental confirmation.
- Own: the clinical evidence for rPCI here is one patient with no out-of-sample test and unknown number of seizures; h² binning choices are not specified; the gamma-fit evidence comes from earlier work and "cannot reject" is weak evidence for multistability (a parameter-drift model with noise can produce similar interval statistics); the photosensitivity evidence for rPCI is cited, not shown, so the key numbers must be taken from Kalitzin 2002 and Parra 2003. Equations in the PDF extraction lost symbols; verify before implementing.

## Relevance to this project
- This is the single most relevant modelling paper for the PPR dataset: it treats reflex epilepsy as perturbation-induced transitions in a multistable system and proposes that periodic stimulation is a probe of closeness to the ictal attractor; its rPCI was developed exactly on photosensitive patients under IPS (Kalitzin 2002; Parra 2003).
- Axes: Synchrony (PCI is a phase-locking measure to the stimulus, related to inter-trial phase coherence), Power (A_f, harmonic amplitudes), Chaos/dynamics (multistability, separatrix, Lyapunov for intermittent case).
- What to copy: (1) compute PCI_f and rPCI per IPS frequency on our data: STR over each inter-flash period T, FFT at harmonics of the flash frequency, PCI_f = |mean Z| / mean|Z| (q = 1), rPCI = max over harmonics (in Parra 2003 the gamma range) minus PCI at the fundamental; significance by phase surrogates with magnitudes fixed. (2) Test whether rPCI rises in the seconds before a PPR within a train, and whether it separates PS from NPS at frequencies that did not elicit a PPR. (3) Use h² (or another association index) with permutation surrogates for "predictability" claims rather than accuracy.
- PPR as stimulus-provoked transition: under (2.2) the PPR is a perturbation-induced jump; under (2.1) IPS would slowly deform the attractor (e.g. by entrainment raising cortical excitability). Discriminating signatures: a sudden PPR onset after a variable number of flashes with no trend (multistable kick) vs a progressive build-up of harmonic phase clustering/amplitude across flashes (deformation). Interval statistics: if we have the latency from train onset to PPR, a gamma fit (shape < 1, = 1, > 1) is a cheap discriminant; PPR duration after stimulus end with shape > 1 would suggest active termination.
- Constraints: our flash-locked responses are recorded on ~19 scalp channels after 5-ICA reconstruction; PCI is a ratio and robust to gain, but volume conduction spreads the occipital SSVEP to all channels, so channel-wise PCI differences mostly reflect SNR; use occipital channels or the ICA component carrying the SSVEP. AC coupling removes DC shifts (model 3.3 signature unobservable). Also watch for flash-artefact (photoelectric/ERG) contamination at harmonics; and with T = 1/f_flash, high flash rates give very short windows, so harmonics above Nyquist of the window must be handled.
- Caution: their h² values in one patient are not a benchmark; with our sample sizes we need cross-validation or permutation-based inference.

## Key equations / definitions
- PCI_f = |<Z_s,f>_s| / <|Z_s,f|>_s; A_f = <|Z_s,f|>_s; evoked spectrum = PCI_f · A_f.
- PCI^q_f = |<Z_s,f>_s| / (<|Z_s,f|^q>_s)^(1/q); q = 2 -> magnitude-squared coherence.
- rPCI = max_f(PCI_f) - PCI_1.
- Linear system: PCI(q=2) = (1 + S_f²/D_f²)^(-1/2).
- Gamma interval model y = C x^(a-1) e^(-x/b); h² = 1 - Σ var(TS|F=f)/var(TS).
- Separatrix: hypersurface dividing basins of attraction; crossing it switches attractor.

## Related papers cited that we should know
- Kalitzin, Parra, Velis & Lopes da Silva 2002 (IEEE TBME 49:1279) - gamma phase clustering anticipates paroxysmal activity in visually sensitive patients (PCI origin; MUST read for PPR).
- Parra, Kalitzin, Iriarte, Blanes, Velis & Lopes da Silva 2003 (Brain 126:1164) - gamma phase clustering and photosensitivity (MUST read).
- Suffczynski et al. 2008 (Phys Rev E) - active paradigms of seizure anticipation: necessity of stimulation (model evidence).
- Kalitzin et al. 2005 (Clin Neurophysiol) - electrical stimulation paradigm for onset site and time to ictal transition in TLE.
- Suffczynski et al. 2004 - bistable thalamocortical model (note in this folder); Suffczynski et al. 2006 - statistics of ictal transitions.
- Lopes da Silva et al. 2003 (two papers) - routes to seizures.
- Osorio & Frei 2009 - single DC pulse seizure abatement; Osorio et al. 2009 - power-law interseizure intervals in 51/60 patients.
- Velazquez et al. 1999 - type III intermittency in human partial epilepsy.
- Kalitzin et al. 2007 - h² unidirectional nonlinear association.
- Andrzejak et al. 2003 - surrogate testing of preseizure states; Mormann et al. 2007 - seizure prediction review.
