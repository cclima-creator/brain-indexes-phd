# Existence of multiple transitions of the critical state due to anesthetics
- Davor Curic, Donovan M. Ashby, Alexander McGirr, Jörn Davidsen, 2024, Nature Communications 15: 7025 (received 3 Feb 2023, accepted 5 Aug 2024). DOI: 10.1038/s41467-024-51399-2. Data: Zenodo 10.5281/zenodo.12690412; code: github.com/davorcuricGit/anestheticsAnalysis. Drive file name: s41467-024-51399-2 (1).pdf. Drive: https://drive.google.com/file/d/15X-0nIlecVkbmaUc-C7AL6Q2Z9-boOGy/view
- Type: empirical
- Read: full main text, Methods, figure captions, Table 1; reference list skimmed. Supplementary sections S1-S8 (per-recording fits, durations, Hilbert phase-space, heart rate, E/I estimate, alternative event definitions, other alternative distributions) NOT in the file.

## Question
Do different anesthetics (and doses) push cortical dynamics away from the critical state of quiet wakefulness along the same path (sub- or supercritical) or along different paths, when species, recording method and analysis are held fixed?

## Data and methods
- Mice C57BL/6J Thy1-jRGECO1a (red calcium indicator), male and female, 8-12 weeks; chronic transparent skull window; head-fixed, habituated 5 days.
- Wide-field mesoscale calcium imaging of dorsal neocortex, 9.5 × 9.5 mm, 256 × 256 px (26.2 px/mm), 50 Hz (19.7 ms), epochs of 22,500 frames (7.5 min).
- Conditions (recordings): quiet wakefulness QW (12); isoflurane 1% (6) and 2% (10: 7 "predominant", 3 "awake-like"); ketamine 10 mg/kg (8) and 100 mg/kg + xylazine 20 mg/kg (7: 6 predominant, 1 awake-like); pentobarbital 12.5 mg/kg (6) and 80 mg/kg (4). Surgical plane verified by tail/foot pinch; heart rate extracted from the calcium signal as depth monitor (one-sided ANOVA, p < 0.001 between QW, low, high dose per drug).
- Preprocessing: ΔF/F0 per pixel (F0 = mean over recording), band-pass 0.1-15 Hz, motion frames removed, registration to Allen atlas.
- Events: per-pixel threshold φ = 1 SD above the mean; a pixel is active for all supra-threshold frames (not point-process; point-process and transient extraction tested in S7 without change). Several thresholds φ are compared in Fig. 1d (exact values not legible in the extracted text).
- Avalanches: active pixels within radius r and one frame of each other are clustered (merging allowed); r = first zero crossing of the spatial partial correlation function (PCF) in QW, r = 8 ± 2 px (r = 14 tested for isoflurane; nearest-neighbour clustering tested in S7); midline removed to prevent cross-hemisphere merging. Size S = active pixel-frames / pixels per hemisphere (~1e4). Duration T in frames.
- Fitting (Clauset et al. 2009): continuous MLE of τ between Smin and Smax, choosing the largest domain with one-sample KS p > 0.1; alternative: fixed QW domain (S1). Model comparison by ΔAIC = AIC_X − AIC_pl vs exponential, stretched exponential, lognormal with bootstrap over half of recordings; reported 10th/50th/90th percentiles. Two-sample KS distance D_KS of each recording against pooled QW as a bin-free dissimilarity. Wilcoxon rank-sum with Bonferroni-Holm.
- Scaling relation tested as ⟨T⟩(S) ∝ S^γ with γ(α, τ) = (τ − 1)/(α − 1) (note: this is the inverse of the usual ⟨S⟩(T) ∝ T^(1/σνz)), γ estimated by robust linear fit; satisfied if within 2σ; untestable for τ ≤ 1.
- Surrogates: spatial pixel shuffle (keeps tail, changes head of P(S)); cyclic temporal shifts of pixels (produce never-ending system-size avalanches).
- Spatial: avalanche initiation maps; Gini coefficient of initiation density.

## Main results
- QW: 13 ± 6 avalanches/s, ~700 per recording; P(S) power law τ = 1.2(1) over ~4 decades (Δ = Smax/Smin ~ 1e4); P(T) α = 1.7(2) over ~1 decade; γ = 0.31(4) vs γ(α,τ) = 0.34(9); scaling relation held in 10/12 (2 failures where τ ≈ 1). ΔAIC vs lognormal percentiles −28.99 / 2.14 / 3.41 (i.e. lognormal favoured in a minority of bootstraps).
- Low dose: isoflurane 1% τ = 1.24(4), α = 1.5(2), SR 6/6, D_KS 0.09(3) (QW self 0.07(4)); ketamine 10 mg/kg τ = 1.08(7), α = 1.9(3), SR 5/7, D_KS 0.15(5); pentobarbital 12.5 mg/kg τ = 1.0(1) (3 recordings with τ < 1), α = 1.7(2), D_KS 0.2(1), the only low dose significantly different in D_KS (p = 0.002). τ not different from QW for any low dose. Fitting range reduced to ~1e3.
- Surgical plane, predominant modes: isoflurane 2% = small fluctuations plus aperiodic cortex-wide bursts, fewer large avalanches, strongly reduced PCF, no power law, D_KS 0.4(1); ketamine 100 mg/kg = regular waves starting in secondary motor cortex, peak at S ≈ 1 (characteristic size), no power law, D_KS 0.6(2); pentobarbital 80 mg/kg = same as low dose, τ = 1.04(8) (different from QW, p = 0.004), α = 1.8(5), SR 2/3, D_KS 0.2(1): dose-independent, suggests a discrete jump to another state, possibly another universality class.
- Awake-like recordings under surgical plane (isoflurane 3/10, ketamine 1/7): QW-like PCF, rate (15 Hz for AL ketamine vs 4 ± 1 Hz others), τ = 1.17(4) and 1.05, scaling relation held for AL isoflurane; despite equal loss of responsiveness and stable heart rate.
- Initiation sites in QW: mouth/nose somatosensory, retrosplenial, secondary motor; Gini 0.437 in QW; ketamine high dose highest Gini (0.532), isoflurane maps more homogeneous.
- Preliminary E/I (fE/I, Bruining et al. 2020) analysis in S5 suggests spatially heterogeneous E/I changes with global compensation.

## Claims about criticality / dynamics and the evidence behind them
- Claim: QW is critical (power law over 4 decades, scaling relation satisfied, temporal and spatial surrogates destroy distribution). τ ≈ 1.2 is interpreted as closer to a 2D branching process (τ ≈ 1.26) than mean field 3/2, because mesoscale coupling is local.
- Claim: anesthetics provide multiple non-equivalent exits from criticality: bursts (isoflurane), waves with characteristic scale (ketamine), shifted exponent / possible other class (pentobarbital); none is cleanly "sub" or "supercritical", so first-order avalanche statistics are insufficient and higher-order statistics are needed.
- Claim: criticality is neither necessary for loss of responsiveness to be reversed nor sufficient for consciousness; inter-individual variability is large (awake-like recordings).

## Limitations and criticisms
- Stated: calcium is slow (temporal subsampling); low n for awake-like cases; Smin/Smax chosen per recording can change τ (fixed-domain analysis in S1); τ ≈ 1 makes the scaling relation ill-defined; subsampling may change exponents.
- Own: no time binning at all (frame = bin) and a 1 SD threshold with "active for all supra-threshold frames" means size mixes amplitude-duration of slow calcium transients; exponents may depend strongly on threshold (Fig. 1d shows several thresholds but numbers given only for φ = 1). Spatial merging radius is learned from QW and applied to all conditions, which can bias anesthetic comparisons. No branching-ratio (MR) estimate, no shape collapse, no finite-size scaling. The γ relation is tested within 2σ with large uncertainties (γ(α,τ) = 0.34 ± 0.09), a weak test. Isoflurane exposure was not naive (used for surgery). n per group is small (4-12) and the "awake-like" category is defined post hoc.

## Relevance to this project
- Avalanche axis and the ayahuasca vs placebo dataset: the central message (pharmacological states can move dynamics away from criticality along different routes, and individual responses vary) argues for reporting per-subject results and for using several descriptors (exponents, D_KS against a reference distribution, scaling relation, tail shape) rather than one "distance to criticality" number. D_KS of each subject vs the pooled placebo distribution is easy to add next to `power_law.compare_all_distributions`.
- Bumps at characteristic sizes (ketamine waves) are the analogue of what we may see in photosensitive EEG under IPS (photic driving creating regular, large events). Check P(S) tails for peaks before fitting.
- Fitting choices to compare with ours: they use continuous MLE with KS p > 0.1 to pick the largest domain, ΔAIC vs lognormal/exponential/stretched exponential (similar to our LR tests in `compare_all_distributions`; we use Vuong LR). Their γ is defined as ⟨T⟩(S); our `power_law.third_exponent`/`dcc` use ⟨S⟩(T); do not mix conventions when comparing numbers.
- Event definition: thresholding at 1 SD and keeping all supra-threshold samples differs from our peak-based `binarization.binarize(mode="peak")`. If we ever switch mode, expect different exponents.
- The PCF-based clustering radius is relevant only for dense imaging; with ~19 EEG channels (and 5 ICA components) spatial adjacency is not meaningful, and volume conduction already merges activity spatially.
- Ketamine at sub-anesthetic dose leaves avalanche statistics essentially unchanged: a useful prior that a psychoactive (NMDA) drug may not alter first-order avalanche statistics; ayahuasca (5-HT2A) is a different mechanism, so this is only a caution against expecting large τ changes.

## Key equations / definitions
- p(S|τ) = (1 − τ) S^−τ / (Smax^(1−τ) − Smin^(1−τ)) (continuous truncated power law).
- ⟨T⟩(S) ∝ S^γ, γ(α, τ) = (τ − 1)/(α − 1).
- ΔAIC = AIC_X − AIC_pl, AIC = 2k − 2L.
- D_KS = max |F(x) − G(x)|.
- PCF ⟨ρ(r)⟩ = mean partial correlation over pixel pairs at distance r.
- Gini G = (2n² x̄)^−1 Σ_ij |x_i − x_j|.

## Related papers cited that we should know
- Scott et al. 2014 (J Neurosci): voltage imaging; criticality emerges in waking mouse cortex, supercritical under pentobarbital.
- Bellay et al. 2015 (eLife): spike avalanches in awake state, lost under anesthesia.
- Fekete et al. 2018 (NeuroImage): multi-scale criticality, anesthesia and information integration.
- Varley, Sporns, Puce & Beggs 2020 (PLoS Comput Biol): propofol vs ketamine effects on criticality.
- Fontenele et al. 2019 (PRL): criticality between cortical states, non-mean-field exponents.
- Carvalho et al. 2021 (Front Neural Circuits): subsampled directed percolation explains observed scaling relations.
- Levina & Priesemann 2017 (Nat Commun): subsampling scaling. Levina, Priesemann & Zierenberg 2022 (Nat Rev Phys): subsampling review.
- Korchinski et al. 2021 (PRX): criticality without timescale separation.
- Moretti & Muñoz 2013: Griffiths phases (critical region).
- Bruining et al. 2020 (Sci Rep): fE/I estimate from critical dynamics.
- Clauset, Shalizi & Newman 2009: power-law fitting.
- Tagliazucchi et al. 2012: point-process analysis.
