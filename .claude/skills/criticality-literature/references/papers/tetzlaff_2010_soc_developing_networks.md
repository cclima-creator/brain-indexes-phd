# Self-organized criticality in developing neuronal networks
- Christian Tetzlaff, Samora Okujeni, Ulrich Egert, Florentin Wörgötter, Markus Butz, 2010, PLoS Computational Biology 6(12):e1001013. DOI 10.1371/journal.pcbi.1001013. Not on Drive (Undermind, cite key Tet10).
- Type: empirical (cultures) + model
- Read: full
- Reading-list entry #85.

## Question
How do avalanche dynamics change during development of dissociated cortical cultures, and can activity-dependent structural plasticity (neurite growth/retraction for firing-rate homeostasis) self-organize the network to criticality?

## Data and methods
- Neonatal Wistar rat cortical neurons, 500,000 cells/cm² on 59-electrode TiN MEAs; 40 cultures (22 control, 18 chronic PKC inhibition), 20 analysed (12 + 8) after selection (≥ 50 active electrodes; electrodes > 2 SD above mean activity excluded). Recorded 13–95 DIV, 1 h each.
- Spikes: high-pass 200 Hz, threshold 3 SD.
- Avalanche ends after one silent bin; bin = mean system ISI, with a cap from the cross-correlation (99% of integration area); bins 1.1 ± 1.3 to 2.4 ± 1.8 ms.
- D_p = mean deviation of the distribution from a log–log linear power-law fit (Eq. 11); heuristic classes: D_p < −0.195 subcritical, |D_p| < 0.195 critical, > 0.195 supercritical. Extra checks: electrode subsets, bin widths, inter-avalanche intervals, Fano factor.
- Model: 2D network; calcium-based homeostasis drives dendritic acceptance and axonal supply (Eqs. 14–18); target c_target = 0.05, β = 0.5, τ_C = 10, growth rates γ_axo = 0.01, γ_den = 0.02; 20% of neurons switched to inhibitory in phase II.

## Main results
- Developmental sequence: initial (19 ± 3 DIV, D_p −0.28 ± 0.06, 1,331 AP/min) → supercritical (22 ± 1, 1.42 ± 0.78, 5,879) → subcritical (36 ± 8, −0.91 ± 0.47, 1,778) → critical (58 ± 20, −0.06 ± 0.17, 749). Significant transitions (ANOVA) except initial vs critical D_p.
- Exponents (cultures / model): initial −1.8 / −2.6; supercritical −2.5 / −3.3; subcritical −1.7 / −1.2; critical −1.9 ± 0.3 / −1.5 ± 0.07.
- Fano-factor exponent in critical state 0.78 ± 0.03 (cultures), 0.76 ± 0.03 (model).
- Model: steady rate R* = c_target/(β τ_C) ≈ 0.01 (simulated 0.011). No inhibition → slightly supercritical; 20% inhibition with |w_I| = w_E → critical (D_p ≈ −0.07); stronger inhibition → subcritical; mean rate unchanged across these. Sudden inhibition changes alter criticality and connectivity permanently while activity recovers.

## Claims about criticality / dynamics and the evidence
- Homeostatic structural plasticity can self-organize networks to criticality; the subcritical intermediate stage reflects strong early inhibition with delayed pruning (prediction). Criticality depends on connectivity/inhibition, not on mean rate.

## Limitations and criticisms
- Authors: D_p thresholds heuristic; power-law shape alone insufficient; abstract neurite model; inhibitory maturation not modelled explicitly; cultures ≠ in vivo; half the cultures excluded; exponent sensitivity to bins.
- Own: log–log regression (not MLE) and a deviation index rather than likelihood tests; spike-sorting/threshold-driven.

## Relevance to this project
- Axis: Avalanches; E/I link. Shows that the same mean rate can coexist with sub-, critical or supercritical avalanches depending on inhibition: rate-matched comparisons are not enough. For photosensitive epilepsy (reduced inhibition hypothesis), the model predicts a shift toward supercritical avalanches with a large-size bump at similar mean rates. A D_p-like signed deviation index (bump vs deficit of large avalanches) is a practical summary for few-channel EEG, but must be computed with proper fits.

## Key equations / definitions
- R* = c_target / (β τ_C)
- D_p: mean signed deviation of observed distribution from power-law fit; |D_p| < 0.195 "critical" (heuristic)

## Related papers cited that we should know
- Beggs & Plenz 2003, 2004.
- Levina, Herrmann & Geisel 2007: dynamical synapses cause SOC.
- Stewart & Plenz 2008: homeostasis of avalanches in development.
- Pasquale et al. 2008: avalanches in dissociated cultures.
- Van Ooyen & Van Pelt 1994: activity-dependent outgrowth and overshoot.
- Turrigiano & Nelson 2004: homeostatic plasticity.
- Abbott & Rohrkemper 2007: growth model builds critical networks.
