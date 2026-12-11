# Brain criticality: seed bibliography

Seed list written from memory: check authors, year and DOI with PubMed / Undermind before citing
in a paper. Grows through `reading-log.md`.

## Foundations (physics)
- Bak, Tang & Wiesenfeld 1987, *Phys Rev Lett* — Self-organized criticality (sandpile).
- Langton 1990, *Physica D* — Computation at the edge of chaos.
- Sethna, Dahmen & Myers 2001, *Nature* — Crackling noise (exponent relations, shape collapse).
- Clauset, Shalizi & Newman 2009, *SIAM Review* — Power-law distributions in empirical data (MLE, KS, LR tests).
- Book: Pruessner 2012, *Self-Organised Criticality* (Cambridge UP).
- Book: Plenz & Niebur (eds.) 2014, *Criticality in Neural Systems* (Wiley-VCH).

## Proponents: core evidence and theory
- Beggs & Plenz 2003, *J Neurosci* — Neuronal avalanches in cortical slices (τ ≈ 1.5, σ ≈ 1).
- Linkenkaer-Hansen et al. 2001, *J Neurosci* — Long-range temporal correlations in human oscillations (DFA).
- Haldeman & Beggs 2005, *Phys Rev Lett* — Critical branching maximizes information storage.
- Kinouchi & Copelli 2006, *Nat Phys* — Optimal dynamic range at criticality.
- Levina, Herrmann & Geisel 2007, *Nat Phys* — Dynamical synapses causing SOC.
- Chialvo 2010, *Nat Phys* — Emergent complex neural dynamics.
- Shew et al. 2009 / 2011, *J Neurosci* — Dynamic range and information capacity peak at criticality.
- Friedman et al. 2012, *Phys Rev Lett* — Universal critical dynamics, crackling-noise relation and shape collapse.
- Shriki et al. 2013, *J Neurosci* — Neuronal avalanches in resting-state MEG.
- Tagliazucchi et al. 2012, *Front Physiol* — Criticality in large-scale fMRI dynamics (point process).
- Shew & Plenz 2013, *Neuroscientist* — Functional benefits of criticality.
- Hesse & Gross 2014, *Front Syst Neurosci* — SOC as a fundamental property of neural systems (review).
- Cocchi, Gollo, Zalesky & Breakspear 2017, *Prog Neurobiol* — Criticality in the brain: synthesis.
- Muñoz 2018, *Rev Mod Phys* — Colloquium: criticality and dynamical scaling in living systems.
- Ma, Turrigiano, Wessel & Hengen 2019, *Neuron* — Homeostatic tuning to criticality in vivo.
- Fontenele et al. 2019, *Phys Rev Lett* — Criticality between cortical states.
- Dahmen et al. 2019, *PNAS* — Second type of criticality (λmax of effective connectivity, covariance width).
- Hardstone et al. 2012, *Front Physiol* — DFA tutorial for neuronal oscillations.
- Bruining et al. 2020, *Sci Rep* — fE/I: functional excitation-inhibition ratio.
- Toker et al. 2022, *PNAS* — Consciousness supported by near-critical slow cortical electrodynamics (0-1 chaos test).
- Maschke et al. 2024 — Avalanche repertoire, DCC (used in `avalanche_criticality/`; verify venue).
- Sorrentino et al. 2021 — Avalanche patterns / functional repertoire in MEG (verify venue).

## Quasi-/sub-criticality, reverberating regime, Griffiths phases
- Priesemann et al. 2014, *Front Syst Neurosci* — In vivo spike avalanches suggest a slightly subcritical state.
- Wilting & Priesemann 2018, *Nat Commun* — MR estimator: branching ratio under subsampling.
- Wilting & Priesemann 2019, *Cereb Cortex* — Between perfectly critical and fully irregular: reverberating regime.
- Moretti & Muñoz 2013, *Nat Commun* — Griffiths phases on hierarchical-modular networks.
- Williams-García, Moore, Beggs & Ortiz 2014, *Phys Rev E* — Quasicritical brain dynamics.
- Di Santo et al. 2018, *PNAS* — Landau–Ginzburg theory of cortex dynamics (synchronization transition).

## Critics and null models
(Destexhe's work: see the dedicated subsection below.)
- Schwab, Nemenman & Mehta 2014, *Phys Rev Lett* — Zipf's law without fine-tuning (latent variables).
- Nonnenmacher et al. 2017, *PLoS Comput Biol* — Signatures of criticality from random subsampling.
- Martinello et al. 2017, *Phys Rev X* — Neutral theory: scale-free avalanches without criticality.
- Priesemann & Shriki 2018, *PLoS Comput Biol* — Time-varying external drive can give apparent criticality.
- Morrell, Sederberg & Nemenman 2021, *Phys Rev Lett* — Latent dynamical variables produce spatiotemporal criticality signatures.
- O'Byrne & Jerbi 2022, *Trends Neurosci* — How critical is brain criticality? (balanced review)
- Gautam, Hoang, McClanahan, Grady & Shew 2015, *PLoS Comput Biol* — Maximizing sensory dynamic range by tuning (both sides).

### Alain Destexhe and co-workers (critics; verified on PubMed, December 2026)
Main line of argument: power laws, 1/f spectra and universal scaling also arise in non-critical
systems (stochastic surrogates, asynchronous irregular networks, filtering by the extracellular
medium), so they are not sufficient evidence of criticality.
- Bédard C, Kröger H, Destexhe A 2006, *Phys Rev Lett* 97:118102 — Does the 1/f frequency scaling of brain signals reflect self-organized critical states? Global signals scale as 1/f in some bands, but simultaneously recorded neuronal activity is not consistent with critical states; non-critical model of 1/f. PMID 17025932, doi:10.1103/PhysRevLett.97.118102
- Bédard C, Destexhe A 2009, *Biophys J* — Macroscopic models of local field potentials and the apparent 1/f noise in brain activity (1/f from frequency-dependent properties of the medium). PMID 19348744, doi:10.1016/j.bpj.2008.12.3951
- El Boustani S, Marre O, Béhuret S, Baudot P, Yger P, Bal T, Destexhe A, Frégnac Y 2009, *PLoS Comput Biol* — Network-state modulation of power-law frequency-scaling in visual cortical neurons. PMID 19779556, doi:10.1371/journal.pcbi.1000519
- Touboul J, Destexhe A 2010, *PLoS ONE* 5:e8982 — Can power-law scaling and neuronal avalanches arise from stochastic dynamics? LFP negative-peak event sizes look power-law but are not robust to threshold and fail KS tests; similar scaling from stochastic processes without criticality. PMID 20161798, doi:10.1371/journal.pone.0008982
- Dehghani N, Bédard C, Cash SS, Halgren E, Destexhe A 2010, *J Comput Neurosci* — Simultaneous EEG/MEG spectra suggest a non-resistive extracellular medium (EEG scaling between 1/f and 1/f²). PMID 20697790, doi:10.1007/s10827-010-0263-2
- Dehghani N, Hatsopoulos NG, Haga ZD, Parker RA, Greger B, Halgren E, Cash SS, Destexhe A 2012, *Front Physiol* 3:302 — Avalanche analysis in cat, monkey and human cortex in wake, SWS and REM (96-electrode arrays): unit avalanches never clearly power-law; LFP avalanches only partly; data better explained by balanced excitation-inhibition. PMID 22934053, doi:10.3389/fphys.2012.00302
- Touboul J, Destexhe A 2017, *Phys Rev E* 95:012413 — Power-law statistics and universal scaling in the absence of criticality: independent stochastic surrogates of asynchronous irregular networks reproduce power laws and scaling collapse. PMID 28208383, doi:10.1103/PhysRevE.95.012413
- Bédard C, Gomes JM, Bal T, Destexhe A 2017, *J Integr Neurosci* — Framework to reconcile frequency scaling from intracellular recordings, LFP, EEG and MEG (1/f filtering of ionic diffusion). PMID 28891497, doi:10.3233/JIN-160001
- Destexhe A, Touboul JD 2021, *eNeuro* 8(2):ENEURO.0551-20.2021 — Is there sufficient evidence for criticality in cortical systems? Replicates the analysis used to claim universal criticality across preparations on spike trains of two non-critical systems and finds the same signatures; the criteria used are not sufficient. PMID 33811087, doi:10.1523/ENEURO.0551-20.2021

Destexhe's arguments (synthesis from the full-reading notes in `papers/`):
1. Thresholding a noisy continuous signal produces apparent power laws (Touboul & Destexhe 2010; Dehghani 2012).
2. Exponents depend on the detection threshold (same sources; Dehghani tested 17 levels).
3. In vivo firing and spike avalanches are Poisson-like in wake, SWS and REM, cat/monkey/human (Bédard 2006; Dehghani 2012).
4. A shared slowly fluctuating input gives τ ≈ 3/2, α ≈ 2 and shape collapse without criticality (Touboul & Destexhe 2017).
5. The crackling scaling relation is not sufficient: it fails in the tails of non-critical models but passes on bulk fits with cutoffs (2017; Destexhe & Touboul 2021).
6. Fitting choices (xmin = 1, xmax = N, log-log regression, no exponential alternatives) bias towards power laws (Dehghani 2012; 2010).
7. 1/f spectra can come from extracellular filtering, not SOC (Bédard 2006; Bédard & Destexhe 2009).
8. "Universal" criticality across cultures, slices and anesthesia weakens the functional claim (2021).
9. Volume conduction may inflate large LFP avalanches (proposed, Dehghani 2012).
10. The position is agnostic: asks for a precise definition of the transition and tests with non-critical controls.
Counterpoint: Hengen & Shew 2025 blame small time bins and subsampling for negative results.
Controls this implies for our EEG: time-shuffled events per channel; Poisson events with a common OU or envelope-derived rate at matched event rate; common-threshold and time-bin sweeps; positive and negative excursions separately; exponential, lognormal, two-exponential and truncated power law with Clauset xmin. IPS photic drive and ayahuasca alpha modulation are shared inputs of the kind in argument 4.

Implication for this project: our avalanches come from thresholded scalp EEG (`avalanche_criticality/binarization.py`); Touboul & Destexhe 2010/2017 apply directly — always report threshold dependence, Clauset/LR tests and a stochastic or phase-randomized surrogate before calling an exponent "critical".

## Brain states (anesthesia, sleep, psychedelics, epilepsy, disorders)
- Priesemann et al. 2013, *PLoS Comput Biol* — Neuronal avalanches differ from wakefulness to deep sleep.
- Meisel et al. 2013, *J Neurosci* — Fading signatures of criticality during sustained wakefulness.
- Alonso et al. 2014, *Front Neural Circuits* — Dynamical criticality during induction of anesthesia (ECoG).
- Solovey et al. 2015, *J Neurosci* — Loss of consciousness and stabilization of cortical activity.
- Carhart-Harris et al. 2014, *Front Hum Neurosci* — Entropic brain hypothesis (psychedelics).
- Meisel et al. 2012, *PLoS Comput Biol* — Failure of adaptive self-organized criticality during epileptic seizure attacks.
- Zimmern 2020, *Front Neural Circuits* — Why brain criticality is clinically relevant (scoping review).

## Toolboxes
- `powerlaw` (Alstott, Bullmore & Plenz 2014, *PLoS ONE*).
- NCC toolbox (Marshall et al. 2016, *Front Physiol*) — avalanche analysis, shape collapse.
- `mrestimator` (Spitzner et al. 2021, *PLoS ONE*) — MR branching ratio under subsampling.
- `edgeofpy` (Toker / Maschke) — 0-1 chaos test, λmax, DCC.
- NBT / `crosci` — DFA and fE/I.
- `specparam` / FOOOF (Donoghue et al. 2020, *Nat Neurosci*) — aperiodic exponent.

- Deco, Ponce-Alvarez et al. 2014, J Neurosci — feedback inhibition control fits empirical FC better and more robustly than tuning to the edge of a bifurcation (note in `dynamical-systems-brain/references/papers/deco_2014_local_ei_ratio_fic.md`): a good fit without fine-tuned criticality.
