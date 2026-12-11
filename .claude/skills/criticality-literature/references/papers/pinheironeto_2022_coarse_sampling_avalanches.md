# Sampling effects and measurement overlap can bias the inference of neuronal avalanches
- Joao Pinheiro Neto, F. Paul Spitzner, Viola Priesemann, 2022, PLoS Comput Biol 18(11):e1010678. DOI: 10.1371/journal.pcbi.1010678
- Source: open-access PDF via Undermind (cite key Pin19; earlier arXiv version 2019 — cited "in preparation" in Wilting & Priesemann 2019)
- Type: model / method critique
- Read: full main text (21 pages) via Undermind full-text reader; S1 Text not available
- Reading list: Wilting & Priesemann 2019, ref #63 (published version found)

## Question
How do coarse sampling (LFP-like signals with overlapping fields), thresholding and time binning affect avalanche-based inference of criticality, compared with spike sampling?

## Data and methods
- Model: 2D branching network, 160,000 binary neurons, δt = 2 ms, 10⁶ steps, 50 networks per condition; rate fixed at 1 Hz. m = 0, 0.9, 0.98, 0.999 (Poisson, subcritical, reverberating, critical) with drive h = 2·10⁻³, 2·10⁻⁴, 4·10⁻⁵, 2·10⁻⁶. Neurons 50 µm apart, 100/mm², L = 4 cm, K = 1000 outgoing links within 1.78 mm, weight decay length 300 µm.
- Sampling: 8 × 8 array (64 electrodes), spacing d_E = 50-500 µm. Spike sampling = closest neuron; coarse sampling V_k = Σ_i s_i/d_ik^γ (γ = 1 default).
- Coarse events: filter 0.1-200 Hz, threshold 3 SD above mean per electrode, largest peak per excursion.
- Avalanches: bins Δt = 2-16 ms; size = events; m̂_av = mean ratio of events in successive bins.
- Published data replotted: human LFP, culture LFP, monkey spikes, culture spikes.

## Main results
- Coarse sampling (d_E = 400 µm, Δt = 8 ms): subcritical (m = 0.9), reverberating (0.98) and critical (0.999) networks all give power-law-like sizes with α ≈ 1.5; only Poisson differs. Under spike sampling the three are distinguishable and only m = 0.999 looks critical.
- Coarse sampling produces inter-electrode correlations even for Poisson activity.
- Sharp cutoff at S = N_E = 64. Electrode spacing changes the apparent regime: d_E = 100 µm → supercritical-looking bump; 500 µm → subcritical decay; 250 µm "sweet spot" → critical-looking (bin-dependent). m̂_av ≈ 1 obtained at (250 µm, 4 ms) and (400 µm, 8 ms) irrespective of true m.
- Exponent vs bin α ∼ Δt^−β: β = 0.141 (critical), 0.156 (reverberating), 0.231 (subcritical); culture LFP data 0.16 ± 0.01 — LFP data are reproduced by several non-critical states.

## Claims about criticality / dynamics and the evidence behind them
Avalanches from coarse, overlapping signals (LFP, ECoG, a fortiori EEG) cannot discriminate critical from reverberating or subcritical dynamics; power laws there indicate spatiotemporal correlations, not criticality. Spike-based avalanches and subsampling-invariant estimators of m are more informative.

## Limitations and criticisms
- Authors: crude positive-only coarse signal, no morphology/filtering; real overlap unknown; robustness checks in supplement.
- Own: strongest direct argument against interpreting scalp-EEG avalanche power laws or σ ≈ 1 as criticality. EEG overlap (volume conduction over cm) is far larger than in this model.

## Relevance to this project
- Central for the Avalanche axis. Consequences for `avalanche_criticality/` and `branching_ratio.py`:
  1. Our σ is m̂_av on coarse, overlapping, thresholded data: it can equal 1 for any true m; choosing Δt to make σ ≈ 1 (as in many EEG papers) is circular.
  2. Report results over thresholds and bins; report α(Δt) and β; compare PS vs NPS / aya vs placebo under identical settings only (relative, not absolute claims).
  3. Fewer, more independent signals (our 5 ICs) reduce overlap but also cap avalanche size at 5.
  4. Prefer MR estimation (Wilting & Priesemann 2018) on continuous activity proxies and report τ; note the paper does not validate MR on LFP/EEG either.

## Key equations / definitions
- τ = −δt/ln m; rate r = h/[δt(1 − m)].
- V_k(t) = Σ_i s_i(t)/d_ik^γ.
- m̂_av = ⟨N_{t+1}/N_t⟩ within avalanches (biased).

## Related papers cited that we should know
- Wilting & Priesemann 2018 — MR estimator (reading list #92).
- Priesemann et al. 2014 — slightly subcritical in vivo (#69).
- Font-Clos et al. 2015 — the perils of thresholding.
- Lindén et al. 2011 — spatial reach of LFP.
- Yu et al. 2014 — avalanche cutoffs.
