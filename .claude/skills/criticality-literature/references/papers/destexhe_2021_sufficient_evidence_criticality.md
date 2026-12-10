# Is There Sufficient Evidence for Criticality in Cortical Systems?
- Alain Destexhe, Jonathan D. Touboul, 2021, eNeuro 8(2): ENEURO.0551-20.2021. DOI 10.1523/ENEURO.0551-20.2021, PMID 33811087, PMCID PMC8059881. Not on Drive (read from PubMed Central full text). Preprint: arXiv:2002.08813 (v3 dated Dec 2020), same title/authors.
- Type: model / method (commentary-style "Commentary/Theory" with simulations; critique of Fontenele et al. 2019 PRL)
- Read: full (PMC text, short paper: intro, analysis, Fig. 1 caption, discussion). The arXiv v3 preprint was read indirectly through the Undermind full-text reader, only to compare versions.

## Question
Does the test used by Fontenele et al. (2019, PRL "Criticality between cortical states") – power-law fits of avalanche size and duration plus the crackling-noise scaling relation – actually separate critical from non-critical neural systems? Fontenele et al. found the same "critical" scaling in cultures, slices, anesthetized and awake mammals and ex vivo turtle, and did not include any non-critical control.

## Data and methods
- No new experimental data. Two non-critical spiking models from Touboul & Destexhe (2017):
  1. Brunel (2000) sparse E-I network of LIF neurons, parameters "as in Touboul and Destexhe, 2017, Fig. 7". (The arXiv preprint describes it as the Brunel network in its asynchronous-irregular (AI) regime; the eNeuro text only cites the parameter set.)
  2. Poisson surrogate: independent Poisson neurons with a common rate given by an Ornstein-Uhlenbeck process with randomly chosen coefficients.
- 200 simulations of each model.
- Replication of Fontenele's pipeline: fit avalanche size (tau) and duration (tau_t) distributions with power laws truncated at a cutoff, fitting from the smallest observable avalanche up to the cutoff; validate each fit by AIC difference versus a log-normal fit; vary pairs of cutoffs (size, duration).
- Scaling relation tested: (tau_t - 1)/(tau - 1) = a, where a is the exponent of <S>(T). Consistency assessed with a two-sample t-test (MATLAB ttest2) on n = 14 independent instances (as in Fontenele), thresholds p < 0.01 and p < 0.05.

## Main results
- 100% of the n = 32,000 fitted distributions passed the AIC power-law-vs-lognormal test.
- For both non-critical models there is a connected region of cutoff pairs where the exponents are statistically consistent with the crackling relation; such networks would be labelled "critical" by Fontenele's criterion (Fig. 1 II).
- Fig. 1 III shows duration, size and <S>(T) curves for the models that look like Fontenele's Figs. 1F,G and 2C.
- Clarification of their own 2017 paper: their counterexamples do NOT satisfy the relation in the thermodynamic limit for the TAILS of the distributions; what goes wrong is fitting the BULK up to a small cutoff (Fontenele used cutoffs as low as 15–25 duration bins).

## Claims about criticality and the evidence
- Claim: the methodology "appears insufficient to distinguish critical from non-critical systems"; therefore Fontenele et al. showed consistency with a type of critical system, not that the brain is critical. Evidence: the two negative controls pass all tests.
- Claim: using the crackling relation implicitly assumes neural systems belong to the crackling-noise universality class, which has not been established.
- Claim: the most parsimonious explanation of the ubiquity (cultures to awake animals) is a generic non-critical mechanism; criticality would require fine-tuning or homeostatic self-organization.
- Claim: the fact that cultures and deep anesthesia are "critical" weakens the link between criticality and optimal information processing.
- Constructive request: agree on a precise definition of the type of phase transition and on "rigorous, univocal tests".

## Limitations and criticisms
- Authors: they make no claim about the bulk scaling itself and say their results should not be read as showing that systems satisfying or failing the relation are (non-)critical.
- Own: very short paper; only two control models; the t-test on n = 14 tests absence of a difference (low power can favour "consistency"); no statement on what a better test would be. Fontenele's group published follow-ups (e.g. Carvalho et al. 2021, listed among critical-exponent datasets in Tian et al. 2022; not read here, title/venue to verify) – the debate is not closed. The arXiv/eNeuro wording differs on the Brunel regime (AI vs "parameters of Fig. 7"), so check the figure if the regime matters.

## Relevance to this project
- Axis: Avalanches. Our `avalanche_criticality/power_law.py` computes DCC = |(alpha-1)/(tau-1) - 1/(sigma nu z)| following Maschke et al. 2024 / Ma et al. 2019. This paper is the direct warning that DCC ≈ 0 (or a non-significant t-test) is not proof of criticality, especially when fits are on the bulk with `xmin='min'` and a cutoff – exactly the Fontenele-style fit that yields false positives.
- What to copy: run the SAME pipeline (z-score threshold 1.5/2.0 SD, peak mode, both polarities, max IEI 8 ms, truncated fits, DCC) on non-critical controls: (i) a Poisson/OU-rate surrogate with matched event rate per channel, (ii) phase-randomized or time-shuffled EEG; report DCC distributions for data vs surrogates, and the region of cutoff space where the relation "holds". There is currently no avalanche surrogate in `avalanche_criticality/` (surrogates exist only in `synchrony_criticality/kuramoto.py`).
- Our EEG constraints make this worse: ~19 channels and a 5-IC reconstruction give short, small avalanches, so most of the fit is "bulk" with few decades; volume conduction creates common-drive events, which is the OU-rate surrogate mechanism.
- Interpret PS vs NPS or ayahuasca vs placebo differences in DCC/exponents as differences in event statistics, not as distance to a critical point, unless surrogates separate.

## Key equations / definitions
- Crackling / scaling relation: (tau_t - 1)/(tau - 1) = a, with <S>(T) ~ T^a (a = 1/(sigma nu z)).
- Fontenele test: truncated power-law fit + AIC(PL) < AIC(lognormal) + relation satisfied (t-test).

## Related papers cited that we should know
- Fontenele et al. 2019 PRL – "Criticality between cortical states"; the target of the critique.
- Touboul & Destexhe 2017 Phys Rev E – non-critical models with power laws and shape collapse.
- Touboul & Destexhe 2010 PLoS ONE – thresholded stochastic processes give apparent power laws.
- Schwab, Nemenman & Mehta 2014 PRL – latent variables produce Zipf/criticality signatures.
- Laurence et al. 2014 (cited for high-dimensional data and intermittency; details not read).
- Miller 1957 – intermittent (random typing) processes give power laws.
- Brunel 2000 J Comput Neurosci – SR/SI/AI states of sparse E-I LIF networks.
- Mora & Bialek 2011; Beggs & Plenz 2003; Shew et al. 2009; Shew & Plenz 2013 – pro-criticality background.
