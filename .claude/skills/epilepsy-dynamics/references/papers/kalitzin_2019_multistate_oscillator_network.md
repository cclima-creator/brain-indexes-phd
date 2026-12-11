# Epilepsy as a manifestation of a multistate network of oscillatory systems
- Kalitzin S, Petkov G, Suffczynski P, Grigorovsky V, Bardakjian BL, Lopes da Silva F, Carlen PL. 2019. Neurobiology of Disease 130:104488. DOI: 10.1016/j.nbd.2019.104488. Drive: https://drive.google.com/file/d/1Av-dDSEb1pbDQ0LdGrGg5lEzIXsMd4wp/view
- Type: review (of the authors' own modelling lines, with some new/preliminary data)
- Read: full (13 pages). The last page (conclusion) was extracted in two interleaved columns mixed with the reference list; content reconstructed. Figures not visible, only captions.

## Question
Can epilepsy be understood as a pathological manifestation of a brain that is (a) a network of coupled oscillatory units and (b) a multistate system with coexisting attractors, and what clinical biomarkers follow (active perturbation vs passive measures)?

## Data and methods (what is reviewed)
1. Coupled oscillators, experimental: thalamic spindle coherence depends on corticothalamic feedback (Contreras 1996); bilateral zero-lag afterdischarges after CA3 tetanus (Fernandes de Lima 1990); intact isolated mouse hippocampus (low Mg2+ or focal stimulation) with 4 CA1 field electrodes: bursts within a seizure become bidirectional (septal and temporal onsets) and couple/uncouple across phases (Derchansky 2006); human depth recordings: entrainment at onset is transient, its maintenance is not needed for the seizure to continue (Duckrow & Spencer 1992).
2. Neuroglial coupled-oscillator model (Farah 2018): 16 "Cognitive Rhythm Generators" (CRGs; oscillator rings mapping phase and amplitude, "clock" or "labile clock") in 4 subunits: pyramidal (theta, continuous), interneurons (bursting, ripple 80-250 Hz), microglia (0.2-0.5 Hz), astrocytes (1-4 Hz). Intermittency: ictal events embedded in the interictal attractor, no noise needed for transitions. Coefficient of impact (COI) = slope of % excitability change vs coupling strength.
3. Bistable thalamocortical NMM (Suffczynski 2004): TC, RE, PY, IN populations; bistable range of cortical input where fixed point (normal) and limit cycle (SWD) coexist; noise-driven transitions.
4. Distributed bistable complex units ("Z6 model", Kalitzin 2010/2011, Izhikevich normal form): 128 fully connected units, common connectivity g, plus a global "reaction" term driven by a sigmoid "coherency detector" of the mean complex amplitude that lowers g when synchrony is excessive (Bauer 2017). Output energy = Hilbert envelope of the averaged signal (sensitive to synchrony).
5. Biomarkers: separatrix proximity from TMS-evoked EEG (Petkov 2018); mean functional connectivity (MFC) from resting-state EEG as a proxy of brain network ictogenicity (BNI) (Helling 2019).

## Main results
- Neuroglial model: more astrocyte-neuron coupling -> more spontaneous epileptiform discharges (SEDs); more microglia-neuron coupling -> fewer, shorter SEDs. COIs: pyramidal -> interneuron 5.79 (largest; without interneurons no high-excitability state), microglia -> astrocyte 3.95, astrocyte -> neuron 3.51, interneuron -> microglia 3.50, astrocytic gap junctions 3.22, microglia -> neuron -0.82, interneuron -> pyramidal -0.62. Delta-HFO cross-frequency coupling at high excitability. Microglial pruning lengthens inter-SED intervals (Grigorovsky & Bardakjian 2018).
- Suffczynski model predictions: noise-driven transitions give exponential distributions of seizure and inter-seizure durations; partly confirmed (Suffczynski 2006), but seizure durations follow a gamma distribution with shape > 1 (Koppert 2013), i.e. a deterministic termination process competes with noise (model extended, Koppert 2011). Inter-seizure intervals: gamma shape < 1, compatible with stochastic onset. A well-timed pulse can abort a seizure: partly confirmed in human absence (Rajna & Lona 1989; Conte 2007 rTMS on spike-wave) and in animal generalized seizures (Osorio & Frei 2009; Berényi 2012 closed-loop TES).
- Coupled bistable units: a network can occupy many excited states; transitions between them can be induced by external perturbations alone (Kalitzin 2014). With the reaction term (Bauer 2017): a degenerate "normal" manifold; a push into the synchronized region traps the system in a seizure; the reaction term restores normality via a transient of reduced activity and synchrony = model postictal generalized EEG suppression (PGES). Simulation resembles a tonic-clonic seizure with preictal build-up/recruitment and lower post-ictal energy.
- Model prediction: interclonic interval (ICI) grows exponentially near seizure end; terminal ICI explains 82% of PGES duration variance (nonlinear correlation h² in simulations). The authors note Jirsa 2014 predicts logarithmic ICI slowing instead.
- Separatrix proximity ("separatricity", Petkov 2018): in the Z6 unit, the closer the steady state to the separatrix (parameter c = -0.6 vs -0.8), the slower the decay of the response envelope after a single pulse and the longer the transient oscillation. Biomarker = relative rate of increase of the ratio (area under response curve)/(response amplitude). TMS-EEG, 64 electrodes (10/10, common average): separates drug-naive JME from healthy controls, medicated JME (responders) and migraine; in one JME patient the marker decreased with increasing drug dose. (Group sizes and statistics not given in this review.)
- Resting-state MFC (Helling 2019): simulation with 128-node random graph of Z6 units, random 8 x 128 mixing matrix to mimic EEG channels; strong association BNI-MFC, largely invariant to topology and mixing coefficients. Clinical pilot: 13 patients in long-term monitoring with dose changes (2 positive responders, 2 negative, 9 partial): MFC fell with dose in positive responders (>50% seizure reduction), rose in negative responders, non-monotonic in partial responders (Mann-Whitney between days, Bonferroni).
- Structural connectivity explains < 55% of FC variance (Moon 2017); prediction quality depends on model choice.

## Claims about criticality / dynamics and the evidence behind them
- Brain = multistable "complex attractors", each a group of coupled oscillators (neuroglial assemblies). Evidence: models reproduce phenomena (bidirectional bursts, PGES, preictal recruitment, SED rates), not direct tests.
- Two complementary transition mechanisms: bistable attractors with noise/perturbation (exponential/gamma statistics) vs intermittency within a complex attractor (no noise needed).
- Closeness to transition is measurable by perturbation: longer relaxation near the separatrix. This is the deterministic analogue of critical slowing down but defined near a subcritical (separatrix) boundary rather than a smooth bifurcation.
- Idiopathic generalized epilepsy seizures start and stop abruptly between small normal activity and large oscillations: attributed to bistability (also Breakspear 2006, Marten 2009, Goodfellow 2011, Milton 2017).
- "Virtually any brain" can be pushed into a seizure by electrolytes, metabolism, focal stimulation, hormones, genes, drugs, "flashing lights": seizure capacity is universal, threshold varies.

## Limitations and criticisms
- Stated: models are simplifications; MFC pilot is preliminary (n = 13, only 4 with clear responses); separatrix proximity needs a dedicated stimulation protocol.
- Own: review mostly of the authors' own work; no quantitative comparison between competing models; the separatrix-proximity result is shown only as boxplots (n and p not reported here; read Petkov 2018 for them); MFC from scalp EEG is strongly inflated by volume conduction and reference choice, so drug-related MFC changes could reflect power/topography changes rather than coupling; the CRG model has many free couplings and the COIs are model-internal. Exponential vs logarithmic ICI slowing is an open, testable disagreement with Jirsa 2014.

## Relevance to this project
- Axes: Synchrony (MFC, coupled oscillators, phase/amplitude), Chaos/dynamics (multistability, separatrix, relaxation time), Power (envelope/energy), Avalanches (relaxation slowing near a boundary is a non-critical alternative explanation of long autocorrelations).
- PPR / IPS: this is the conceptual bridge between our data and Kalitzin 2010. IPS is a train of pulses; each flash evokes a response whose decay rate and post-stimulus "ringing" are the exact observables of separatrix proximity. Prediction: PS subjects show slower decay (larger area/amplitude ratio) of flash-evoked responses than NPS, and the ratio increases across the train before a PPR. JME (a photosensitive syndrome) was the clinical group in which TMS separatricity worked - a direct precedent for using IPS instead of TMS.
- Check in our code: whether any existing index (e.g. autocorrelation/DFA in `avalanches_dynamics/` or `edge_of_chaos/`, synchrony indices in `synchrony_criticality/`) can be computed on short post-flash windows; ask `project-expert` before changing code.
- MFC: our synchrony axis computes connectivity-like indices from scalp EEG. With ~19 channels, volume conduction and 5-ICA reconstruction, a global mean connectivity will be dominated by common sources; the Helling result was in simulation with a random 8x128 mixing (they claim robustness to mixing), but we should still use volume-conduction-robust measures (imaginary coherency, wPLI) and compare against surrogates. The 5-component reconstruction caps the rank of the channel covariance at 5, which by itself raises apparent global connectivity.
- PGES / interclonic interval: if any PPR in our data evolves into a self-sustained discharge, the spike-wave interval slowing at its end (exponential vs logarithmic) is a cheap, model-discriminating test; AC coupling is not a problem here (it is a timing measure).

## Key equations / definitions
- Separatrix: unstable invariant set (here an unstable limit cycle) dividing the basin of the normal fixed point from the seizure limit cycle; close to it the restoring forces are infinitesimal -> slow return after perturbation.
- Separatrix proximity (Petkov 2018): relative rate of increase of (area under response curve / response amplitude).
- BNI: fraction of time in oscillatory (seizure) state; MFC: mean of pairwise association over all channel pairs.
- Gamma-distribution shape parameter k: k < 1 (or k = 1 exponential) -> stochastic Poisson-like transitions; k > 1 -> deterministic component (ageing of the state).

## Related papers cited that we should know
- Kalitzin, Velis & Lopes da Silva 2010 - Z6 model and stimulation-based anticipation (note in this folder).
- Suffczynski, Kalitzin & Lopes da Silva 2004 - bistable thalamocortical absence model (note in this folder).
- Petkov et al. 2018 - separatrix proximity with TMS in JME (should be read: closest precedent for IPS-as-probe).
- Helling et al. 2019 - resting-state MFC as ictogenicity biomarker.
- Bauer et al. 2017 (Brain) - convulsive seizure termination and PGES.
- Suffczynski et al. 2006; Koppert et al. 2011, 2013, 2014 - duration statistics, gamma shapes.
- Farah et al. 2018 - neuroglial CRG model.
- Derchansky et al. 2006 - bidirectional seizure propagation, multifocal "focus".
- Breakspear et al. 2006 - unifying explanation of primary generalized seizures (bifurcations).
- Conte et al. 2007 - rTMS on spike-and-wave discharges; Berényi et al. 2012 - closed-loop TES.
- Moon et al. 2017 - SC explains < 55% of FC; model-dependence of predictions.
