# Subsampling scaling
- Anna Levina, Viola Priesemann, 2017, Nature Communications 8:15140. DOI: 10.1038/ncomms15140
- Source: open-access PDF via Undermind (cite key Lev17)
- Type: method + model + empirical (cultures)
- Read: full main text and Methods via Undermind full-text reader; Supplementary Information not available
- Reading list: Wilting & Priesemann 2019, ref #46

## Question
Can distributions of avalanche sizes measured from a small fraction of units be corrected for subsampling, and can the way they change with the sampling fraction distinguish critical from subcritical dynamics?

## Data and methods
- Cultures: dissociated E18 rat cortex, ~50,000 neurons, MEA with 59 electrodes (8 × 8, 200 µm spacing), 58 multi-units, ≥ 30 min, 10 recordings per day of development. Spike detection: threshold 4.5 × RMS noise, no sorting. Avalanches: summed activity in 1-ms bins, separated by empty bins; distributions invariant for bins 0.25-8 ms.
- Further subsampling of recorded units to several fractions.
- Models: branching model (σ = p_act·k; critical σ = 1, subcritical σ = 0.9; M = 2¹⁴; fully connected and k = 4); BTW sandpile with open/periodic boundaries (critical p_dis = 10⁻⁵, subcritical 0.1).

## Main results
- Critical models: distributions at different sampling fractions p collapse under p-scaling P(s) ≈ p·P_sub(p·s) (BM exponent ≈ 1.5, small BTW ≈ 1.1). Subcritical models do NOT collapse: the exponential and power-law parts need incompatible scalings.
- Cultures: day-6 recording did not collapse; day-14 and day-21 did (53,803; 307,908; 251,156 avalanches) — interpreted as approach to criticality with maturation. Estimated sampling fraction p ≈ 10⁻³; full network predicted to show avalanches over ~6 decades vs ~3 observed.
- Rare bumps at very large sizes (~2 in 10⁴ avalanches) attributed to finite size, not supercriticality.

## Claims about criticality / dynamics and the evidence behind them
Collapse under subsampling scaling is a test of criticality that does not require sampling the full system; failure to collapse indicates subcritical dynamics. Evidence: analytics (binomial thinning) + models + cultures.

## Limitations and criticisms
- Authors: assumes random (binomial-like) sampling; local, window-like sampling (as with electrodes) deviates; needs unambiguous avalanche extraction, i.e. separation of timescales and an adequate bin; other distribution classes need care; numerical collapse optimization on noisy data should not replace analytics.
- Own: separation of timescales does not hold in vivo (Priesemann 2014), so the test is cleanest in vitro. Collapse is a visual/numerical criterion without a formal statistic.

## Relevance to this project
- Directly applicable idea for the Avalanche axis: compute avalanche-size distributions on subsets of channels/ICs (e.g., 5, 10, 15, 19 channels) and test p-scaling collapse. A failure to collapse argues against criticality more robustly than an exponent value.
- Caveat for EEG: channels are not independent random samples of neurons — each sees a spatially weighted average (coarse sampling, see Pinheiro Neto 2022) and volume conduction makes channels overlap; binomial thinning assumptions are violated. Our 5-IC reconstruction further reduces effective sampling. Treat collapse tests as exploratory.
- Bin invariance (0.25-8 ms in cultures) is a check of timescale separation; our EEG results depend on bin → no timescale separation, as expected in vivo.

## Key equations / definitions
- Binomial thinning: P_sub(s) = Σ_k P(s+k) C(s+k, s) p^s (1−p)^k.
- Power-law tail scaling: P(s) = p^a P_sub(p^b s), a − bγ = 1 − γ; critical with cutoff: P(s) ≈ p P_sub(p s).
- Combined finite-size and subsampling scaling: N M^{β−1} P_sub(s N M^{ν−1}; M, N) = g(s).

## Related papers cited that we should know
- Priesemann et al. 2009 — subsampling effects in avalanche distributions (reading list #66).
- Ribeiro et al. 2014 — undersampled critical branching fails to reproduce spike avalanches (#72).
- Priesemann et al. 2014 — driven slightly subcritical state (#69).
- Stumpf, Wiuf & May 2005 — subnets of scale-free networks are not scale-free.
- Wagenaar, Pine & Potter 2006 — bursting repertoire in developing cultures.
