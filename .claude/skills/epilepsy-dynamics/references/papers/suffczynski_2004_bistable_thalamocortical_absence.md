# Dynamics of non-convulsive epileptic phenomena modeled by a bistable neuronal network
- Suffczynski P, Kalitzin S, Lopes da Silva FH. 2004. Neuroscience 126:467-484. DOI: 10.1016/j.neuroscience.2004.03.014. Drive: https://drive.google.com/file/d/1TdLAUDFNLjtJpd3pJY9h9JVCtID2qS4X/view
- Type: model (neural mass, thalamocortical) + comparison with rat data
- Read: full (main text, appendix and parameter table, figure captions; figure panels garbled by extraction)

## Question
How does a thalamocortical circuit switch spontaneously between normal spindle-like activity and spike-wave (SW) paroxysms without any parameter change, what determines seizure and inter-seizure durations, can absences be predicted, and can they be aborted?

## Data and methods
- Lumped (neural mass) model extending Lopes da Silva 1974: 4 populations - thalamocortical relay (TC), reticular thalamic (RE), cortical pyramidal (PY), cortical interneurons (IN). PSP kernels + sigmoid rate conversion in cortex; thalamic populations include the low-threshold T-type Ca2+ current (IT) for burst firing (LTS); fast GABA-A and slow GABA-B inhibition, GABA-B with nonlinear (threshold) activation; AMPA excitation; NMDA omitted (no qualitative difference). 65 parameters; delay 8 ms in thalamo-cortical fibres (1.2 cm at 1.5 m/s).
- Inputs: TC receives sensory input P = 11 pps mean, σ = 1 pps Gaussian white noise; PY receives cortical input P_Cx = 13.5 pps, σ = 1 pps (independent noise); RE gets inhibitory DC Q = 12 pps. Noise SD about 3 times smaller than the width of the bistable range. These input values are "free parameters" chosen to get acceptable behaviour.
- Output = mean membrane potential of PY (not realistic field waveforms). Simulink/Matlab.
- Bifurcation analysis: noise removed, P_Cx stepped up and down.
- Paroxysm detection in simulations: onset when GABA-B conductance in TC > 3% of max, end when < 0.5%, AND amplitude > 3 SD of a 100-s paroxysm-free background. 24 h simulated per parameter setting.
- Statistics: exponential fits (Matlab expfit) with 95% CI of mean; one-sample Kolmogorov-Smirnov goodness of fit (α = 0.2); log cumulative histograms fitted linearly.
- Rat data: WAG/Rij rat, 30 min of EEG 6 h after vigabatrin 500 mg/kg (about 5-fold more SW discharges; Bouwman 2003), epochs scored by an independent experimenter.
- Sensitivity: 6 parameters varied one at a time (cortical GABA-A; slope of IN sigmoid; IT amplitude in RE; IT amplitude in TC; intra-RE GABA-A (Q); cholinergic modulation as DC offset -4 to +4 mV in TC and +8 to -8 mV in RE).
- Counter-stimulation: trigger pulse 40 pps, 10 ms to cortical input; counter-pulse same parameters 62 ms later; phase scan 0-360° in 10° steps (cycle 9.28 Hz) x amplitude 0-150 pps in 10 pps steps, delivered about 1 s (9 cycles) after trigger, noise off.

## Main results
- Two behaviours: waxing-waning spindle-like activity about 11 Hz (normal) and large-amplitude about 9 Hz SW-like oscillation (paroxysm; rat SWD frequency). Without noise the model stays in whichever state its initial conditions select: noise is necessary for transitions.
- Bifurcation in P_Cx: subcritical Hopf at P_Cx^bif, jump back at a lower P*_Cx (hysteresis); between them bistability (fixed point + limit cycle). Spontaneous transitions occur when noisy input crosses P_Cx^bif (onset) or falls below P*_Cx (offset).
- Mechanism: GABA-B in TC is inactive normally; once its threshold is crossed, long hyperpolarization de-inactivates IT -> TC bursts -> strong RE (and PY) activation -> GABA-B again: a self-sustaining cycle; failure to re-initiate ends the paroxysm. GABA-A reduction / GABA-B increase slows and enlarges the oscillation; full GABA-A block in TC and PY gives about 4 Hz.
- Durations: both paroxysmal and normal epoch durations exponential in 24 h simulation and in vigabatrin-treated WAG/Rij rat; KS test could not reject exponential even at α = 0.2 (all four histograms). In drug-free GAERS (personal communication) some rats exponential, others gamma.
- Parameter dependence (Fig. 5): longer paroxysms and shorter intervals with reduced cortical GABA-A, reduced intra-RE GABA-A, withdrawal of cholinergic modulation (sleep/drowsiness), steeper IN sigmoid, more burst firing (IT) in RE or TC. Mean paroxysm duration always monotonic in each parameter; exponential dependence for IT(RE) and intra-RE GABA-A. Most sensitive: cortical GABA-A, IN sigmoid slope, Ca2+ currents.
- Interpretations: ethosuximide ~ reduced TC IT; benzodiazepines ~ stronger RE-RE inhibition; hyperventilation (alkalosis -> more gap-junction coupling among interneurons) ~ steeper IN sigmoid, i.e. more interneuron synchrony, is a strong seizure activator; drowsiness ~ less cholinergic drive.
- Bistability can exist separately in the thalamic loop (PY/IN off, TC-RE coupling +35%/+100%, intra-RE inhibition -50%), in the cortical loop alone (TC/RE off, P_Cx +25% to 17.5 pps), and in the full thalamocortical loop (reference set).
- Counter-stimulation: a single pulse 62 ms after the trigger aborts the paroxysm; effective only at specific phases: excitatory pulse on the descending slope (near maximal negative PY polarity), inhibitory pulse on the rising slope; works on spontaneous and triggered paroxysms.
- Human relevance: parameter changes (less GABA-A, more GABA-B, slightly longer membrane time constants) give 4 Hz paroxysms from a 9-10 Hz background, so they predict exponential seizure and interval durations also for human absences.

## Claims about criticality / dynamics and the evidence behind them
- SW discharges are noise-induced transitions in a bistable (subcritical Hopf, hysteretic) system; onset is "unpredictable per definition" (supported by exponential durations; consistent with Lennox: "If warning occurs, the diagnosis of petit mal may be questioned").
- Sudden onset with full amplitude is a signature of bistability; monostable systems would show build-up through gradual parameter change.
- Evidence for bistability in rats: SWDs are immediately interrupted by strong sensory (acoustic) stimulation (Drinkenburg 2003; Snead 1999).
- Exact timing unpredictable, but probability of transition could be quantified by measuring control parameters indirectly (leading to Kalitzin 2010's active probing).

## Limitations and criticisms
- Stated: single cortical and thalamic module (no spatial dynamics); external noise only; IT simplified (no Ih, no IK(Ca)) - Ih could create periodic spindles and alter duration statistics; shared parameter values across populations; output frequency range limited to about 2-50 Hz; rat data under vigabatrin (abnormal condition).
- Own: exponential fit "not rejected" with KS at small n is weak evidence (later Koppert 2013 found gamma shape > 1 for seizure durations, i.e. deterministic termination; see Kalitzin 2019 note). Detection thresholds use a model-internal variable (GABA-B conductance), not available in data. "Unpredictable" holds only if noise is the sole driver; slow modulators (vigilance, cholinergic tone) shift transition probabilities and make risk estimable, which the authors acknowledge. Visual (photic) input is not modelled specifically; the sensory input to TC is generic noise.

## Relevance to this project
- Axes: Power (spectral shift 11 Hz spindle-like -> 9 Hz or 3-4 Hz SW; amplitude jump), Chaos/dynamics (bistability, hysteresis, noise-induced transitions), Synchrony (IN synchrony via sigmoid slope), Avalanches (exponential vs heavy-tailed epoch durations is a direct test of the "random switching" vs "critical" pictures of event durations).
- PPR as stimulus-provoked transition: the PPR is a generalized spike-wave discharge in a thalamocortical system, i.e. this model's domain. Here the sensory input enters TC; IPS can be seen as a periodic, strong modulation of the sensory input P rather than noise. Predictions to test: (1) PPR onset is abrupt with full amplitude (bistable) rather than a progressive build-up; (2) in the bistable range a single strong photic kick can trigger the discharge, and a well-timed stimulus can also STOP it (Waltz/clinical observation that PPRs often end with stimulus offset - is the end the removal of drive, i.e. leaving the bistable range, or a phase-specific counter-kick?); (3) hysteresis: the flash frequency at which PPR starts on an ascending IPS sequence should differ from the one at which it stops on a descending sequence (standard IPS protocols test both directions - check our protocol); (4) PPR durations within the train vs after stimulus end: exponential (memoryless) or gamma > 1.
- Modulators in the model match clinical PPR activators: hyperventilation (IN synchrony), drowsiness (less ACh), reduced cortical GABA-A. Valproate/benzodiazepines suppress PPR clinically, consistent with model parameters.
- Index check: avalanche/epoch-duration distributions in `avalanches_dynamics/` should be compared against an exponential null (as here) not only a power law. Ask `project-expert` before modifying.
- Constraints: scalp EEG (~19 channels, volume conduction, 5-ICA reconstruction, AC-coupled) sees generalized SW well, so onset abruptness and frequency are measurable; spindle-like vs SW distinction maps onto alpha/theta-band changes we already compute in the Power axis. Model frequencies are rat-like (9 Hz) unless reparameterized to human 3-4 Hz. ICA reconstruction with only 5 components may smooth onset transients; check onset sharpness on raw data too.

## Key equations / definitions
- Population model: PSP = impulse response (alpha-like kernels) convolved with incoming firing rate; firing rate = sigmoid(mean membrane potential); TC/RE add an IT-based burst term; GABA-B activation nonlinear (threshold).
- Bistability range P*_Cx < P_Cx < P_Cx^bif (subcritical Hopf with hysteresis).
- Exponential durations: P(duration > t) = exp(-t/τ); constant transition hazard.

## Related papers cited that we should know
- Lopes da Silva et al. 1974 - original lumped alpha model.
- Destexhe 1998, 1999 - GABA-B-based thalamocortical spike-wave models (10 Hz vs 3 Hz).
- Suffczynski et al. 2001 - thalamocortical model of alpha and focal attention.
- Suffczynski et al. 2006 - statistics of ictal transitions (follow-up with more data).
- Bouwman et al. 2003 - vigabatrin in WAG/Rij rats (data source).
- Drinkenburg et al. 2003; Snead et al. 1999 - sensory interruption of SWDs.
- Velazquez & Carlen 2000 - hyperventilation, gap junctions and synchrony.
- Tsakiridou et al. 1995 - elevated RE T-current in GAERS.
- Meeren 2002 / Meeren et al. - cortical focus theory in WAG/Rij (cortex and thalamus both needed).
- Glass & Mackey 1988 - From Clocks to Chaos; phase-resetting annihilation of oscillations.
