# The dynamical and statistical properties of brain states in active and passive, multi-scale, human electrical brain data
- Author, year, venue: Michaela Vranic-Peters (ORCID 0000-0002-6264-7534), PhD thesis, Department of Biomedical Engineering, The University of Melbourne, March 2026. Chapter 3 is a modified version of Vranic-Peters M, O'Brien P, Seneviratne U, Reynolds A, Lai A, Grayden DB, Cook MJ, Peterson AD, "Response to photic stimulation as a measure of cortical excitability in epilepsy patients", Frontiers in Neuroscience 2024;17:1308013 (DOI not printed in the text). Chapter 4 data: St Vincent's Hospital Melbourne, HREC 2023/PID00179.
- Drive: https://drive.google.com/file/d/1eNB1zxO1Vh-18vYioPD-D-XOTp-4I4Hg/view (file "MichaelaThesisFinalDraft.pdf")
- Type: thesis (empirical EEG, iEEG and anaesthesia work, plus a literature review)
- Read: **partial**. The Drive extraction stops at **PDF page 193 (thesis p. 179), the first lines of Chapter 6 "Discussion", §6.1 Summary**. Read in full: Abstract, Preface, Ch. 1 Introduction, Ch. 2 Literature Review, Ch. 3 (Project 1), Ch. 4 (Project 2), Ch. 5 (Project 3). **Not read:** Chapter 6 (general discussion and conclusions), the reference list (numbered citations [n] could not be resolved to papers), and the appendices (Appendix tables and figures, e.g. per-participant clinical data, extra spectrograms, Appendix B figures). Figures were available only as captions.

## Question
Can human brain-state transitions (seizure, photoparoxysmal response (PPR), anaesthesia) be tracked with dynamical-systems and criticality measures? The thesis has three parts:
- **P1:** Is intermittent photic stimulation (IPS) a usable non-invasive perturbation, with EEG early-warning signals (variance, autocorrelation, synchrony) before the PPR?
- **P2:** Does IPS push EEG dynamics toward a critical point in photosensitive epilepsy (PE), non-photosensitive epilepsy (NPE) and healthy controls (HC), and can EEG features predict a "distance to criticality" D?
- **P3:** Can delay-embedding measures (correlation dimension D2, SDLE, RQA, CCM) characterise seizure attractors, localise the seizure onset zone (SOZ), and separate xenon from sevoflurane anaesthesia?

## Chapter-by-chapter

### Ch. 1 Introduction
- Defines a "brain state" operationally and statistically: activity that persists, looks distinct, and differs statistically from baseline.
- Frames cortical excitability as the response to perturbation, which grows near a transition. Motivates IPS as a cheap perturbation: generalised tonic-clonic seizures (GTCS) occur in about 0.04% of epilepsy patients during IPS.
- Summarises the main results:
  - P1: variance and autocorrelation function width (ACFW) rise before the PPR; posterior synchrony rises.
  - P2: IPS moves all groups toward criticality, PE most, and also NPE and HC.
  - P3: SOZ ROC-AUC 0.70; D2 and embedded velocity separate sevoflurane from xenon, while OpenIBIS does not.

### Ch. 2 Literature review (criticality-relevant content)
- **Criticality section.** SOC (Bak) vs tuned criticality. Avalanches are obtained by thresholding (Fig. 2.4: resting EEG z-scored, threshold 4 SD). The crackling relation is written correctly here as 1/σνz = (β − 1)/(α − 1), with α the size exponent and β the duration exponent (Eq. 2.2–2.5).
- **Caveats the author lists herself:**
  - Thresholded random processes and sums of exponentials generate power laws.
  - Lognormal, Weibull and similar distributions can fit better, so AIC comparison is needed (Fontenele 2019 cited).
  - Truncating channels to test finite-size scaling worsens subsampling.
  - Exponents vary across individuals, regions and devices, so "magnitudes should not be over-interpreted"; changes from same-session baselines or surrogates are preferable.
  - The crackling relation assumes the crackling-noise universality class.
- **Branching ratio.** Subcritical values are found in vivo, with deviation toward supercritical near seizures. E/I balance acts as a control parameter.
- **Alternatives discussed:** SOqC and the reverberating regime (Wilting & Priesemann 2019) and Griffiths phases.
- **Critical slowing down (Scheffer-type early-warning signals):** variance, AC1, ACFW, Hurst exponent, DFA, the MR estimator, and Lyapunov exponents drifting toward 0.
- **EEG basics:** volume conduction means one electrode sees 5–10 cm of cortex.
- **Photosensitivity review:**
  - Prevalence 0.3–3% in the general population and 2–14% in epilepsy; female-to-male about 2:1; peak in adolescence.
  - Photic driving and its harmonics; Parra & Kalitzin's relative phase clustering index (rPCI), highest at harmonics when stimulation evolves into a PPR.
  - Lack of contrast gain control (Porciatti); gamma resonance and harmonics at 28 and 42 Hz for 14 Hz flicker (Visani).
  - Occipital onset then anterior spread; deficient surround inhibition (Siniatchkin).
  - EEG-fMRI: the PPR is cortical first, with thalamic involvement later (Moeller 2009; Vaudano).
  - Travelling and standing waves in V1 under flicker.
  - Response "bursts" rather than a steady state (Oppermann 2024), and the F/M indices (Labecki).

### Ch. 3 (Project 1): retrospective IPS study, published in Front. Neurosci. 2024
- **Data.** St Vincent's Melbourne, 2012–2022. Three patient groups of 10: GGE with PPR (ages 13–28), GGE without PPR, and psychogenic non-epileptic seizures (PNES). Controls are 10 healthy adults from an *open dataset* (Torkamani-Azar), 2.5 min eyes-closed rest; there was no IPS in controls.
- **Recording.** Compumedics Grael, 10-20 system, 19 channels, 256 Hz, 0.15–120 Hz. Standard IPS: 10 s trains with 7 s rest, increasing frequency until a PPR, then descending. Only data before the first PPR were used. NPS and PNES groups: only epochs ≤ 15 Hz.
- **Preprocessing.** 0.5–70 Hz bandpass for variance and ACF. Robust z-score (median/IQR) in 2 s windows.
- **Measures:**
  - variance (2 s moving window, 1-sample step);
  - ACFW (width at half prominence);
  - cosine of relative phase (171 pairs × 5 bands; elliptic order-10 filters; bands δ 1.5–4, θ 4–8, α 8–12, β 13–30, γ 30–70 Hz);
  - global (19 channels) and posterior (P3, P4, T5, T6, O1, O2) Kuramoto-type order parameter.
- **Statistics.** Pooled distributions compared with a permutation KS test (10,000 permutations, subsamples of 500) for continuous measures and χ² for ACFW, with Bonferroni correction (p < 0.00096). Factor analysis on relative phase.
- **Results:**
  - PPR lasts 0.6–28 s. PPR frequency ranges are individual (e.g. 8–30, 13–50 Hz).
  - Spectrograms of PPR and spontaneous seizures look similar (4 patients).
  - Variance and ACFW distributions are shifted up in all IPS groups vs resting controls: D = 0.12–0.16, ACFW χ² 227–368. In GGE+PPR, the pre-PPR epoch is shifted further vs earlier stimulation (variance D = 0.19 [0.14, 0.25]; ACFW χ² = 44.9).
  - No difference between GGE+PPR and GGE−PPR or PNES.
  - Global synchrony is lower than in controls (especially gamma); posterior synchrony is higher (D up to 0.49).
  - Pre-PPR and earlier epochs do not differ in synchrony.
  - Factor analysis isolates the posterior channels.
- **Author limitations:** no own baseline (controls come from another dataset and another state); single trials; frequency order not randomised; PPR refractoriness; heterogeneity.

### Ch. 4 (Project 2): prospective RRIPS study, "Photic stimulation perturbs brain dynamics towards a critical point". Main criticality chapter.
- **Participants.** 10 HC (5F, ages 26–63, mean 37.1) and 13 epilepsy patients (7F, ages 19–59). From Table 4.1: 4 listed as photosensitive, mostly IGE/JME, on lamotrigine, levetiracetam, valproate or topiramate. The table numbering is inconsistent (patient "4" appears twice, "9" is missing), and the "history of photosensitivity" column does not always match the group labels.
- **RRIPS protocol:**
  - 5 blocks; randomised frequency order: 1, 6, 8, 10, 13, 15, 23, 30, 40, 60 Hz;
  - 10 s trains (the F/M index section refers to "the full 15 seconds"), 15 s rest, 5 min between blocks, plus 5 min after any PPR;
  - 5 min baseline before stimulation;
  - white light, 200 lux, square pulses, "pulse duration 500 ms" as printed.
- **Preprocessing:**
  - linked-mastoid reference; 0.5 Hz high-pass (Butterworth order 2, zero-phase);
  - anti-alias filter at 115 Hz and resampling to 256 Hz; 50 Hz notch (Q = 35);
  - **Fp1, Fp2, T3, T4 removed, leaving 15 channels**;
  - only the pre-PPR part of a train is kept;
  - z-score per channel against 1–5 min of artifact-free baseline (2 min used as "baseline recording").
- **Spectral measures:**
  - narrowband driving-frequency power (Butterworth order 2, 1–2 Hz band), as log(stim/baseline);
  - Facilitation index F = (P_early − P_base)/P_base and Modulation index M = (P_late − P_early)/(P_early − P_base), using the 95th percentile of the first and last 5 s (Labecki).
- **Avalanche and criticality pipeline (key for us):**
  - **Threshold ±3 SD.** Chosen because the z-scored EEG amplitude distribution departs from the Gaussian at about 3 SD in all groups (Fig. 4.12). Stimulation gives heavier tails than baseline, and epilepsy heavier than HC.
  - An avalanche starts at any supra-threshold sample on any channel. Subsequent events within a **4 ms tolerance** belong to the same avalanche. At 256 Hz one sample is 3.9 ms, so this is effectively a 1-sample bin.
  - **Size = number of channels participating** (at most 15). Duration T is the event duration.
  - **Stated exponents:** P(S) ∝ S^−τ, P(T) ∝ T^−α, ⟨S⟩(T) ∝ T^γ, with γ = (α − 1)/(τ − 1). The thesis then says "at criticality α ≈ 1.5 and τ ≈ 2.0", so "γ was expected to be 0.5". **This inverts the size and duration exponents.** With τ(size) = 1.5 and α(duration) = 2 (Beggs & Plenz 2003, mean-field branching), (α − 1)/(τ − 1) = 2, not 0.5. The Ch. 2 version of the relation was written with the correct assignment.
  - γ is fitted by polyfit (OLS in log-log) on ⟨S⟩(T) for 2 < T < 50. No MLE or goodness-of-fit is done for τ or α.
  - **κ redefined.** It is not Shew's size-CDF κ. Here κ = 1 + (1/m) Σ_i [⟨S⟩(T_i)/(c·T_i^0.5) − 1], so it equals 1 when ⟨S⟩(T) ∝ T^0.5.
  - **σ** = mean over avalanche bins of n(t+1)/n(t) (participating channels), i.e. the conventional estimator.
  - **D** = √[(κ − 1)² + (γ − 0.5)² + (σ − 1)²].
  - **Validation:** a toy 32-channel branching process with "excitability" e (probability of spawning a random number of activations) plus 1% random noise. Sweeping e in 0.8–1.0 (300 values, step window 5) sends D toward 0 as e → 1 (Fig. 4.3). This validates D only against the thesis's own definitions and targets.
- **EEG features** (median over epoch, then channels, then trials, then participants):
  - variance;
  - autocorrelation (sum of lags 1–10, i.e. 3.9–39 ms);
  - Higuchi fractal dimension;
  - LZC (median binarisation, normalised by n/log2 n);
  - permutation entropy (d = 4, τ = 2);
  - **width of covariance matrix W = std(off-diagonal)/mean(diagonal)**, computed on channel covariance, citing Maschke et al. and Dahmen et al. as a chaos proxy;
  - **pair correlation function P_α = N·Var_t[Re Z(t)]** in alpha (Kuramoto-based);
  - eigenvalue variance of the PLV matrix at the driving frequency (band 1.5 Hz);
  - modularity of the dPTE matrix with 4 fixed anatomical communities (frontal, centro-temporal, parieto-temporal, occipital);
  - M index.
- **Statistics:**
  - Kruskal-Wallis with Dunn-Šidák for F/M indices;
  - Wilcoxon signed-rank on D (stim vs own baseline) in 3 frequency ranges (1–6, 8–15, 23–60 Hz);
  - D regressed on features: OLS, then lasso (10-fold), sequential forward selection, Spearman redundancy pruning (Bonferroni p < 0.0011), and a bagged regression-tree ensemble with 10-fold cross-validation;
  - t-SNE for exploration.
- **Results:**
  - Photic driving at the fundamental and harmonics, posterior-dominant, with burst-like time course.
  - Epilepsy groups have higher *resting* power at 6–23 Hz (alpha peak), so the relative increase at 10–13 Hz is smaller (a ceiling effect).
  - F index: no group difference.
  - M index: higher in epilepsy at 1–6 Hz (χ²(2) = 14.7, p < 0.001; HC < NPE and HC < PE, both p < 0.01) and at 8–15 Hz (χ²(2) = 7.74, p < 0.05; HC < PE). The author reads this as reduced habituation.
  - Mean avalanche size and duration: PE > NPE > HC (visual inspection only, no test).
  - ⟨S⟩(T) is "roughly linear" in log-log coordinates.
  - **D decreases from baseline to stimulation:**
    - PE: 1–6 Hz (W = 0, p = 0.031), 8–15 Hz (W = 0, p = 0.031), 23–60 Hz (W = 0, p = 0.031);
    - NPE: 8–15 Hz (W = 9, p = 0.032), 23–60 Hz (W = 6, p = 0.014);
    - HC: 23–60 Hz (W = 0, p = 0.0078).
  - Feature prediction of D:
    - all 10 features: R² = 0.15, F(10, 244) = 4.37, r = 0.39, with no single significant predictor; trees r = 0.91 (fit) and r = 0.64 under 10-fold CV (MSE 0.0039);
    - lasso keeps PermE and modPTE; SFS keeps PermE, LZC and modPTE;
    - complexity measures are strongly correlated with each other (FD–PermE ρ = 0.97, FD–LZC 0.91, PermE–LZC 0.86);
    - final 4 features (AutoC, PermE, WCM, modPTE): R² = 0.14, F(4, 250) = 9.77, r = 0.37; PermE β = +0.024 (p < 0.001), modPTE β = −0.012 (p = 0.012); trees r = 0.88 (fit) and r = 0.61 under CV; tree importance PermE > AutoC > WCM > modPTE.
    - Note: the text lists the retained set first as "AutoC, PermE, WCM and evPLV" and then models modPTE (inconsistent).
- **Author's interpretation:**
  - IPS gives a graded, sub-threshold shift toward criticality even in controls; only predisposed brains cross the tipping point into a PPR.
  - D could serve as a quantitative photosensitivity and excitability biomarker beyond "PPR yes/no".
  - Lower entropy and higher modularity go with being closer to criticality.
  - WCM decreasing toward criticality is "counter to" the Dahmen expectation, which the author attributes to entrainment.
- **Author limitations:** small and heterogeneous sample; medication not controlled; white light only.

### Ch. 5 (Project 3): delay embedding, SDLE, RQA, CCM in seizures and anaesthesia (chaos axis)
- **Data:**
  - EEG of one participant from Ch. 3 (PPR, hyperventilation-induced activity, spontaneous generalised seizure; 256 Hz);
  - HUP iEEG: 5 Engel I patients, ECoG 512 Hz, SEEG 1024 Hz;
  - Nexus anaesthesia: 29 patients, single Fpz channel at 480 Hz, propofol induction then xenon (n = 14 or 15) or sevoflurane (n = 15 or 14). The text gives both splits.
- **Methods:**
  - 1–100 Hz Butterworth filter;
  - delay embedding with adaptive τ (AMI) and m (FNN) per window, 2–3 s windows with 0.5 s step;
  - embedded velocity; Grassberger-Procaccia D2; Higuchi FD;
  - RQA with an adaptive threshold at the 10th percentile of distances (fixed recurrence rate of about 10%): DET, Lmax, ENTR, LAM, TT;
  - **Gao's SDLE:** data rescaled to [0, 1]; 20 log-spaced shells between the 0.5th and 10th distance percentiles; Theiler-type exclusion max(4τ, (m − 1)τ + 1); TDE over 100 steps smoothed over 10; λ(ε) = slope; weighted collapse onto a common 100-point ε grid;
  - CCM (Sugihara) on one ictal window, giving in/out/net influence;
  - SOZ score = AUC-weighted sum of channel-normalised features.
- **Results:**
  - EEG seizure and PPR attractors: m = 3, τ ≈ 27 ms. They are pseudo-cyclic, "corkscrew" spike-wave structures resembling Babloyantz & Destexhe 1986 and a Rössler-like stretch-and-fold. iEEG needs m = 3–4 and τ ≈ 10 ms.
  - D2 drops at the seizure transition; D2 is about 2–3 during seizures. Delta→beta/gamma phase-amplitude coupling rises during seizures.
  - Patient-specific opposite trends in velocity and D2. SOZ channels show larger *absolute* deviations from pre-ictal values.
  - RQA in one patient: pre-ictal SOZ vs non-SOZ differ in DET (58 vs 48%, p = 0.03), Lmax (589 vs 305, p = 0.04), TT and LAM. Ictal DET is 74 vs 62% (p = 0.0003).
  - SDLE: λ > 0 at small ε. Larger maximum λ at seizure onset in SOZ channels.
  - ROC-AUC per feature: MaxLam 0.71, PctThrLam 0.72, TT 0.29 (inverted), Lmax 0.31, CCMin 0.36, others about 0.5.
  - The combined 4-feature score "highlights some SOZ channels" (overall ROC-AUC about 0.70 claimed in the Ch. 5 discussion).
  - Anaesthesia: OpenIBIS separates all phases within groups but not the agents. Maintenance velocity is 10.06 (Xe) vs 13.56 (Sevo), p = 0.047; D2 1.92 vs 2.09, p = 0.047 (Benjamini-Hochberg corrected).
  - D2 "infosurfaces" over m 2–20 and τ 1–20 (5 s, 1–40 Hz, 480 Hz) order the states as white noise > resting wake > focal ECoG seizure > sevoflurane > xenon > PPR.
- **Author limitations:**
  - non-stationarity vs embedding assumptions; short windows;
  - n = 5 for the SOZ analysis;
  - one anaesthesia channel;
  - she notes that filtered stochastic signals give spurious D2 plateaus and that 1/f spectra can mimic low-dimensional chaos.

## Claims about criticality / dynamics and the evidence behind them
1. **"Photic stimulation perturbs brain dynamics toward a critical point" in PE, NPE and HC.**
   - *Measured:* scalp EEG, 15 channels, 256 Hz.
   - *Method:* ±3 SD events, 4 ms (one-sample) bins, γ from OLS, a custom κ, conventional σ, combined into D, Wilcoxon stimulation vs baseline.
   - *Nulls:* none. There are no surrogates (phase-randomised or time-shuffled), and τ and α are not fitted or tested against lognormal or exponential alternatives.
   - *Strongest objections:*
     - (i) **The target point is mis-specified.** γ_crit = 0.5 results from swapping τ and α. The mean-field value is γ = 2, and empirical values in spike data are about 1.3 (e.g. Friedman 2012, γ ≈ 1.31–1.34, as reviewed in Beggs 2022; Fontenele 2019 report similar non-mean-field values). D therefore measures distance from an arbitrary point. Its decrease under stimulation may mean γ falls toward 0.5, i.e. *smaller* avalanches for a given duration, or simply more events.
     - (ii) **Time-varying drive / input confound** (Priesemann & Shriki 2018; Touboul & Destexhe 2017; Destexhe & Touboul 2021). Periodic flicker raises amplitude and synchrony. Both increase supra-threshold crossings and co-activation across channels, which mechanically changes S, T and σ without any change in the internal coupling. The heavier tails during IPS (Fig. 4.12) are exactly this effect.
     - (iii) **Different epoch lengths.** Baseline is 1–5 min, while a pre-PPR train is at most 10 s, which biases fitted exponents and σ.
     - (iv) **σ estimator.** The conventional ratio is biased by subsampling (Wilting & Priesemann 2018) and by drive.
     - (v) **Very small groups.** p = 0.031 with W = 0 is the smallest two-sided p attainable with n = 6 pairs (n = 5 gives at best 0.0625), so the photosensitive-group sample must have been about 6, which does not match the 4 photosensitive rows of Table 4.1. n is not stated, and Ch. 6 and the appendix were not read.
   - *Addressed?* No. The toy-model validation uses the same mis-specified targets.
2. **"EEG features predict D" (tree r = 0.88, CV r = 0.61).**
   - *Objection:* 255 observations are participant × frequency × group. The 10-fold CV does not appear grouped by participant, so leakage is likely; t-SNE shows clustering by participant. In-sample tree fits are not evidence.
   - *Linear model:* R² = 0.14.
3. **Variance/ACFW and posterior synchrony as early-warning signals of the PPR (Ch. 3).**
   - Supported only for pre-PPR vs earlier epochs within GGE+PPR.
   - Group differences are confounded by comparing stimulated patients with resting controls from a different dataset, of different age, with a different amplifier.
   - Increased variance during IPS is expected from photic driving alone.
4. **Seizures and the PPR are low-dimensional, chaotic attractors (Ch. 5).**
   - D2 ≈ 2–3 and positive SDLE at small scales.
   - *Objection* (acknowledged by the author): filtered noise and 1/f processes give spurious D2 plateaus and positive finite-scale exponents.
   - There are no surrogate tests (IAAFT) for nonlinearity. 3 s windows give few points for D2 and SDLE.

## Limitations and criticisms (summary)
- **Stated by the author:** small and heterogeneous samples; ASMs not controlled; single white-light stimulus; no own baseline in Ch. 3; non-stationarity; n = 5 SOZ patients; one-channel anaesthesia data.
- **My own:**
  - exponent swap in the critical target (γ = 0.5);
  - κ redefined non-standardly;
  - no power-law fitting (Clauset) and no likelihood-ratio tests;
  - no surrogates;
  - conventional σ;
  - 1-sample bin at 256 Hz with no bin sweep;
  - size bounded by 15 channels (about 1 decade);
  - IPS-driven amplitude changes not separated from changes in critical dynamics;
  - CV not grouped by participant;
  - inconsistencies in Table 4.1 and in the retained-feature list;
  - WCM computed on raw EEG covariance, which is dominated by volume conduction and reference, is not Dahmen's λmax estimator;
  - no source-level analysis.

## Relevance to this project
- **This is the closest published analogue to our PS vs NPS IPS dataset** (adult photosensitive and non-photosensitive epilepsy with IPS, 10-20 EEG, avalanche plus feature approach, Maschke-style). It is the first thing a reviewer will compare us against.
- **Avalanche axis** (`avalanche_criticality/`):
  - *Threshold.* They use ±3 SD from the point where the z-distribution departs from the Gaussian, the same logic as our `binarization.divergence_threshold`. Our preliminary IPS thresholds were 1.5 SD (PS) and 2.0 SD (NPS). The difference matters; we should report a threshold sweep.
  - *Event definition.* They count every supra-threshold sample, which corresponds to our `mode="excursion"`. Our default `mode="peak"` follows Maschke and edgeofpy. State which one is used.
  - *Bin.* Their 4 ms bin is one sample at 256 Hz. Our `max_iei_s=0.008` and `branching_ratio_sweep` (4–18 ms) are better. Keep the IEI-based bin (`iei.robust_iei`).
  - *Exponents.* Use `power_law.fit_power_law` / `compare_all_distributions` (Clauset MLE, GOF, LR tests) and `third_exponent` / `dcc` with the **correct convention** (τ size, α duration, γ = (α − 1)/(τ − 1)). **Do not copy their γ = 0.5 target or their κ.** If a "distance to criticality" is wanted, use the DCC = |γ_pred − γ_fit| (Ma 2019 / Maschke 2024) rather than a distance to fixed theoretical values.
  - *σ.* Our `branching_ratio.py` implements the same conventional ratio ("bins"). Add the MR estimator and report relative changes only.
  - *Controls we should have and they lack:* matched-length baseline vs stimulation windows; phase-randomised or IAAFT surrogates per epoch; and a "photic-driving-only" control, e.g. notch- or regress-out the driving frequency and its harmonics, or compare with amplitude-matched surrogates. These separate entrainment from changes in criticality.
- **Synchrony axis** (`synchrony_criticality/`): their pair correlation function P_α = N·Var[Re Z(t)] is close to `kuramoto.metastability` / `kuramoto_order_parameter` (check the exact normalisation). Their posterior vs global Kuramoto R matches `regional.py`. PLV eigenvalue variance and dPTE modularity at the driving frequency are not in our repo; dPTE (Lobier 2014, Hillebrand 2016) could be added. Beware volume conduction: prefer lag-insensitive measures (`lag_insensitive.py`).
- **Chaos axis** (`edge_of_chaos/`): their WCM equals our `chaos_indexes.compute_covariance_width` (raw covariance). Our `compute_covariance_width_dahmen` / `lambda_from_width` is closer to Dahmen et al. 2019. Their unexpected sign for WCM supports keeping the Dahmen-style event-based version. SDLE and RQA are not in the repo; their SDLE settings (rescale to [0, 1]; shells at the 0.5th–10th distance percentiles; exclusion max(4τ, (m − 1)τ + 1); weighted collapse) are a ready recipe if we add SDLE, but surrogate testing is needed.
- **Power axis:** higher resting alpha and 6–23 Hz power in epilepsy creates a ceiling on relative driving responses. Normalise IPS responses to the person's own baseline and report absolute baseline power too. Their F/M indices (95th percentile of the first and last 5 s) are a cheap addition for PS vs NPS.
- **EEG constraints:** they also dropped Fp1, Fp2, T3, T4 (15 channels). We have about 19 channels and a 5-ICA-component reconstruction, which reduces the effective degrees of freedom further and caps avalanche size. Any channel-count-based S is very short-range. Compare results with and without the ICA reconstruction.

## Key equations / definitions
- F = (P_early − P_base)/P_base; M = (P_late − P_early)/(P_early − P_base), using the 95th percentile of narrowband power (Labecki).
- γ from ⟨S⟩(T) ∝ T^γ by OLS for 2 < T < 50. Stated relation γ = (α − 1)/(τ − 1) with an **incorrect** target of 0.5.
- κ (thesis version) = 1 + (1/m) Σ_i [⟨S⟩(T_i)/(c·T_i^0.5) − 1].
- σ = ⟨n(t+1)/n(t)⟩ within avalanches.
- D = √[(κ − 1)² + (γ − 0.5)² + (σ − 1)²].
- W = std(offdiag C)/mean(diag C); P_α = N·Var_t[Re Z(t)], with Z(t) = (1/N) Σ_j e^{iφ_j(t)}.
- Vλ = variance of the eigenvalues of the PLV matrix; dPTE_ij = PTE_ij/(PTE_ij + PTE_ji); weighted directed modularity with fixed communities.
- Embedding X(t) = [x(t), x(t + τ), …]; Grassberger-Procaccia C(r) ∝ r^D2; SDLE λ(ε_t) = (ln ε_{t+Δt} − ln ε_t)/Δt.

## Related papers cited that we should know
Author-year pairs come from the text; the reference list was not read, so the bracketed numbers could not all be resolved.
- Maschke et al. (2024, Commun Biol): EEG criticality, chaos (WCM) and complexity features predict PCI under anaesthesia. This is the template for the feature-to-criticality approach.
- Fontenele et al. 2019: criticality between cortical states; AIC comparisons and γ.
- Beggs & Plenz 2003: avalanche exponents (sizes 1.5, durations 2).
- Wilting & Priesemann 2019: reverberating regime; SOqC.
- Scheffer et al. 2009 (Nature): early-warning signals. Not resolvable; cited as [10].
- Maturana et al. 2020 (critical slowing in iEEG, seizure cycles): cited as [12], [13]; not resolvable.
- Parra & Kalitzin (2003): rPCI, harmonic phase clustering preceding the PPR.
- Porciatti et al. 2000: lack of contrast gain control in photosensitivity.
- Oppermann et al. 2024: bursty, non-stationary SSVEP responses.
- Labecki et al.: F and M indices.
- Siniatchkin et al.; Moeller et al. 2009; Vaudano et al.: PPR mechanisms and EEG-fMRI.
- Dahmen et al. 2019 (PNAS): covariance width and λmax, edge of chaos.
- Gao et al.: scale-dependent Lyapunov exponent.
- Sugihara et al. 2012: convergent cross mapping.
- Babloyantz & Destexhe 1986: seizure attractor, D2 ≈ 2.05.
- Lobier et al. 2014: phase transfer entropy.
- Casali et al. 2013: perturbational complexity index.
- Iasemidis; Lehnertz & Elger; Osorio: nonlinear seizure prediction and its failures.
