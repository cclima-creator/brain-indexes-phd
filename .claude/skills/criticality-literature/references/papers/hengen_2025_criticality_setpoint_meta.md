# Is criticality a unified setpoint of brain function?
- Keith B. Hengen, Woodrow L. Shew, 2025, Neuron 113: 2582–2598 (Viewpoint, open access). DOI 10.1016/j.neuron.2025.05.020. Code: doi 10.5281/zenodo.15420312. Drive: https://drive.google.com/file/d/1mytHOSpZfyCYZD9iTClo2PPLj5_-NtLl/view
- Type: review / viewpoint with meta-analysis
- Read: full main text, figure captions, STAR Methods; reference list searched for specific items. Supplementary annotated bibliography (320 papers) and Figure S1 not available in the file.

## Question
Is criticality a universal homeostatic and computational setpoint of healthy brains? Can the early negative reports on spike avalanches be reconciled with later positive ones?

## Data and methods
- Argument from first principles: four properties at criticality (scale invariance, marginal stability, tunability, generative capacity); definition = scale-invariant population dynamics + proximity to a boundary in parameter space.
- Systematic literature search: 5 PubMed + 2 Google Scholar queries (avalanche, LRTC, scale-free, citations of Beggs & Plenz 2003 and Linkenkaer-Hansen 2001), > 3000 hits → 320 experimental papers (reviews and pure-model papers excluded); 73 papers with avalanche size distributions.
- Meta-analysis: 140 avalanche size distributions digitized with WebPlotDigitizer 4.6 from published figures; resampled to 10 points/decade; error band ± 0.3 (log probability); longest straight-line range meeting a 0.99 goodness criterion = "scale-invariant range" in decades; related to the time bin ΔT with Spearman ρ. Exclusions: CCDF plots, drug/disease states, overlapping curves, < 60 neurons or no log binning (for Fig. 5C). Benchmarked against two studies with rigorous fits: underestimates range by ≈ 10%.
- Illustrations: AR(1) with φ = 1 (critical) and φ = 0.99 (near-critical), 18 × 10^6 steps; 2D Ising 10,000² at T_c = 2.27 and T = 2.32.

## Main results
- All 140 cases: weak correlation between ΔT and power-law range (ρ = 0.25).
- Awake, single-neuron resolution (46 cases, 19 papers): strong correlation (ρ = 0.89); > 2 decades only for ΔT > 10 ms; ΔT < 10 ms never > 1.5 decades.
- Awake collective signals (LFP, EEG, MEG, ECoG): no significant correlation with ΔT.
- In vitro spikes: opposite trend (ρ = −0.56).
- Evidence counts: 33 papers in 2024; disorders: epilepsy 24 reports (supercritical during seizures), schizophrenia 11 (subcritical), depression 8, autism 7, Alzheimer's 4.
- Homeostasis evidence: rat V1 monocular deprivation, criticality restored after ~24 h (Ma et al. 2019); turtle visual cortex re-establishes criticality within ~1 s.

## Claims about criticality and the evidence
- Early negative reports (Bédard 2006 [22 neurons, cat], Dehghani 2012, Touboul & Destexhe 2010, Ribeiro 2010) are explained by too-small ΔT (≤ mean ISI): avalanches become mostly size-1, Poisson-like.
- Criticality is a unifying setpoint; eight predictions (universality across species, all scales, homeostatic endpoint, developmental endpoint, deviation in disease, perturbation disrupts function, tunability/task shifts, scale-invariant behaviour), each with supporting literature.
- Sleep restores criticality (multiple groups), although some studies find the opposite.

## Limitations and criticisms
- The main measure ("decades of straight line" read off published plots) is a weak test of a power law; it is the log–log visual criterion that Touboul & Destexhe 2010 and Clauset et al. warn against. No comparison with alternative distributions, no surrogates.
- Correlation ΔT vs range is expected even without criticality: larger bins merge events and lengthen any heavy-ish tail; Touboul & Destexhe 2017 (not cited) showed non-critical common-input models give power laws, so "scale invariance appears with larger ΔT" does not separate critical from non-critical mechanisms.
- Mischaracterizes part of the critique: Touboul & Destexhe 2010 is about LFP-peak thresholding and surrogates, and used bins 4–16 ms; Dehghani 2012 found LFP results also unconvincing on CDFs, which ΔT does not address. Destexhe & Touboul 2021 (eNeuro), a direct critique of Shew's group's Fontenele 2019 paper, is not discussed.
- "Necessary and sufficient" definition (scale invariance + boundary) is admittedly hard to test (boundary part rarely measured).
- Advocacy piece; selection of evidence (e.g. negative papers drawn with black edges, but no balance analysis).

## Relevance to this project
- Avalanches axis: supports checking ΔT. Our pipeline uses max IEI 8 ms (Maschke 2024) for EEG; this meta-analysis found no ΔT dependence for collective signals, but we should still report results over a ΔT sweep (`branching_ratio_sweep` already covers 4–18 ms; extend to size/duration exponents and DCC) and use ΔT tied to the mean inter-event interval per subject/group, since PS (1.5 SD) and NPS (2.0 SD) thresholds give different event rates.
- Use as the strongest current pro-side statement; always pair with Destexhe & Touboul 2021 and Touboul & Destexhe 2017 when citing it.
- Epilepsy prediction ("supercritical during seizures") is about seizures, not interictal/PPR states; do not over-extend to PS vs NPS at rest.

## Key equations / definitions
- AR(1): x_t = φ x_{t−1} + ξ_t; φ = 1 critical (marginal stability).
- Scale-invariant range = log10 span of the longest line fitting the digitized PDF within ± 0.3 (fraction inside band ≥ 0.99).

## Related papers cited that we should know
- Fontenele et al. 2024 (ref. 34) – capacity and transmission maximized in balanced cortical networks; systematic ΔT dependence in spikes.
- Ma, Turrigiano, Wessel & Hengen 2019 Neuron – homeostatic return to criticality after monocular deprivation.
- Sooter et al. (ref. 42) – temporal renormalization group for autoregressive models.
- Priesemann et al. 2009 BMC Neurosci – subsampling effects in avalanche distributions.
- Wilting & Priesemann 2018/2019 – MR estimator; between perfectly critical and fully irregular.
- Meisel et al. 2013 J Neurosci – fading signatures of criticality during sustained wakefulness.
- Toker et al. 2022 PNAS; Maschke et al. 2024 Commun Biol (ref. 130 area; anesthesia) – EEG/ECoG criticality and consciousness.
- Bédard 2006, Touboul & Destexhe 2010, Dehghani 2012, Ribeiro 2010 – the "negative" set they reinterpret.
