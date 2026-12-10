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
- Bédard, Kröger & Destexhe 2006, *Phys Rev Lett* — 1/f scaling of LFP need not reflect SOC.
- Touboul & Destexhe 2010, *PLoS ONE* — Power laws and avalanches from stochastic (non-critical) dynamics.
- Dehghani et al. 2012, *Front Physiol* — Avalanche analysis in cat, monkey, human: no clear power laws in vivo.
- Schwab, Nemenman & Mehta 2014, *Phys Rev Lett* — Zipf's law without fine-tuning (latent variables).
- Touboul & Destexhe 2017, *Phys Rev E* — Power-law statistics and universal scaling without criticality.
- Nonnenmacher et al. 2017, *PLoS Comput Biol* — Signatures of criticality from random subsampling.
- Martinello et al. 2017, *Phys Rev X* — Neutral theory: scale-free avalanches without criticality.
- Priesemann & Shriki 2018, *PLoS Comput Biol* — Time-varying external drive can give apparent criticality.
- Morrell, Sederberg & Nemenman 2021, *Phys Rev Lett* — Latent dynamical variables produce spatiotemporal criticality signatures.
- Destexhe & Touboul 2021, *eNeuro* — Is there sufficient evidence for criticality in cortical systems?
- O'Byrne & Jerbi 2022, *Trends Neurosci* — How critical is brain criticality? (balanced review)
- Gautam, Hoang, McClanahan, Grady & Shew 2015, *PLoS Comput Biol* — Maximizing sensory dynamic range by tuning (both sides).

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
