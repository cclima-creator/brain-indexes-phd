# Consciousness is supported by near-critical slow cortical electrodynamics
- Toker D, Pappas I, Lendner JD, Frohlich J, Mateos DM, Muthukumaraswamy S, Carhart-Harris R, Paff M, Vespa PM, Monti MM, Sommer FT, Knight RT, D'Esposito M; 2022; PNAS 119(7): e2024455119; DOI 10.1073/pnas.2024455119; PMC8851554 (read via PubMed Central; no Drive copy)
- Type: model + empirical (mean-field simulation, ECoG/MEG/EEG reanalysis)
- Read: full main text and Methods; SI Appendix (model equations, 0-1 test details, Tables S1-S8, Figs S1-S14) not included

## Question
Near which specific critical point do slow cortical electrodynamics sit during consciousness, and on which side? Do unconscious states (GABAergic anesthesia, generalized seizures, disorders of consciousness) move away from it, and does LSD move toward it?

## Data and methods
- Model: Steyn-Ross/Sleigh mean-field cortex (Liley-based) with inhibitory gap-junction coupling; wake = E/I balance + strong gap junctions (weak chaos from Turing-Hopf interaction); GABAergic anesthesia = more inhibition + slightly fewer gap junctions; generalized seizure = strong gap-junction reduction (Hopf -> periodic). 10-s simulations; parameter sweep of 773 extra states. Ground-truth largest Lyapunov exponent (LLE) of the deterministic part.
- Data: ECoG of 2 macaques and 5 human epilepsy patients awake; 2 macaques + 3 humans under propofol (or propofol + sevoflurane); 2 humans with generalized seizures (ECoG) + 1 (MEG); **MEG of 16 subjects under LSD vs saline placebo** (reanalysis of Carhart-Harris et al. 2016); EEG of 4 traumatic brain injury patients recovering consciousness (GCS-based split).
- Chaoticity: **modified 0-1 test for chaos** (Gottwald & Melbourne; Dawes & Freeland modification), discretised by taking local minima and maxima, applied after **low-pass filtering at a channel- and trial-specific cutoff** chosen with **FOOOF** in 1-6 Hz (upper edge of slowest detected peak; mean cutoff 3.27 ± 0.48 Hz). Channels without a 1-6 Hz peak excluded. Output K in [0, 1].
- Information richness: LZ complexity (binarised at mean of |analytic signal|), univariate (median across channels), joint (Zozor), concatenated (Schartner); **normalised by LZ of phase-randomised surrogates** (found most robust to spectral changes); data low-passed at 45 Hz to limit EMG.
- Stats: Simonsohn two-lines test for inverse-U; ANCOVA for cutoff and relative low-frequency power; partial correlations; block bootstrap (30-s blocks) within DOC patients; criticality index c(K; alpha).

## Main results
- Model: LZ (all three variants) peaks near LLE = 0; simulated waking sits on the **chaotic side**, anesthesia strongly chaotic, seizure periodic; both lose information.
- K tracks ground-truth LLE in simulation (r = 0.84; partial rho = 0.82 controlling cutoff), robust to white and pink measurement noise.
- Data: inverse-U between K (normalised to own waking baseline) and univariate and concatenated LZ, not joint LZ (two-lines test P = 0.137 for one line). Anesthesia: K up, LZ down. Seizure: K down, LZ down. **LSD: small but significant decrease of K with LZ increase**; LSD-related decrease of K correlated with rated intensity (partial rho = 0.55, P = 0.033, controlling cutoff frequency).
- ANCOVA: neither filter cutoff nor relative low-frequency power explained K variance; brain state did. Surrogate analyses suggest low-frequency signals are predominantly deterministic, with no difference in stochasticity across states.
- Criticality index c (alpha = 0.85) higher in conscious than unconscious states across 12 subjects (Bonferroni P = 0.016); c correlates with univariate LZ (partial rho = 0.66); increased within all 4 DOC patients on recovery.

## Claims about criticality / dynamics and the evidence behind them
- Claims: (i) conscious slow (< ~4 Hz) cortical dynamics are near **edge-of-chaos criticality** (LLE = 0), specifically weakly chaotic; (ii) LSD moves them toward the edge from the chaotic side, which raises information richness; (iii) "criticality" must be defined relative to a specific transition - avalanche power laws, DFA, coherence are non-specific.
- Evidence: model-based inference plus 0-1 test K on real data. The LSD evidence is one MEG dataset, small effect, and the authors note K variance is high near criticality and K is sensitive to preprocessing - risk of misclassifying the side.
- Notes that waking dynamics may sit near several critical points simultaneously (Turing, Hopf, onset of chaos, firing-rate transition in the model).

## Limitations and criticisms
- Authors: preprocessing sensitivity of K; possible misclassification of side; DOC patients received drugs; n = 4 DOC; only slow band analysed (alpha band chaos not studied).
- Own: the "side" conclusion depends on trusting one mean-field model's placement of wake; small heterogeneous samples (2-5 per state, some macaques); FOOOF-based channel exclusion differs across states (state-dependent selection); 0-1 test on low-passed signals is partly determined by filter properties and peak sharpness; LSD MEG effect "small". The inverse-U uses normalised values across very different modalities.

## Relevance to this project
- **Chaos axis**: the repo already has `edge_of_chaos/chaos_indexes.py::compute_01_chaos_test` (with `lowpass_hz` and `minmax_downsample`), `compute_spectral_slope` and `compute_lempel_ziv_complexity`. To follow Toker: (1) choose the low-pass cutoff per channel/epoch from a FOOOF/specparam peak in 1-6 Hz rather than a fixed value; (2) use min/max discretisation; (3) report K together with LZ normalised by phase-randomised surrogates (our current LZ uses median binarisation and C(n) log2(n)/n normalisation - spectral changes such as alpha loss will move it); (4) covary cutoff frequency and relative low-frequency power.
- **Prediction for ayahuasca**: if ayahuasca behaves like LSD, expect small **decrease** of K in the slow band with LZ increase vs placebo. This is opposite to the naive "more entropy = more chaos". It also means "more entropy" is not "closer to criticality" unless the starting side is known.
- **EEG constraints**: scalp EEG at 250 Hz with eyes-closed alpha and 5-ICA reconstruction; slow band (< 4 Hz) on scalp is contaminated by eye movement and sweat artifacts, which are likely different under ayahuasca (nausea, movement). Many channels may lack a 1-6 Hz FOOOF peak in eyes-closed wake.
- **Avalanche axis**: Toker explicitly warns that avalanche power laws do not identify which critical point; do not equate our avalanche/branching-ratio results with edge-of-chaos results.

## Key equations / definitions
- FOOOF: P = L + sum G_n; G_n = a exp(-(F-c)^2 / (2 w^2)); L = b - log(k + F^chi).
- Criticality index: c = K/alpha if K < alpha; c = 1 - (K - alpha)/(1 - alpha) if K >= alpha (alpha = 0.85 chosen).
- LLE = 0 edge of chaos; > 0 chaotic; < 0 periodic/stable.

## Related papers cited that we should know
- Steyn-Ross, Steyn-Ross & Sleigh 2013 - mean-field cortex with gap junctions (ref 28).
- Gottwald & Melbourne 2004/2005; Dawes & Freeland 2008 - 0-1 chaos test (40-43).
- Toker et al. 2020 - 0-1 test applied to biological time series (ref 27).
- Donoghue et al. 2020 - FOOOF (45).
- Schartner et al. 2015, 2017 - LZ in anesthesia/sleep and psychedelics (46, 120).
- Carhart-Harris et al. 2016 - LSD MEG dataset (100).
- Solovey et al. 2015 - propofol increases stability (linear AR eigenvalues), apparent contrary result (101).
- Bertschinger & Natschläger 2004 - computation at the edge of chaos.
