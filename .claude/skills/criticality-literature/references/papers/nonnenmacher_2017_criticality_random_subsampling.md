# Signatures of criticality arise from random subsampling in simple population models
- Marcel Nonnenmacher, Christian Behrens, Philipp Berens, Matthias Bethge, Jakob H. Macke, 2017, PLoS Comput Biol 13(10):e1005718. DOI: 10.1371/journal.pcbi.1005718
- Source: open-access PDF via Undermind (cite key Non16)
- Type: model / critique (null model)
- Read: full main text (23 pages) via Undermind full-text reader; S1 supplement not available
- Reading list: Wilting & Priesemann 2019, ref #58

## Question
Do thermodynamic signatures of criticality (diverging specific heat with a peak near T = 1) indicate a tuned network, or do they follow trivially from firing rates, correlations and random subsampling?

## Data and methods
- Simulated retina: 316 ganglion cells (mouse-retina positions), difference-of-Gaussian receptive fields, correlated Gaussian noise (length 30 µm), threshold → binary spikes in 20-ms bins; no lateral connections. Stimuli: natural images, full-field flicker, checkerboard.
- K-pairwise maximum-entropy models fitted to random subsamples n = 20-120 (10 per size); specific heat from temperature perturbation P_T ∝ P^{1/T}, 31 temperatures 0.8-2 (Gibbs sampling).
- Analytic flat models: beta-binomial (shared latent firing probability) fitted to RGC (α = 0.38, β = 12.35: 1.5 Hz, mean correlation ρ = 0.073).

## Main results
- Specific heat grows ~linearly with n and its peak moves towards T = 1 — in a model with no criticality.
- Growth rate increases with mean correlation: checkerboard ρ = 0.033 → 0.0029; natural images 0.075 → 0.0046; flicker 0.341 → 0.0104 (n = 100).
- Uniform random subsampling keeps mean correlation constant with n, which suffices for divergence. Spatially structured sampling (neighbours) can lower mean correlation and stop the growth.
- Peak above T = 1 for rates < 4.16 Hz at zero correlation (20-ms bins).

## Claims about criticality / dynamics and the evidence behind them
Thermodynamic criticality signatures are expected for any population with non-vanishing average correlations analysed by random subsampling; they are not evidence of tuning or of functional optimality. The authors stress the result does not concern avalanche criticality.

## Limitations and criticisms
- Authors: phenomenological retina model; flat-model approximations; conclusions limited to thermodynamic tests; recommend ground-truth null models.
- Own: strong critique of the Tkačik/Mora line (reading list #55, #86, #87); complements the avalanche-side critiques (Touboul & Destexhe; Priesemann & Shriki 2018).

## Relevance to this project
- Not about avalanches, but its message generalizes: every criticality index must be checked against a non-critical model with matched rates and correlations. For our EEG, the matched null is a correlated Gaussian/ OU process with the same spectra and cross-channel correlations (volume conduction gives strong, distance-dependent correlations).

## Key equations / definitions
- P_T(x) ∝ P(x)^{1/T}; c(T) = Var[log P_T(X)]/n.
- Var(K) = Σ Var(x_i) + Σ_{i≠j} Cov(x_i, x_j): constant mean covariance ⇒ linear growth of c with n.

## Related papers cited that we should know
- Tkačik et al. 2015 — thermodynamic signatures in retina.
- Mora, Deny & Marre 2015 — dynamical criticality in retina.
- Macke, Opper & Bethge 2011 — common input explains higher-order correlations.
- Aitchison, Corradi & Latham 2016 — Zipf from latent variables.
