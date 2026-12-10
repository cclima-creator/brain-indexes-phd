# Power-law distributions in empirical data
- Aaron Clauset, Cosma Rohilla Shalizi, M. E. J. Newman, 2009, SIAM Review 51(4):661–703 (the Drive file is the arXiv version 0706.1062v2, 2 Feb 2009). DOI: 10.1137/070710111 (DOI not printed in the arXiv text; taken from the project summary and the repo references)
- Drive: https://drive.google.com/file/d/1ekh6i5ag3ot8LCYWXakcgsQG2fXqTzNB/view
- Type: method (statistics)
- Read: full main text (sections 1–7, tables 6.1–6.3) and appendices A and C; appendices B (MLE derivations) and D (random number generation) skimmed.

## Question
How to decide, with a principled statistical procedure, whether empirical data follow a power law, and how to estimate its parameters (α, x_min).

## Data and methods
- Box 1 recipe: (1) estimate x_min and α; (2) goodness-of-fit p-value; power law plausible if p > 0.1, ruled out if p ≤ 0.1; (3) likelihood-ratio tests against alternatives (exponential, stretched exponential, lognormal, power law with exponential cutoff; Poisson and Yule for discrete data).
- α: MLE. Continuous: α̂ = 1 + n [Σ ln(x_i / x_min)]^(−1) (Hill estimator), SE = (α̂ − 1)/√n. Discrete: maximise L(α) = −n ln ζ(α, x_min) − α Σ ln x_i (Hurwitz zeta), SE from the curvature (eq. 3.6). Approximate discrete estimator α̂ ≈ 1 + n [Σ ln(x_i/(x_min − 1/2))]^(−1), accurate ~1% for x_min ≳ 6. Treating discrete data as continuous is discouraged (needs x_min ≳ 100 for 1% accuracy).
- Least squares on log–log PDF/CDF: biased; R² has little power; regression lines are not normalised distributions (Table 3.1, Appendix A). E.g., synthetic α = 2.5: LS on PDF gives 1.5(1) (discrete).
- x_min: choose the value that minimises the KS distance D = max_{x ≥ x_min} |S(x) − P(x)| between the empirical and fitted CDF. BIC alternative tends to underestimate x_min. Reweighted KS and Kuiper similar; Anderson–Darling too conservative. Uncertainty on x_min and α by non-parametric bootstrap (~1000 replicates).
- Sample size: n ≳ 50 for reliable α; about 1000 tail observations for good x_min estimates (for their deliberately hard test distribution).
- GoF p-value: semiparametric bootstrap — each synthetic data set takes, with probability n_tail/n, a draw from the fitted power law above x_min, otherwise a value resampled from the observed data below x_min; each synthetic set is refitted (x_min and α) and its own KS distance computed; p = fraction of synthetic D larger than the empirical D. Number of replicates ≥ (1/4) ε^(−2): 2500 for ±0.01 accuracy (they used 1000–10000).
- Likelihood ratio: R = Σ [ln p1(x_i) − ln p2(x_i)]; Vuong normalised ratio n^(−1/2) R / σ, two-sided p-value; p < 0.1 means the sign of R is reliable. For nested models (power law vs power law with cutoff), R follows a chi-squared distribution asymptotically (Appendix C.1).
- Application: 24 real data sets (words, proteins, Internet, earthquakes, wars, citations, etc.).

## Main results
- MLE recovers α accurately; LS methods are biased with no warning in their error bars.
- KS x_min performs better than BIC.
- GoF test: for small n (≲100) power law, lognormal and exponential samples all pass (p > 0.1); rejection of non-power-laws needs larger n, which grows with x_min.
- LR test with p-value: misclassification only a few per thousand when the p-value is used, versus large error rates using the sign of R alone.
- Real data: 17 of 24 data sets consistent with a power law (p > 0.1); 7 ruled out (HTTP sizes, earthquakes, web links, fires, wealth, web hits, metabolic network). Only word frequencies earn "good" support; lognormal is ruled out only for HTTP; power law with cutoff clearly favoured for about a dozen sets (fires, flares, quakes, web hits, web links, calls, Internet, email, species).

## Claims about criticality / dynamics and the evidence
- No claim about criticality. Central message: straight lines on log–log plots are necessary but not sufficient; a high GoF p-value does not prove a power law; lognormal and power law are practically indistinguishable without very large data; mechanistic arguments are needed to choose among plausible heavy tails.

## Limitations and criticisms
- Authors: KS insensitive at the extremes of the range; results depend on the choice of distance; tests cannot cover every alternative; the "1000 tail points" rule depends on the shape below x_min.
- Own: the framework assumes i.i.d. observations. Avalanche sizes are temporally correlated (Lombardi et al. 2021 show LRTC in avalanche size sequences), so bootstrap and Vuong p-values are anti-conservative. Upper cutoffs (finite size: number of channels) are not part of the basic recipe; for avalanches a doubly truncated fit [x_min, x_max] is often needed (later work: Marshall et al. 2016 NCC toolbox; Alstott et al. 2014 powerlaw package). The nested LR test with a parameter on the boundary (λ = 0) strictly follows a chi-bar-squared mixture, not a plain chi-squared — a technical point not discussed in the paper.

## Relevance to this project
- Axis: Avalanches. `avalanche_criticality/power_law.py` implements this paper.
- Matches: discrete MLE with Hurwitz zeta (`mle_alpha`), KS distance (`ks_distance`), KS-based x_min (`find_xmin`), semiparametric bootstrap with refitting (`gof_pvalue`), Vuong normalised ratio (`_vuong`, `compare_distributions` via the powerlaw package), chi-squared test for the nested truncated model, plausibility threshold 0.1 (`P_PLAUSIBLE`).
- Differences to note in methods:
  1. Default main fit uses x_min = data minimum (`xmin="min"`, as edgeofpy/Maschke 2024), which Clauset explicitly warns biases α when the low range is not power law; the KS fit is kept only as diagnostic (`clauset_*`). Report both, and justify the choice (documented in the module header).
  2. `gof_pvalue` default n_boot = 200 → p precision ~±0.035; Clauset recommends ~2500 for ±0.01. Fine for exploration, increase for final statistics, especially near p = 0.1.
  3. `min_tail = 30` is below Clauset's guidance (n ≳ 50 for α, ~1000 tail points for x_min).
  4. Boundary: code says plausible if p ≥ 0.1; Clauset rules out at p ≤ 0.1 (only matters at equality).
  5. `best_distribution` uses p < 0.05 for the LR sign; Clauset uses p < 0.1 as the significance of the sign. Either is defensible; state it.
  6. `loglog_gof` (MSE, reduced chi² on log-binned PDF) is a descriptive add-on; Appendix A explains why R²-type measures have little power — do not use them as evidence for a power law.
- EEG constraints: with ~19 channels the size range is about one decade before the finite-size cutoff; Clauset shows that over such ranges lognormal and power law cannot be separated. Expect "plausible but not distinguishable" outcomes and interpret group differences in exponents cautiously. Correlated avalanche sequences violate i.i.d.; consider block bootstrap or thinning as a sensitivity check.

## Key equations / definitions
- Continuous: p(x) = ((α − 1)/x_min)(x/x_min)^(−α); discrete: p(x) = x^(−α)/ζ(α, x_min).
- α̂ = 1 + n [Σ ln(x_i/x_min)]^(−1); σ_α = (α̂ − 1)/√n.
- D = max_{x ≥ x_min} |S(x) − P(x)|; weighted D* = max |S − P| / sqrt(P(1 − P)).
- Number of bootstrap replicates ≥ (1/4) ε^(−2).
- R = Σ [ℓ1_i − ℓ2_i]; Vuong statistic n^(−1/2) R/σ, p = erfc(|R|/(σ sqrt(2n))).

## Related papers cited that we should know
- Hill 1975 — Hill estimator (= continuous MLE).
- Vuong 1989 — likelihood-ratio test for non-nested models.
- Handcock & Jones 2004 — BIC-type x_min estimation.
- Malevergne, Pisarenko, Sornette 2005 — power law vs stretched exponential indistinguishability.
- Newman 2005 — review of power laws and Zipf's law.
- Mitzenmacher 2004 — generative models for power laws and lognormals.
