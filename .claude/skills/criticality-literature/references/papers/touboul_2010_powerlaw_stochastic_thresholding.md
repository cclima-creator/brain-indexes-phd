# Can Power-Law Scaling and Neuronal Avalanches Arise from Stochastic Dynamics?
- Jonathan Touboul, Alain Destexhe, 2010, PLoS ONE 5(2): e8982. DOI 10.1371/journal.pone.0008982, PMID 20161798, PMCID PMC2820096. Not on Drive (PMC full text).
- Type: empirical + model + method
- Read: full text of all sections and tables. Equations and some simulation parameters were images not included in the PMC text (Eqs. 1–14, MLE formulas, parameter values in Figs. 8–9 captions), so those values are missing here.

## Question
Are power laws of LFP-peak avalanches (as reported in awake monkey by Petermann et al. 2009) evidence of SOC, or can they arise from thresholding a stochastic signal? Reconcile with Bédard et al. 2006, who found no avalanche criticality in units from the same cat data.

## Data and methods
- Data: awake cat (quiet wakefulness, eyes open), parietal cortex area 5–7, linear array of 8 bipolar tungsten electrodes, simultaneous LFP and multi-unit activity (data from Destexhe et al. 1999). Internal sampling 11.8 kHz; LFP digitized at 250 Hz (low-pass 100 Hz); units at 10 kHz (300 Hz – 5 kHz), spike sorting with DataWave.
- Peak detection: LFP mean-subtracted and divided by SD; high-pass filtered above 15 Hz only for detection; fixed adjustable threshold (exact "low" and "high" values not given in the text); peak = extremum of the supra-threshold excursion, repositioned in the unfiltered signal. Negative peaks (nLFP) and positive peaks (pLFP).
- Check of physiological meaning: wave-triggered average (WTA) of unit firing around peaks.
- Avalanches: raster of nLFPs binned with Δt = 4–16 ms; avalanche = cluster of active bins across electrodes between silent bins; size = sum of peak amplitudes (also number of peaks, similar results).
- Surrogate: shuffled nLFP times (uniform random times), amplitude distribution kept.
- Stochastic models (non-critical): Poisson shot noise (exponential events convolved with Poisson input) and its diffusion limit, the Ornstein–Uhlenbeck process; peak/excursion amplitude distributions computed analytically (shot noise: integral form; OU: first-hitting-time laws via Volterra equation).
- Positive control: Levina et al. SOC network (perfect integrate-and-fire neurons with depressing synapses), data provided by A. Levina.
- Statistics: MLE for power law and exponential, xmin by minimizing KS distance (Clauset et al. 2009), Monte Carlo goodness-of-fit p-value, log-likelihood ratio (Vuong-type significance) with common xmin (mean of the two xmins).

## Main results
- nLFPs are associated with increased unit firing (WTA), more at high threshold; pLFPs are not.
- Graphically, high threshold gives apparent power law, low threshold gives exponential (Fig. 3). Statistically (Table 1, size = summed amplitudes), the LLR always favours the exponential: e.g. Neg-High PL exponent 2.01 but KS p = 0, LLR = −133, p = 0.0; Neg-Low PL exponent 5.32 explaining only 4% of data; exponential parameter stable across thresholds (0.13–0.18).
- Size = number of peaks (Table 2): both exponential and PL fit (PL exponents 1.20–1.74, PL KS p 0.60–0.97), LLR favours exponential but not significantly (p = 1.0) – ambiguous.
- pLFP avalanches (unrelated to firing) and shuffled nLFP times show the same apparent scaling and threshold dependence.
- Single-channel peak distributions (Table 3): exponential better (LLR significant for Neg-Low, Neg-High, Pos-Low).
- Thresholded shot noise and OU: both exponential and power law fit the peak distributions in log plots (Table 4: OU excursion exponential KS p = 1.00 vs PL p = 0.92 with unrealistic PL exponent ≈ 48).
- SOC network: PL clearly better (exponent 1.44, KS p = 0.85, LLR = 1645, p = 0.0), also with a subsample of avalanches equal in number to the experimental one. So the test can detect a real power law at their sample size.

## Claims about criticality and the evidence
- Power-law scaling of LFP-peak avalanches in log–log plots is not proof of SOC; it can be a generic property of thresholded stochastic processes (evidence: pLFP, shuffled surrogate, shot-noise/OU analytics).
- In awake cat, LFP-peak power laws are not tied to neuronal activity but to the thresholding procedure; unit avalanches in the same data are exponential (Bédard 2006).
- Authors' caveat: differences with Petermann 2009 could come from species, area or cortical layer.

## Limitations and criticisms
- Only 8 electrodes, one cat recording set: strong subsampling, which pro-criticality authors (Priesemann et al. 2009; Hengen & Shew 2025) argue biases toward exponential shapes. Dehghani et al. 2012 addressed this with 96-electrode arrays.
- "Low" and "high" thresholds not numerically stated; Δt range given but results per Δt not tabulated.
- Exponential-vs-PL is a narrow model set (no lognormal, no truncated PL).
- Hengen & Shew (2025) classify this as an early negative report explained by small ΔT; note, however, that this paper's argument is about thresholding and surrogates, not only bin size.

## Relevance to this project
- Axis: Avalanches. Our `avalanche_criticality/binarization.py` does exactly what is criticized: z-score per channel, fixed SD threshold (1.5 SD PS, 2.0 SD NPS), peak of each excursion, both polarities (`thresh_type="both"`), avalanches with max IEI 8 ms. Copy the controls: (1) sweep the threshold and show that exponents/DCC are stable; (2) analyse positive and negative deflections separately (in scalp EEG polarity is not tied to firing, so polarity is not a validity check but a stability check); (3) time-shuffle events per channel keeping the amplitude/event-count distribution and rerun avalanches; (4) report LLR versus exponential, lognormal and truncated PL with common xmin (`power_law.py` uses the `powerlaw` package comparisons).
- Using different thresholds for PS (1.5 SD) and NPS (2.0 SD) is directly exposed to this paper's main result: exponents depend on threshold. Group differences may be a threshold artefact unless tested at a common threshold too.
- The OU / shot-noise argument applies even more to EEG: scalp EEG after 5-IC reconstruction is a sum of many filtered sources (close to Gaussian), and volume conduction makes simultaneous threshold crossings across channels.

## Key equations / definitions
- Shot noise: dX = −X/τ dt + Σ jumps of Poisson processes; diffusion limit: OU, dX = −X/τ dt + σ dW.
- Power law p(x) = C x^(−α) for x ≥ xmin; exponential p(x) ∝ e^(−λx); xmin chosen by min KS; GOF p by Monte Carlo; LLR sign/significance for model choice.

## Related papers cited that we should know
- Bédard, Kröger & Destexhe 2006 PRL – no unit avalanches, 1/f from filtering.
- Petermann et al. 2009 – nLFP avalanches in awake monkeys (the claim tested).
- Beggs & Plenz 2003 J Neurosci 23:11167 – original neuronal avalanches in slices.
- Levina, Herrmann & Geisel 2007 (venue not checked) – SOC network with dynamic synapses (positive control).
- Clauset, Shalizi & Newman 2009 – power-law fitting method.
- Destexhe et al. 1999 – source of the cat LFP/unit data.
