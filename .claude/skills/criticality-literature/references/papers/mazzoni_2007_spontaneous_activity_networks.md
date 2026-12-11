# On the Dynamics of the Spontaneous Activity in Neuronal Networks
- Alberto Mazzoni, Frédéric D. Broccard, Elizabeth Garcia-Perez, Paolo Bonifazi, Maria Elisabetta Ruaro, Vincent Torre, 2007, PLoS ONE 2(5):e439. DOI: 10.1371/journal.pone.0000439
- Source: open-access PDF via Undermind (cite key Maz07)
- Type: empirical (in vitro / ex vivo)
- Read: full (12 pages) via Undermind full-text reader
- Reading list: Wilting & Priesemann 2019, ref #51

## Question
What statistical properties characterize spontaneous bursting in leech ganglia and dissociated hippocampal cultures, and how do NMDA and GABA_A blockers change them?

## Data and methods
- Leech ganglia (15 preparations, 15-25 motoneurons from 6-8 roots) and rat hippocampal cultures (10 preparations, 22-35 DIV, 60-electrode MEA, up to 300 sorted units); 30 min-2 h; 10 or 25 kHz. Spike-detection thresholds not reported.
- Bins 20-1000 ms (500 ms main); PSD with 10-ms bins (Welch). Three burst definitions (biexponential-ISI bins with > 2 spikes; consecutive spikes closer than mean network ISI; bins above mean rate), bursts > 3 spikes. No avalanche analysis.
- Spike-count distributions: Poisson vs lognormal (χ²). Burst-size/duration slopes (fit method not detailed).
- Drugs: APV 20 µM (NMDA), PTX 10 µM (leech) / bicuculline 10 µM (cultures).

## Main results
- Spike counts Poisson at 20 ms, lognormal at 500 ms. Network correlation grows with bin: leech < 0.05 → 0.14 ± 0.04; culture 0.21 → 0.49.
- Network PSD ~1/f between 0.1 and 1 Hz (slopes 0.97 ± 0.3 leech, 1.15 ± 0.2 culture), flat above 2 Hz.
- Burst sizes ~ −1.55 to −1.65, durations ~ −2.1 to −2.2, consistent across definitions and preparations (2-3 decades).
- APV: lower correlation, flatter PSD, loss of power laws. GABA_A block: higher correlation (culture 0.70 ± 0.10), large-burst peak (supercritical-like bump).

## Claims about criticality / dynamics and the evidence behind them
Statistics resemble SOC (1/f, power-law bursts, long correlations), and drug effects resemble changing interaction strength in SOC models. Offered as analogy; no branching ratio or formal fit.

## Limitations and criticisms
- Authors: no standard burst definition.
- Own: least-squares slopes without goodness-of-fit or alternatives; small n per drug; subsampled populations without correction. Still useful as an early pharmacological manipulation showing sub/supercritical-like deformations.

## Relevance to this project
- Pattern to expect: reduced excitation → distributions lose heavy tail (subcritical); disinhibition → bump at large sizes (supercritical-like). Relevant for interpreting photosensitive vs non-photosensitive avalanche distributions (a large-size bump would be the PPR signature) — but our fits must use MLE + LR tests (`power_law.py`), not LS slopes.

## Key equations / definitions
- Biexponential ISI: P(t) = C1 e^{−t/t_long} + C2 e^{−t/t_short}.
- Network correlation = mean pairwise Pearson correlation of binned spike counts.

## Related papers cited that we should know
- Segev et al. 2002 — long-term behaviour of cultured networks.
- Beggs & Plenz 2003, 2004.
- Bédard, Kröger & Destexhe 2006 — 1/f not necessarily SOC (note bedard_2006).
