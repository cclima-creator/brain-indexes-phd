# Riassunto Tecnico Metodologia per le Power-Law Distributions (project summary of Clauset et al. 2009)
- Not a paper: a two-page Italian summary of Clauset, Shalizi & Newman (2009) SIAM Rev 51(4):661–703, DOI 10.1137/070710111, labelled "Riassunto generato per uso accademico — PhD Neuroscience". Probably written by (or for) the project author. Full note on the original paper: `clauset_2009_power_law_distributions.md`.
- Drive: https://drive.google.com/file/d/1IQ2ht3r-l1SU7NoF30KI5Ny2uhtrIPq-/view
- Type: summary (secondary source)
- Read: full (short document; the numbering jumps from 2.1 to "3." in the middle of section 2, so part of the text — the MLE section and the start of the bootstrap description — seems to be missing from the file).

## Question
Practical checklist for fitting power laws.

## Data and methods
Lists: KS-based x_min (BIC discouraged), "~1000 observations in the tail", Monte Carlo p-value from synthetic replicates refitted, threshold p > 0.1, likelihood ratio vs lognormal / exponential / stretched exponential / power law with cutoff, Vuong p-value, MLE never OLS on log–log.

## Main results
Checklist: KS for x_min; MLE for α; Monte Carlo p > 0.1; LR test against alternatives.

## Claims about criticality / dynamics and the evidence
None.

## Limitations and criticisms (checked against the original paper)
- Error: it states that the power law is compatible "for about half" of the 24 data sets. The paper reports 17 of 24 consistent (p > 0.1) and 7 ruled out.
- Imprecise: "p < 0.1 → incompatible"; the paper rules out at p ≤ 0.1.
- It lists city sizes and email address books among data sets where the power law is "rejected" in favour of lognormal / stretched exponential. In the paper cities (p = 0.76) and email (p = 0.16) are plausible power laws; cities have "moderate" support and email is "with cut-off". The data sets actually ruled out are HTTP, earthquakes, web links, fires, wealth, web hits and metabolic network.
- "~1000 tail observations" is presented as a general rule; in the paper it refers to reliable x_min estimation for a deliberately difficult test distribution, while n ≳ 50 is the rule of thumb for α.
- Missing: the semiparametric construction of synthetic data (below x_min resampled from data), the number of replicates (≥ ε^(−2)/4, ~2500), the nested-model chi-squared LR test for the cutoff, the discrete MLE with Hurwitz zeta, the warning that a high p-value with small n is weak evidence, and the i.i.d. assumption.

## Relevance to this project
Use the original paper, not this summary, when writing methods. Correct the three errors above if the summary is reused in the thesis.

## Key equations / definitions
D = max_{x ≥ x_min} |S(x) − P(x)|; LR = Σ ln[p1(x_i)/p2(x_i)].

## Related papers cited that we should know
Only Clauset et al. 2009.
