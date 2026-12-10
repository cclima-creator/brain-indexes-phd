# Epilepsies as Dynamical Diseases of Brain Systems: Basic Models of the Transition Between Normal and Epileptic Activity
- Lopes da Silva F, Blanes W, Kalitzin SN, Parra J, Suffczynski P, Velis DN. 2003. Epilepsia 44(Suppl. 12):72-83. DOI: 10.1111/j.0013-9580.2003.12005.x (from download footer). Drive: https://drive.google.com/file/d/14-QC2ixnsRKM3qZ_ogZ7Cz3oryDY5qOi/view
- Type: review / conceptual model (with summary of own simulations and MEG/EEG data)
- Read: full (figures only via captions)

## Question
How can the sudden transition from interictal activity to a seizure be understood as a dynamical phenomenon (multistability, separatrix, bifurcation), and when is a seizure predictable from the EEG?

## Data and methods
- Conceptual framework: epileptic networks are bistable (normal "apparently random" steady state vs paroxysmal synchronous oscillation), two basins separated by a separatrix.
- Model I simulations: lumped (neural-mass) thalamocortical model (Suffczynski et al.): TCR and RE populations, AMPA + GABA-A + GABA-B synaptic transfer functions, nonlinear firing function including low-threshold Ca2+ spikes (LTS); two coupled modules (Fig. 4). Produces alpha (7-14 Hz, low amplitude) and ~3 Hz spike-and-wave (SW) attractors with hysteresis and jumps (Fig. 2, Fig. 5). No parameter values given in this paper.
- Model II: literature on preictal changes in correlation dimension, largest Lyapunov exponent, nonlinear similarity (Lehnertz & Elger, Iasemidis, Martinerie, Le Van Quyen), plus own modified correlation dimension; and active probing of hippocampal networks with stimulation (preliminary).
- Model III (photosensitive epilepsy): MEG/EEG during intermittent photic stimulation (IPS); phase clustering / phase coherency index (PCI) of the response at the flash frequency and its harmonics, averaged over a 5 s window during IPS before transition (methods in Kalitzin et al. 2002 IEEE TBME). Fig. 6: IPS at 10 Hz, one MEG and one EEG channel, trials with vs without subsequent PPR/seizure.

## Main results
- Three routes to seizure:
  - Model I (absence, idiopathic generalized epilepsy): attractors very close; random fluctuations cross the separatrix; noise-induced transition at fixed parameters; not predictable ("If warning occurs, the diagnosis of petit mal may be questioned", Lennox).
  - Model II (limbic/TLE): attractors far apart; slowly drifting "unstable parameters" (endogenous) shrink the distance to the separatrix; preictal changes may be detectable (but nonlinear predictors had weak specificity).
  - Model III (reflex, e.g. photosensitive epilepsy): attractors close as in I, AND parameters change under an exogenous stimulus (IPS) as in II.
- Photosensitive data: before the transition to SW, PCI of gamma-range harmonics (30-90 Hz) of the 10 Hz flash frequency was much larger in trials that ended in a paroxysm than in trials that did not, in both MEG and EEG. Interpretation: IPS harmonics entrain intrinsic beta/gamma oscillators; stronger entrainment = network approaching the separatrix. Exact statistics not given here (refer to Kalitzin 2002).
- Stimulation probing may reveal excitability changes before ongoing EEG changes (idea of active probing).

## Claims about criticality / dynamics and the evidence behind them
- Bistability/hysteresis in the thalamocortical model: shown in simulation. Mapping to patients is argued by analogy (EEG traces in Fig. 5).
- Unpredictability of absences: argued from model + clinical axiom, not tested here.
- PPR preceded by increased gamma phase clustering: empirical, from their prior study; only illustrated with one MEG and one EEG channel.

## Limitations and criticisms
- Stated: weak specificity of nonlinear preictal measures; relation between EEG statistics and physiology unclear; current methods may miss relevant features.
- Own: dichotomy noise-induced vs parameter-driven is schematic; later work (Kalitzin 2010, Suffczynski 2004) and dynamotype work (Jirsa 2014, Saggio 2020) refine it. Model III mixes both mechanisms, so the absence of CSD does not falsify it. Gamma PCI at 30-90 Hz harmonics in scalp EEG is vulnerable to muscle artefact and to stimulus-locked artefacts (photic/photoelectric), not discussed here.

## Relevance to this project
- Core paper for the PPR framing (Synchrony and Chaos axes). Our PS vs NPS under IPS design is exactly their Model III.
- Testable predictions for our data: (1) PS should show stronger stimulus-locked phase clustering of harmonics (especially beta/gamma) than NPS during IPS, before any PPR; (2) within PS, trials/frequencies that evoke PPR should show it more; (3) if PPR were a pure noise-induced jump (Model I), pre-PPR EWS (variance, autocorrelation) would be absent; if parameter-driven (Model III), we may see CSD-like trends along the train.
- What to implement: a phase clustering index across stimulus cycles/epochs at f_stim and harmonics k*f_stim: our `synchrony_criticality/plv.py::plv_time` / `ppc_from_plv` (inter-trial PLV and PPC) are the right estimator family if applied to stimulus-locked epochs per frequency bin (not between channels). Kuramoto R in `kuramoto.py` measures inter-channel synchrony, a different quantity.
- Constraints: 19 scalp channels from 5 ICA components: harmonic gamma may be partly removed or mixed by the 5-component reconstruction; check whether gamma survives the ICA selection; use PPC to avoid bias from different epoch counts; check stimulus artefact (SSVEP harmonic vs photoelectric artefact) at frontal channels.

## Key equations / definitions
- Separatrix: boundary between basins of attraction of the normal and seizure attractors.
- Phase coherency/clustering index (PCI): degree of phase clustering of a frequency component across stimulus cycles (defined in Kalitzin 2002; formula not given in this paper).

## Related papers cited that we should know
- Kalitzin, Parra, Velis, Lopes da Silva 2002 IEEE TBME: gamma phase clustering anticipates PPR in photosensitive patients.
- Suffczynski et al. (lumped thalamocortical model; 2004 Neuroscience is the full version, not cited here).
- Glass & Mackey 1988: dynamical diseases.
- Andrzejak et al. 2001 Epilepsy Res: nonlinear deterministic dynamics in a stochastic environment, MTLE.
- Lehnertz & Elger 1995; Iasemidis et al. 1990, 1994; Martinerie et al. 1998 Nat Med; Le Van Quyen et al. 2001 Lancet: preictal nonlinear changes.
- Herrmann 2001 Exp Brain Res: 1-100 Hz flicker, SSVEP resonances near 10, 20, 40, 80 Hz.
- Parra et al. 2000 J Clin Neurophysiol: fixation-off sensitivity.
- Varela et al. 2001 Nat Rev Neurosci: brainweb, phase synchronization.
