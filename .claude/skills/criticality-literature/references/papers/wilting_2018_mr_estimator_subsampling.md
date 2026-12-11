# Inferring collective dynamical states from widely unobserved systems
- Jens Wilting, Viola Priesemann (equal contribution), 2018, Nature Communications 9:2325. DOI 10.1038/s41467-018-04725-4. Not on Drive (full text via Undermind workspace "Criticality – Wilting & Priesemann 2019 reading", cite key Wil16).
- Type: method + empirical (neural spiking and epidemiology)
- Read: full main text and figure captions. Supplementary Notes (detailed consistency tests, Suppl. Table 1, per-dataset unit counts, Suppl. Note 10) were not in the text read.
- Reading-list entry #92 (starred in the review).

## Question
When only a tiny fraction of a system's units is observed (spatial subsampling), can one still infer how close the collective dynamics are to instability (m = 1)? The conventional linear-regression estimate of the branching ratio is strongly biased by subsampling; the paper proposes and validates a subsampling-invariant alternative, the multistep-regression (MR) estimator.

## Data and methods
- Model class: first-order autoregressive / branching process (PAR), E[A_{t+1} | A_t] = m A_t + h. m < 1 stable, m = 1 boundary, m > 1 unstable.
- Subsampling model: observed a_t with E[a_t | A_t] = α A_t + β (observed activity proportional in expectation to full activity; α need not be known).
- Conventional estimator: slope r_1 of a_{t+1} vs a_t. MR estimator: slopes r_k for lags k = 1..k_max, fit r_k = b·m^k; m from the decay rate, b absorbs the subsampling factor. Numerical k_max and bin width not given in the main text (cat example: lags plotted up to 600 ms).
- Consistency checks: conservative automated tests that the PAR approximation is adequate and data are stationary; e.g. recordings whose r_k show an offset (not explained by a PAR, possible non-stationarity) were excluded. Details in Suppl. Note 5 / Table 1 (not read).
- Simulations: branching network (BN) N = 10^4 with m = 0.9, 0.99, 0.999; subsampling 1, 10, 100 units; example branching process m = 0.9, h = 10; Bak–Tang–Wiesenfeld (BTW) sandpile as a non-PAR test. Comparison with a Kalman-filter estimator. Matched models of the cat recording: AI (m = 0), reverberating (m = 0.98), near-critical (m = 0.9999).
- Neural data: in vivo spikes from macaque prefrontal cortex (memory task), anesthetized cat visual cortex (no stimulus, 50 single units), rat hippocampus (foraging). Subsampling test on cat: random subsets of n of the 50 units down to a single unit.
- Epidemiology: weekly German case reports (norovirus, measles, invasive MRSA); WHO measles reports for 124 countries with vaccination rates; artificial thinning with retention probability α = 1, 0.5, 0.2, 0.01.

## Main results
- Simulation BN m = 0.9: sampling 10% or 1% gives conventional m_C = 0.312 or 0.047 (looks Poisson). BN m = 0.99: m_C ≈ 0.37, 0.1, 0.02 with 100, 10, 1 sampled units. MR recovers the true m in all cases; Kalman is fine for mild but biased for strong subsampling.
- In vivo spiking (rat, cat, monkey): MR m = 0.963–0.998, median m = 0.984; autocorrelation times τ ≈ 100–2000 ms.
- Cat: all 50 units conventional 0.271 vs MR 0.984 (illustrated example m = 0.979); single units: median conventional 0.057 vs MR 0.954.
- Cat avalanche-size distributions are not power laws; they are reproduced by the matched reverberating model (m = 0.98), not by AI or near-critical models.
- Disease: Germany norovirus m = 0.98, measles 0.88, MRSA 0; measles across 124 countries m = 0–0.93, decreasing with vaccination (Spearman r = −0.342, p < 10^-4); e.g. Myanmar m = 0.77 (τ = 202 weeks), USA 0.38 (τ = 54 weeks), Ukraine 0.
- Error bars: 1 SD or 16th–84th percentiles.

## Claims about criticality / dynamics and the evidence
- Cortex in vivo is neither asynchronous-irregular (m = 0) nor critical (m = 1) but "reverberating": slightly subcritical, m ≈ 0.98, perturbations persist for a few hundred ms. Evidence: consistent MR estimates across three species, invariance under artificial subsampling, avalanche distributions matched by the m = 0.98 model.
- Finite size unlikely to explain the distance from criticality (cortical areas ≫ 10^4 neurons).
- Authors' caveat: input or refractoriness may cap m, compatible with quasicriticality on a Widom line (Williams-García 2014).

## Limitations and criticisms
- Authors: real cortex is heterogeneous, with nontrivial topology and complex neurons; MR is consistent only when PAR is adequate and the sample is (in expectation) proportional to the whole; conservative exclusion tests discard some recordings.
- Own: the PAR is linear with constant m and h; non-stationary drive (task, stimulation, sleep transitions) produces slow trends that inflate m (this is why the offset test exists). The neural validation is on spikes only; no validation for LFP/EEG, where each "unit" is a spatially averaged field and the proportionality assumption is not obviously met. Fit range k_max and bin width strongly affect the estimate but are left to the supplement / toolbox.

## Relevance to this project
- Axis: Avalanches/criticality. Directly concerns `avalanche_criticality/branching_ratio.py`: all three of our σ estimators (`branching_ratio_bins`, `branching_ratio_ancestors`, `branching_ratio_geometric`) are variants of the conventional one-step estimator, which this paper shows is biased towards 0 under subsampling. With ~19 scalp channels (or 5 ICA components) sampling billions of neurons, our σ cannot be read as distance to criticality.
- What to copy: compute r_k = slope(a_{t+k} vs a_t) for the summed event count per bin (or for a continuous signal) over a range of k, fit b·m^k, report m and τ = −Δt/ln m, and run the consistency checks (offset fit, stationarity) as in the `mrestimator` toolbox. Report τ in ms rather than "σ ≈ 1".
- What to check/avoid: (i) IPS and ayahuasca are non-stationary drives: estimate within stationary segments or include an offset term, and flag recordings where the offset model wins; (ii) our events are thresholded field peaks smoothed by volume conduction, so neighbouring channels share events: this violates independent subsampling and can inflate short-lag r_k; (iii) the very short bins we use (4–18 ms) limit how many lags carry signal; check that the fitted range covers several τ.

## Key equations / definitions
- E[A_{t+1} | A_t] = m A_t + h (Eq. 1)
- E[a_t | A_t] = α A_t + β
- r_k = α² Var[A_t]/Var[a_t] · m^k = b·m^k (Eq. 2)
- τ = −Δt / ln m
- Bias of the conventional estimator: m(α² Var[A_t]/Var[a_t] − 1)

## Related papers cited that we should know
- Beggs & Plenz 2003: neuronal avalanches, branching ratio near 1 in slices.
- Haldeman & Beggs 2005: critical branching maximizes metastable states.
- Priesemann et al. 2014: spike avalanches in vivo, driven slightly subcritical.
- Wilting & Priesemann 2019 (Cereb Cortex; arXiv 1804.07864 "ground state"): reverberating model of cortical spike propagation.
- Williams-García et al. 2014: quasicriticality on a Widom line.
- Scheffer et al. 2012: anticipating critical transitions.
- Farrington et al. 2003: branching processes in epidemic surveillance.
