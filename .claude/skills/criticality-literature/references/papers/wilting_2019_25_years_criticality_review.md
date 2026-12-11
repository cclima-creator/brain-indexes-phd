# 25 years of criticality in neuroscience — established results, open controversies, novel concepts
- Jens Wilting, Viola Priesemann, 2019, Current Opinion in Neurobiology 58:105–111. DOI: 10.1016/j.conb.2019.08.002
- Drive: not on Drive (full text read through Undermind, workspace "Criticality – Wilting & Priesemann 2019 reading", cite key Wil19)
- Type: review (with a position: cortex in vivo is reverberating / slightly subcritical, not critical)
- Read: full (main text, highlights, both figures and captions, annotated reference list). The review is short and does not print the m–τ formula or species-specific m/τ values; those are added below from the standard branching-process relation and clearly marked.

## Question
After 25 years (Bak 1987 → Beggs & Plenz 2003 → 2019), what is established about criticality in neural systems, what is still controversial, and is "the brain is critical" the right hypothesis — or is in-vivo cortex better described as operating at a tunable distance below criticality?

## Data and methods
Review; no new data. Two methodological routes are contrasted (Fig. 2):
1. **Conventional avalanche analysis**: record a subset of neurons/channels, bin time, define an avalanche as a run of non-empty bins bounded by empty bins, look at the size distribution; a critical branching process gives P(s) ∝ s^−3/2 (and, for random subsampling of a critical system, an approximate power law should survive).
2. **Multistep regression (MR) estimator** (Wilting & Priesemann 2018, Nat Commun 9:2325, starred ref [30]): do not cut activity into avalanches; use the autocorrelation of the ongoing population activity across many lags to infer the branching parameter m, i.e. the distance to criticality, continuously. Claimed properties: invariant to (random) subsampling; works with a few tens of multi-unit channels; no spike sorting; no need for a separation of timescales (pauses between avalanches).

## Main results (of the review's argument)
- **Appeal of criticality**: models at criticality maximise many computational quantities — number of metastable states, dynamic range, mutual-information transmission, active information storage, input–output computational power, efficient non-convex optimisation (starred refs: Boedecker 2012 [18]).
- **Costs of criticality**: response variability diverges (low specificity/reliability); critical slowing down means a network takes too long to finish one computation before the next input. Proposed design principle: **sufficient performance for the task**, i.e. a task-dependent trade-off (sensitivity vs specificity, representation quality vs integration time, detection vs discrimination — Clawson 2017 [27]; transfer entropy peaks in the disordered/subcritical side — Barnett 2013 [91]). The optimum need not be at m = 1.
- **Evidence**: power-law avalanches in cultures/slices (Beggs & Plenz 2003 [33]) and in many coarse in-vivo signals (LFP, imaging, MEG/EEG, BOLD). But avalanches reconstructed from **in-vivo spikes** usually deviate from power laws, and the authors argue these deviations are *not* simply subsampling artefacts (random subsampling of a critical system should preserve an approximate power law; Levina & Priesemann 2017 [28]). Hence in-vivo spiking is not exactly critical.
- **MR on in-vivo spikes gives 0.94 < m < 0.998**, consistently across areas, species and tasks (refs [30], [59] Wilting & Priesemann Cereb Cortex 2019). No per-species table is given in the review.
- **In vitro vs in vivo**: in-vitro networks can self-organise to criticality (absence of input, different topology); in vivo, external input h keeps the network away from m = 1 (homeostatic plasticity + input determine the state: Zierenberg, Wilting & Priesemann 2018 PRX [9]). This reconciles the two literatures.

## Claims about criticality / dynamics and the evidence behind them
### The reverberating regime (central proposal)
- **Branching parameter m** = mean number of events (spikes) caused by one event in the next time step. m < 1 subcritical, m = 1 critical, m > 1 supercritical. The review describes the critical state as the boundary where "on average one spike causes one spike" in its targets; Fig. 1a plots m (or σ) as control parameter with critical point m_C, and the order parameter for avalanche criticality is the probability that an avalanche lasts forever.
- The usual driven model (not written out in this review; from refs [30], [59]): A(t+1) = m·A(t) + h, with h the external drive.
- **Intrinsic timescale** (standard relation, *not printed in the review*): autocorrelation C(k) ∝ m^k, so τ = −Δt / ln m (Δt = bin/step). For the reported range 0.94 < m < 0.998 this gives τ ≈ 16–500 time steps; in seconds it depends on Δt (the review describes the corresponding short-term memory as "a few hundred milliseconds to a few seconds").
- **Axis, not dichotomy** (Fig. 2 rasters): m = 0 asynchronous-irregular / Poisson-like, no memory; **m = 0.98 reverberating**: activity echoes for a finite but long time; m = 0.9999 near-critical: large, long, highly variable bursts. The reverberating regime is the band just below criticality (roughly 0.9 ≲ m < 1; the in-vivo values are 0.94–0.998).
- **Why reverberating is advantageous** (the review's arguments, Fig. 1b): sensitivity, response variance, correlation length and autocorrelation time all diverge at m = 1; just below it they are large but finite, and they change *steeply* with small changes of m. Therefore (i) small parameter changes (neuromodulation, attention, input) can rapidly retune computational properties — **"dynamic adaptive computation"**; (ii) small inputs are amplified while keeping a **safety margin** from the runaway (supercritical, epileptiform) instability; (iii) the network carries an **adjustable short-term memory** (hundreds of ms to seconds); (iv) different areas/tasks can sit at different points of the band instead of one fixed optimum.
- **Distance to criticality** ε = 1 − m is the continuous quantity of interest; power-law avalanche statistics are expected only up to a cutoff set by ε (and system size), so a reverberating system can look "approximately scale-free" over a limited range.

### Subsampling and coarse sampling
- Avalanche statistics depend on the choice of bin size, threshold, and number of channels; with ongoing activity without clear pauses, cascades merge and split. Power laws can also come from time-varying input (Priesemann & Shriki 2018) or from analysis choices; a power-law fit alone is not evidence of SOC.
- Spike subsampling biases the *conventional* branching estimate (the review contrasts avalanche-based analysis with MR; the explicit "conventional estimator biased towards 0" statement is in ref [30], not elaborated here).
- **Coarse sampling** (LFP, EEG, MEG, BOLD): each sensor sums overlapping populations, which inflates inter-electrode correlations and can produce power-law-like avalanches **even when the underlying spiking network is reverberating, not critical** (ref: Pinheiro Neto, Spitzner & Priesemann, then in preparation). So power laws in coarse signals do not show that neurons are critical.

### Open topics / novel concepts
- **Several "criticalities"**: avalanche criticality (stable/unstable, absorbing-state transition), edge of chaos (ordered/chaotic), edge of synchrony (non-oscillatory/oscillatory, asynchronous/synchronous). They share signatures (avalanches, critical slowing down) but are often used interchangeably without justification.
- **Statistical vs dynamical criticality**: diverging specific heat in maximum-entropy models (starred [75] Savin & Tkačik 2017) — relation to dynamical criticality unclear.
- **State/task dependence**: criticality markers change with sleep/wake, consciousness, attention, behavioural state and stimulation — interpreted as adaptation of m to the state, not self-organisation to a single critical point.
- **Hierarchy of timescales**: distance to criticality and intrinsic timescale increase along sensory/visual hierarchies (Murray 2014; Chaudhuri 2015 [81] starred). Prediction: this hierarchy is modulated by vigilance and task; testing it is the open challenge.

### Figures
- Fig. 1: (a) control parameter m with critical point; SOC = feedback that drives m back to m_C; other transitions listed. (b) sensitivity, response variance, correlation length, autocorrelation time diverge at m_C; a reverberating network changes them quickly with small Δm.
- Fig. 2: rasters for AI, reverberating (m = 0.98) and near-critical (m = 0.9999) activity; top route = avalanche size distributions (exponential-like for Poisson, power law for critical, also under subsampling); bottom route = MR on the ongoing activity.

### Starred references (annotations, paraphrased)
[5] Muñoz 2018 RMP (broad review); [33] Beggs & Plenz 2003 (first experimental evidence); [30] Wilting & Priesemann 2018 Nat Commun (measuring criticality beyond avalanche distributions — MR); [8] Levina, Herrmann & Geisel 2009 PRL (model self-organising to criticality over a large parameter range); [18] Boedecker 2012 (information-processing measures maximal at criticality); [91] Barnett 2013 (transfer entropy peaks subcritically); [81] Chaudhuri 2015 (hierarchical processing near a phase transition); [9] Zierenberg 2018 PRX (homeostasis + input set the state); [27] Clawson 2017 (detection vs discrimination trade-off); [75] Savin & Tkačik 2017 (thermodynamic criticality).

## Limitations and criticisms
- Stated: linking specific changes in reverberation to tasks is still to be done; the hierarchy-modulation prediction is untested.
- Own: the in-vivo m range rests mostly on the authors' own MR analyses of spikes; MR assumes a (linear, stationary) driven branching / AR(1)-like process — non-stationary input, oscillations, or several timescales bias the single-exponential fit (later addressed in the mrestimator toolbox with complex fit functions). The review does not discuss what MR gives on continuous coarse signals such as EEG. Critics of the whole framework (Touboul & Destexhe 2010/2017, neutral theory — Martinello 2017) are only partially addressed (time-varying drive, analysis choices). Proponents of near-exact criticality (Plenz/Beggs groups; Fontenele 2019) would object that spike subsampling and state (anaesthesia/sleep) can explain lower m.

## Relevance to this project
- **Axis Avalanches** (`avalanche_criticality/branching_ratio.py`, `binarization.py`, `power_law.py`): our σ estimators ("bins", "ancestors" Beggs-Plenz, "geometric" Sorrentino) are *conventional* estimators on thresholded scalp-EEG events. They are biased by (i) subsampling (19 channels of a huge network), (ii) bin choice, and — key point of this review — (iii) **coarse sampling and volume conduction**, which can make a reverberating system look critical. So "σ ≈ 1" or "τ ≈ 1.5" in our EEG is not evidence that neurons are critical.
- What to copy: report the full m axis and an intrinsic timescale. Add an MR estimate (`mrestimator`, r_k = b·m^k) on per-sample event counts (or on the continuous ICA-reconstructed signal as an AR-like timescale), give m, ε = 1 − m and τ = −Δt/ln m, and compare PS vs NPS and ayahuasca vs placebo on τ, not on "critical or not".
- What to check: dependence of σ and exponents on threshold, bin (Δt vs IEI; our max_iei_s = 8 ms) and channel number (sub-arrays); a phase-shuffled / time-varying-rate surrogate. Our 5-ICA-component reconstruction further mixes sources → stronger coarse-sampling bias.
- Interpretation for PPR / photic stimulation: the reverberating view predicts that stimulation (input h) pushes m and τ, and that photoparoxysmal responses correspond to loss of the safety margin (m → ≥ 1) — a testable, continuous hypothesis.

## Key equations / definitions
- m = ⟨number of descendants per event⟩; critical m_C = 1. Driven model A(t+1) = m·A(t) + h (from refs [30],[59]).
- C(k) ∝ m^k ⇒ τ = −Δt/ln m (standard; not printed here). ε = 1 − m.
- Critical branching: P(s) ∝ s^−3/2.

## Related papers cited that we should know
- Wilting & Priesemann 2018 Nat Commun 9:2325 — MR estimator, subsampling-invariant m.
- Wilting & Priesemann 2019 Cereb Cortex — reverberating model captures and predicts cortical spike propagation.
- Zierenberg, Wilting & Priesemann 2018 PRX 8:031018 — homeostasis + input set the dynamical state.
- Priesemann et al. 2014 Front Syst Neurosci — driven, slightly subcritical in vivo.
- Levina & Priesemann 2017 Nat Commun — subsampling scaling.
- Priesemann & Shriki 2018 PLoS CB — time-varying drive and apparent criticality.
- Pinheiro Neto, Spitzner & Priesemann (coarse sampling bias; then in preparation).
- Clawson 2017; Barnett 2013; Boedecker 2012; Chaudhuri 2015; Murray 2014; Savin & Tkačik 2017; Muñoz 2018.
