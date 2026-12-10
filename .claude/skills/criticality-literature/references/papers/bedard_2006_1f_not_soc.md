# Does the 1/f frequency scaling of brain signals reflect self-organized critical states?
- Claude Bédard, Helmut Kröger, Alain Destexhe, 2006, Physical Review Letters 97: 118102. DOI 10.1103/PhysRevLett.97.118102, PMID 17025932 (no PMC full text). Not on Drive.
- Type: empirical + model
- Read: full text (6 pages incl. figures) read INDIRECTLY through the Undermind full-text reader (sub-agent summary with numbers), since PubMed has no full text and arxiv.org is blocked here. Not read line by line by me.

## Question
Does the 1/f power spectrum of cortical LFPs indicate self-organized criticality, or can it be explained otherwise?

## Data and methods
- Cats, parietal association cortex, wake and slow-wave sleep; bipolar high-impedance LFP electrodes (1 mm apart) and unit activity at 8 sites (same type of data as Destexhe et al. 1999).
- LFP sampled at 300 Hz with 150 Hz 4th-order low-pass (Fig. 1 caption). PSD in successive 32 s epochs, averaged over 200 s (wake) and 500 s (SWS). Same qualitative result at other electrodes and in three other animals (not shown).
- Units: ISI distributions of single neurons (22 waking neurons); avalanches from ensemble spike times, bins 1–16 ms, compared with Poisson processes of the same statistics.
- Model: spike trains convolved with an exponential synaptic kernel (τ = 10 ms in the illustration) to reconstruct synaptic current; LFP = current passed through a filter with |F(ω)|² ∝ 1/ω (frequency-dependent extracellular medium).

## Main results
- Wake LFP PSD: ≈ 1/f between 1 and 20 Hz, ≈ 1/f³ between 20 and 65 Hz (beta peak at 20 Hz). SWS: extra slow power masks the low-frequency 1/f; 1/f³ at 20–65 Hz remains.
- ISIs not power law: wake close to exponential (Poisson); fit correlation exponential 0.91 ± 0.13 vs power law 0.86 ± 0.16 (22 neurons); 0.999 ± 0.001 for 7 neurons with > 2000 spikes. SWS: long silences, tail fit by a lower-rate Poisson process.
- Avalanche size distribution (wake, units): exponential-like, similar to Poisson surrogate; not a power law. No exponent or avalanche count reported.
- Reconstructed synaptic current PSD: ≈ flat then 1/f² (Lorentzian). Adding a 1/f filter gives 1/f and 1/f³ as measured.

## Claims about criticality and the evidence
- 1/f in the LFP can come from filtering of Poisson-like synaptic currents by the extracellular medium; it does not imply SOC in the neuronal activity (evidence: non-power-law ISIs and avalanches + filter model reproducing both slopes).
- Authors do not claim to exclude criticality everywhere; other dynamics (e.g. metastable states) were not tested.

## Limitations and criticisms
- 8 recording sites: subsampling; small bins (≤ 16 ms) – both later used by proponents (Priesemann 2009; Hengen & Shew 2025) to dismiss the negative result. Dehghani et al. 2012 repeated it with 96-electrode arrays.
- The 1/f filter is postulated here; its physical basis (ionic diffusion) is developed in Bédard & Destexhe 2009 and is debated (Logothetis et al. measured nearly resistive tissue; discussed in Bédard & Destexhe's later model).
- Fit comparison by Pearson correlation is weak statistics.

## Relevance to this project
- Power axis (aperiodic slope / 1/f): an aperiodic exponent change between PS/NPS or ayahuasca/placebo should not be read as a change in criticality; it may reflect E/I or synaptic time constants and, at the scalp, additional filtering by tissue/skull. The project should state this whenever the aperiodic slope is called a criticality marker (O'Byrne & Jerbi 2022 do call 1/f "consistent with critical dynamics").
- Avalanches axis: a Poisson surrogate with matched rates is the baseline this paper used; add it.
- Synchrony/LRTC: DFA on amplitude envelopes is a separate claim, not covered by this paper.

## Key equations / definitions
- LFP PSD = |F(ω)|² × PSD_current; with |F|² ∝ 1/ω, current slopes 0 and −2 become −1 and −3.

## Related papers cited that we should know
- Bak, Tang & Wiesenfeld 1987 – SOC and 1/f.
- Beggs & Plenz 2003 – neuronal avalanches in vitro.
- Bédard and colleagues 2003 and 2005 (years from Undermind cite keys Bed03, Bed05) – low-pass filtering of LFPs by extracellular media (titles from Undermind author search: "Modeling extracellular field potentials and the frequency-filtering properties of extracellular space"; "Model of low-pass filtering of local field potentials in brain tissue").
