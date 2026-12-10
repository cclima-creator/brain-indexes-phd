# Neuronal Avalanches in Neocortical Circuits
- John M. Beggs, Dietmar Plenz, 2003, The Journal of Neuroscience 23(35):11167–11177. DOI: 10.1523/JNEUROSCI.23-35-11167.2003 (DOI not printed in the extracted text; taken from the repo references and the citing papers)
- Drive: https://drive.google.com/file/d/1nEtAOa5-XaSj6MkSWi81GQpfUPKvs2aH/view (identical copy: https://drive.google.com/file/d/1_CVKuXLSzU0cJFr061tU5e_7biyoSh59/view)
- Type: empirical + model (in vitro LFP on multielectrode array; feedforward network simulations)
- Read: full main text (methods, results, figure captions, discussion). No supplementary material in the file.

## Question
Does spontaneous activity in cortical networks propagate as "avalanches" whose statistics match a critical branching process, and what would criticality imply for information transmission?

## Data and methods
- Preparations: 7 mature organotypic cultures of rat somatosensory cortex (28 ± 3 DIV), ≥10 h each (70 h total); 9 acute slices of adult rat motor/somatosensory cortex with activity induced by NMDA (6 µM) + D1 agonist SKF-38393 (5 µM) (~0.4 h of activity per slice). Picrotoxin 2 µM (GABA_A antagonist) in 3 cultures.
- Recording: 60-channel MEA (8 × 8 grid without corners), inter-electrode distance (IED) 200 µm, electrode diameter 30 µm. Sampling 1 kHz, low-pass 50 Hz.
- Event detection: threshold from an ROC curve of filtered data vs Gaussian noise (noise not different from Gaussian, KS p > 0.05); average threshold −2.86 ± 0.23 SD. Only **negative** LFP peaks. One event per threshold crossing at the time of maximum excursion, amplitude stored. Refractory period 20 ms after each maximum (control: 2 ms; also 0 ms in Fig. 4I). Threshold varied 3–10 SD as a control.
- Binning: Δt = 1, 2, 4, 8, 16 ms. Frame = active electrodes in one bin. **Avalanche = run of consecutive non-empty frames bounded by empty frames** (fixed grid).
- Optimal bin: Δt = IEI_avg, the average inter-event interval computed over all electrodes pooled, from the IEI distribution between 0 and T_max (T_max = 50–80 ms in cultures, 150–200 ms in slices, where the population cross-correlation reaches baseline). IEI_avg ranged 2.7–6 ms across cultures (population mean 4.2 ms); acute slices 3.73 ± 0.467 ms.
- Size: number of electrodes activated, or sum of |LFP amplitudes|. Lifetime: number of frames.
- Exponent: slope of the log–log PDF by linear regression (R² reported); no MLE, no goodness-of-fit test, no alternative distributions.
- Controls on scale: array rescaled to IED 400 and 600 µm (sub-grids, binned at their own IEI_avg); array cut into halves/quarters (30, 15 electrodes) to show the cutoff is set by electrode number.
- Branching parameter σ (eq. 1–3): σ = Σ d·p(d); computed only from the first and second bin of each avalanche (because of refractoriness). Single ancestor: d = number of descendant electrodes. Multiple ancestors: d = round(n_d / n_a), p(d) weighted by number of ancestors, with a refractoriness correction factor (n_max − 1)/(n_max − n_a).
- Surrogate: event times jittered by 4–80 ms (50 surrogate sets) to test σ.
- Contiguity index: fraction of active electrodes preceded by activity at ≥1 of the 8 nearest neighbours (tests wave-like propagation).
- Model: feedforward networks, N = 6–14 units/layer, L = 3–4 layers, C = 2–3 connections/unit, σ = Σ p_i varied 0.1–3.0; information I(S;R) = H(R) − H(R|S) over all 2^N binary inputs; 30,000 simulations.

## Main results
- Size PDF is linear in log–log up to a cutoff near 60 (= number of electrodes) for all Δt (mean R² = 0.98 ± 0.04). Slope depends on bin: α(Δt) ∝ Δt^(−0.16 ± 0.01).
- At Δt = IEI_avg: α = −1.50 ± 0.008 (electrodes) and −1.49 ± 0.005 (summed LFP). Rescaled arrays (IED 400/600 µm): α between −1.489 and −1.55. Exponent not changed by threshold 3–10 SD (ANOVA p = 0.66 electrodes, 0.442 LFP). Refractory 2 ms at Δt = 4 ms still gives −3/2.
- Cutoff moves with array size (15, 30, 60 electrodes) → finite-size cutoff.
- Lifetime distributions: initial slope ≈ −2 with exponential cutoff; collapse with t/Δt.
- Acute slices: α = −1.50 ± 0.08 (LFP, 10–80 µV) and −1.58 ± 0.04 (electrodes, 1–8 electrodes); more compact avalanches (exponential cutoff), lifetime slope ≈ −2. 505 ± 420 avalanches per slice.
- σ = 1.04 ± 0.19 (single ancestor) and 0.90 ± 0.19 (multiple ancestors; underestimated by collisions), ~90,000 avalanches. Jitter ±4 ms drops σ to 0.7 (p < 0.05).
- The (σ, α) trajectory as a function of Δt crosses (1, −1.5) at Δt ≈ 4 ms ≈ population IEI_avg.
- Picrotoxin: bimodal distribution, initial slope −1.95 ± 0.02 vs −1.45 ± 0.08 pre and −1.51 ± 0.03 wash (n = 3, p < 0.05): "epileptic" all-or-none events.
- Contiguity index 39.3 ± 8% (cultures), 28 ± 9% (slices): propagation is not wave-like.
- Model: information transmission peaks at σ = 1.1 ± 0.30, approaching 1.04 ± 0.10 as N grows.

## Claims about criticality and the evidence
- Claim: cortical networks operate as a critical branching process. Evidence: size exponent −3/2 and lifetime exponent −2 (mean-field branching values), σ ≈ 1, scale invariance under array rescaling, finite-size cutoff.
- Claim: criticality optimises information transmission while keeping stability. Evidence: feedforward toy model only; picrotoxin destroys the power law.
- Claim of SOC: cultures reach the state "without any external instructive signal".

## Limitations and criticisms
- Authors: σ is estimated from a small part of each avalanche and varies hugely (1/59 to 59/1); multiple-ancestor σ biased by collisions; feedforward model is oversimplified.
- Own: exponents from least-squares on log–log histograms with no goodness-of-fit and no comparison with lognormal/exponential (pre-Clauset 2009). Exponent depends on Δt, and Δt is chosen as IEI_avg, so −3/2 is partly a consequence of that choice (later criticised as circular). No scaling relation/shape collapse test (introduced later, Friedman 2012). σ from 2 bins is the conventional estimator, biased under subsampling (Wilting & Priesemann 2018). In vitro cultures with pharmacologically induced activity in slices; no null model for size distributions (e.g., Touboul & Destexhe 2010, Priesemann & Shriki 2018). The jitter surrogate tests temporal structure only for σ.

## Relevance to this project
- Axis: Avalanches. Functions: `avalanche_criticality/binarization.py` (`binarize`, `detect_avalanches`), `branching_ratio.py`, `power_law.py`.
- Threshold: Beggs used ~−2.9 to −3 SD (negative peaks only, refractory 20 ms). Our IPS thresholds of 1.5 SD (PS) and 2.0 SD (NPS) are much lower; Beggs only showed threshold invariance for 3–10 SD. Check exponents at ≥3 SD as a sensitivity analysis, and do not use a different threshold per group without showing that results hold at a common threshold.
- Avalanche definition: Beggs uses consecutive non-empty bins on a fixed grid. `detect_avalanches` uses an IEI rule (gap ≤ max_iei samples = same avalanche, edgeofpy/Maschke convention). These are not identical: in a fixed grid, events up to 2Δt−1 samples apart can fall in adjacent bins. State this in methods.
- Bin choice: Beggs sets Δt = IEI_avg (computed between 0 and T_max of the cross-correlation). Our default is a fixed 8 ms; `avalanches_from_epochs` returns `mean_iei_s` and `median_iei_s` but they are not used to set the bin and the mean is over all IEIs without T_max truncation. Report exponents as a function of Δt (Lombardi 2021 does this for EEG) and/or at Δt = subject IEI.
- Branching ratio: `branching_ratio_ancestors` is a simple mean of n(2nd bin)/n(1st bin); it does not reproduce Beggs's rounding, ancestor weighting and refractoriness correction (eq. 2–3). The docstring calling it "the original definition" should be qualified. With ~19 scalp channels, the (n_max − 1)/(n_max − n_a) correction is not negligible.
- Size definition: number of events (ours) vs number of electrodes (Beggs) — equivalent only if channels rarely fire twice per avalanche (true in Beggs: <4.6% reactivation).
- Our EEG constraints: 19 channels → cutoff near ~19 events and less than 1.5 decades of range; volume conduction makes simultaneous threshold crossings on neighbouring electrodes (inflates sizes, shortens apparent lifetimes); 5-ICA-component reconstruction reduces the effective number of independent channels to ≤5, which further limits any power-law range.

## Key equations / definitions
- P(n) ∝ n^α, α ≈ −3/2 (size); lifetime slope ≈ −2.
- σ = Σ_{d=0}^{n_max} d · p(d) (single ancestor).
- Multiple ancestors: d = round(n_d / n_a); p(d) = Σ_avalanches (n_{Σa|d} / n_{Σa}) · ((n_max − 1)/(n_max − n_a)).
- Feedforward: σ = Σ_{i=1}^{C} p_i; I(S;R) = H(R) − H(R|S).

## Related papers cited that we should know
- Harris 1989 — theory of branching processes (critical σ = 1).
- Zapperi, Lauritsen, Stanley 1995 — exponents of self-organized branching processes (3/2, 2).
- de Carvalho & Prado 2000 — branching parameter estimation.
- Eurich, Herrmann, Ernst 2002 — avalanche lifetimes in neural network models.
- Bak, Tang, Wiesenfeld 1987 — SOC.
- Paczuski, Maslov, Bak 1996 — avalanche dynamics in SOC models.
- Linkenkaer-Hansen et al. 2001; Worrell et al. 2002 — earlier power laws in human EEG/iEEG.
