# Long-Range Temporal Correlations and Scaling Behavior in Human Brain Oscillations
- Klaus Linkenkaer-Hansen, Vadim V. Nikouline, J. Matias Palva, Risto J. Ilmoniemi, 2001, J Neurosci 21(4):1370-1377. DOI: 10.1523/JNEUROSCI.21-04-01370.2001
- Source: open-access PDF via Undermind (cite key Lin01)
- Type: empirical (MEG + EEG)
- Read: full (8 pages) via Undermind full-text reader
- Reading list: Wilting & Priesemann 2019, ref #47

## Question
Do amplitude fluctuations of spontaneous alpha, mu and beta oscillations show long-range temporal correlations (LRTC) and power-law scaling, consistent with critical dynamics?

## Data and methods
- 10 healthy adults (20-30 y), simultaneous MEG (122 planar gradiometers) and EEG (64 channels), two 20-min rest sessions (eyes open, eyes closed); 300 Hz, 0.3-90 Hz.
- Channels: 4 largest-alpha occipito-parietal channels; 4 largest-mu right somatosensory channels (9/10 subjects); beta peak.
- Envelope: Morlet wavelet (m = 6) at individual peak frequency; at 10 Hz time width ~262 ms, band ~8.3-11.7 Hz.
- DFA on envelope (windows with 50% overlap), fit ~5-300 s for alpha (lower limit set by wavelet integration); envelope power spectrum fit 0.005-0.5 Hz; autocorrelation power-law fit over ~2 decades.
- Controls: empty-room MEG recording; phase-randomized EEG surrogates. t-tests, Spearman.

## Main results
- Alpha DFA: MEG 0.71 ± 0.06 (closed), 0.71 ± 0.05 (open); EEG 0.68 ± 0.07, 0.70 ± 0.04 — scaling in 10/10 subjects from ~5 s to ≥ 300 s. Mu 0.73 ± 0.09, beta 0.68 ± 0.07 (p < 0.005).
- Envelope spectra P(f) ∝ f^−β with β ≈ 0.36-0.52; ACF ∝ t^−γ, γ ≈ 0.5-0.8, correlations beyond 100 s. Empty room and surrogates white (β ≈ 0.03-0.05).
- Alpha amplitude doubled with eyes closed (ratio ~1.8-2.0) while DFA ratio ≈ 1.0: LRTC independent of amplitude.
- Consistency check α = (1+β)/2 = (2−γ)/2 satisfied.

## Claims about criticality / dynamics and the evidence behind them
Proposes SOC as the unifying explanation of LRTC and power-law scaling. Evidence is only the scale-free temporal structure and its robustness; criticality is not tested directly.

## Limitations and criticisms
- Authors: > 300 s needs longer recordings; spatial correlations need invasive data.
- Own: LRTC are compatible with many non-critical mechanisms (slow modulations, latent inputs, mixtures of timescales). DFA from 5 s upward on a 20-min recording is fine, but sensor-level channels mix sources. Later work (Poil 2012) links LRTC to avalanche criticality only in a model.

## Relevance to this project
- Reference method for the Synchrony/LRTC axis: DFA on band envelopes. Our `edge_of_chaos/chaos_indexes.compute_dfa` fits 1-10 s on shorter recordings; Linkenkaer-Hansen used ≥ 5 s as lower limit with wavelet envelopes, Meisel 2017 used 2-16 s with a filter-noise check. Our lower bound (1 s) must stay above the filter's correlation time; validate with filtered white noise (expected α = 0.5).
- Independence of DFA from amplitude is a useful sanity check for ayahuasca (alpha suppression) and IPS (driven alpha): changes in power alone should not change α.
- Concatenated epochs (CONCATENATE_EPOCHS) break long-scale DFA; only contiguous data allow fits to tens of seconds.

## Key equations / definitions
- F(τ) ∝ τ^α; α = 0.5 uncorrelated, 0.5 < α < 1 LRTC.
- α = (1+β)/2 = (2−γ)/2 for genuine long-range correlated processes.

## Related papers cited that we should know
- Bak, Tang & Wiesenfeld 1987 — SOC.
- Peng et al. 1995 — DFA.
- Rangarajan & Ding 2000 — relations between scaling exponents.
- Torrence & Compo 1998 — wavelet analysis.
