# Methods and documents: the 4-axis space (Power, Avalanches, Synchrony, Chaos)

Snapshot written 2026-12-10, after `git fetch origin`. Sources were read from the remote branches, not from a working copy.
Quotes and numbers are copied from the documents. Wording such as "[uncertain]" or "[not stated]" marks gaps.
Most source documents are in Italian. The translations here are mine; the numbers are unchanged.

Abbreviations: **MP** = methodology paper v4. **RD** = "Risposte_dubbi" (answers to the doubts about the paper). **AW** = axes-construction workflow (docx and HTML). **TG** = TrajPy guide. **CUE** = the "Code Update Explained" artifact. **OUT** = `Output_analisi_EEG_IPS.docx`.

---

## 1. How the 4 axes are defined and built

### 1.1 General recipe (MP §2, Figure 1; AW steps I–IV)
1. **Categories (I).** The literature on brain phase transitions gives three families:
   - synchronization (Kitzbichler 2009; di Santo 2018);
   - avalanches (Beggs & Plenz 2003; Shriki 2013);
   - chaos (Toker 2022; Dahmen 2019).

   **Power** is added as a fourth category, because most EEG studies use spectral statistics. It lets the user compare with that literature and validate the space. The framing frames for the categories are O'Byrne & Jerbi 2022, Muñoz 2018 and Tian et al. 2022.
2. **Indexes (II).** For each category, the indexes that are accepted and already used on EEG (MP §5–8; table in §1.3 below).
3. **Redundancy (III).** For each database and each axis, compute a correlation matrix between the indexes.
   - The threshold is left to the user. The suggestion is to **keep one index of each pair with |ρ| > 0.8**.
   - AW specifies **Spearman** correlation across subjects, computed separately for each database. Negative correlations also count (|ρ|).
   - Which index of a pair to keep: "preferably the one most used in the EEG literature or easiest to interpret".
4. **Axis (IV).** Run a PCA of the remaining indexes on the database. **PC1 is the axis.**
   - Before the PCA every index is **z-scored** (AW), so that no index dominates because of its units.
   - The PC1 loadings give the composition of the axis.
   - A subject's (or time window's) projection on PC1 is its score on the axis.
   - The **variance explained by PC1 is reported**.
5. **Sign / anchor of PC1.** No single rule has been fixed (see §7):
   - AW: "The sign of PC1 is fixed so that a higher score means more of the category."
   - TG §6.2: the sign is arbitrary. Orient each axis, "for example: positive = higher value of the index with the largest weight", and keep it fixed for all subjects.
   - Illustrative code in `docs/axes_workflow/make_figures.py`:
     - fig4 panel A sets the sign from the loading of the first index (`np.sign(V[0,-1])`);
     - panel B sets it from the sign of the sum of the loadings (`np.sign(V[:,0].sum())`).
6. **The space depends on the data (MP §2.1).** Two steps depend on the dataset: which indexes survive step III, and the PC1 weights. So two spaces built on different data do not share coordinates.
   - A space can be patient-specific (one EEG), group-based, or pooled across conditions.
   - A single-EEG space cannot be compared with other single-EEG spaces.
   - Pooled spaces risk confounds from task or preprocessing.
   - All recordings in one space must share the same preprocessing.
7. **Unit (MP §4).** The input is epochs × channels × samples per subject, in µV.
   - Each index is computed broadband and in the canonical bands: δ 1–4, θ 4–8, α 8–13, β 13–30, γ 30–45 Hz.
   - The subject value is the mean over channels.
   - Scores are given "per subject (or time window)".
8. **Which indexes enter an axis conditionally.** Indexes that presuppose a power law (avalanches, §7.3) and indexes sensitive to zero-lag mixing (synchrony, §6.3) enter the axes only if the user keeps them. **fE/I is never used to build the axes** (optional and interpretative).

### 1.2 Category definitions (MP §3, Figure 2; AW step I)
- **Power.** Classical spectral statistics. MP v4 says the low/high-frequency balance "also describes a transition of its own" (e.g. deep sleep or anaesthesia vs active wakefulness), and the aperiodic exponent summarises it.
  - AW instead says: "**Not a phase transition**: reference axis built from the classic spectral EEG statistics". This is an inconsistency between the documents (§7).
- **Synchronization.** Transition from asynchronous to synchronous oscillations. The control parameter is the coupling K. Near K_c synchrony fluctuates the most, which is called metastability.
- **Avalanches.** Sizes and durations follow power laws at criticality. The control parameter is the branching ratio σ (σ = 1 critical).
- **Chaos.** Ordered vs chaotic dynamics. The edge of chaos is where the largest Lyapunov exponent crosses 0. The control parameter is the gain or spectral radius g (AW).
- **Framing.** The framework is driven by dynamical phase transitions, not by criticality itself. Criticality is "a hypothesis to be tested … not a premise".
- **Aim.** MP §1 calls this a descriptive tool. It does not set out to confirm or reject theories. Example given: epilepsy is "clearly supercritical in the avalanche picture", while meditation and psychedelics may be better captured on the chaos axis.

### 1.3 Indexes per axis (MP Table 1, with AW's literature table)

| Axis | Indexes (MP v4 Table 1) | Extras / differences in AW |
|---|---|---|
| Power | absolute, relative and log band power; broadband SNR (dB, vs 55–70 Hz floor); aperiodic exponent (**knee** mode) and alpha peak; amplitude stats, variance, ACFW, stationarity | AW also lists **median frequency (SEF50, Rampil 1998)** ⚑. AW does not list SNR, amplitude stats or ACFW. |
| Synchronization | Kuramoto GS, metastability; PC, PLV, PPC (zero-lag-sensitive); PLI, wPLI, dwPLI, iCOH (zero-lag-insensitive) | — |
| Avalanches | counts and descriptives; τ, α; 1/(σνz), DCC; branching ratio σ (vs bin); Fano factor, FF(W) slopes; repertoire, diversity | ⚑ (EEG use still to be verified) on σ, repertoire, Fano |
| Chaos | 0-1 test K; λ_max (covariance width); LZC, Katz FD, Rényi H₂, MSE; entropy production; DFA α; aperiodic exponent (**fixed** mode, 2–40 Hz); fE/I (optional, not in the axes) | AW labels λmax "largest eigenvalue / Lyapunov" ⚑ (MP insists it is *not* the Lyapunov exponent). ⚑ also on Katz, Rényi, EP. |

The ⚑ flags in AW mean "EEG use still to be verified before citing". The EEG/MEG reference is "to be found" for: Fano factor, λmax, Rényi, entropy production.

### 1.4 Related uses of "axes" elsewhere in the project
- **Riassunto per Aya** (ayahuasca dataset, §5):
  - 52 indexes per participant, from the signal averaged over 16 electrodes and then over time.
  - Two state spaces, "both built on the first component": one per participant and one collective. Their axes do not coincide.
  - Comparing them requires projecting the individual data into the collective space, or aligning the spaces.
  - The explained variance must always be reported.
- **PPR 4D topography demo** (`ppr_topo4d_DEMO_simulato.html`). Each head is one axis, built only from **local** measures (per electrode or per electrode pair). The "axis" colour is the mean z of the axis measures. Each z is computed against the "pre 2" window: (value − mean_pre2) / SD_pre2, with the SD floored at 1/4 of the SD over the whole segment. Measures per axis:
  - Power: SEF50 of the 1–45 Hz spectrum.
  - Synchrony: wPLI in the chosen band, plus photic driving (SNR at f and 2f).
  - Chaos: LZC divided by LZC of phase-randomised surrogates with the same spectrum, "so it does not repeat the Power axis".
  - Avalanches: event rate, share of avalanches starting at the electrode, and mean number of electrodes recruited by those avalanches.
  - Global indexes have no topography: σ, repertoire, power-law exponents, metastability, 0-1 test, λmax.

---

## 2. Methods per axis as written in the methodology paper (v4), with the answers to the doubts

### 2.0 Shared conventions (MP §4)
- **Preprocessing** is left to the user and is not part of the tool. The examples use EEGLAB.
- **Band-pass for chaos and synchrony:** 4th-order Butterworth, second-order sections, forward and backward (zero phase) (Widmann 2015).
  - Then the Hilbert analytic signal: a(t) = x(t) + i·H[x](t) = A(t)e^{iφ(t)}.
  - **1 s is trimmed at each edge.**
  - Broadband for chaos and synchrony is **1–45 Hz**.
  - The α band in Figure 3 is only illustrative (RD #2). The code computes broadband plus each band (`config_chaos.py`: BROADBAND = 1–45 Hz, SIGNAL_BANDS).
- **Avalanches use a different filter:** zero-phase FIR with MNE defaults, broadband **1–40 Hz** (as in Maschke 2024). The whole epoch is kept.
- **Concatenation.** DFA, the 0-1 test and fE/I are computed on concatenated epochs.
  - Each epoch is filtered, then 1 s is trimmed at each side, then the epochs are joined with **no taper and no boundary filter**.
  - So a one-sample discontinuity remains at every junction.
  - The user can switch concatenation off (`CONCATENATE_EPOCHS = True`, `EDGE_TRIM_S = 1`).
- **Group statistics:**
  - Mann-Whitney U (Kruskal-Wallis for more than two groups) with Benjamini-Hochberg FDR.
  - A "family" = the tests that answer one question and are read together (Bender & Lange 2001). Examples: all indexes within a band; all time bins of one estimator; all channels of a topography.
  - Exact p is reported, both uncorrected and FDR-corrected.

### 2.1 Power (MP §5)
- **PSD:** Welch with a **Hann** window (Harris 1978).
  - By default **one segment = the whole epoch** (resolution 1/T Hz), then the mean over epochs per channel.
  - Formula: P̂(f) = (1/K) Σ_k |Σ_t w(t) x_k(t) e^{−i2πft}|² / (f_s Σ_t w(t)²).
  - With 12 s IPS epochs the resolution is 0.083 Hz (OUT).
- **Band power:** trapezoidal integration of the PSD; relative power = band / 1–45 Hz total. Absolute power is roughly log-normal (Gasser 1982), so use log or relative power.
- **Broadband SNR:** mean PSD 1–45 Hz over mean PSD 55–70 Hz, in dB. It is a quality index, not a neural one (with 60 Hz mains the noise band must be moved).
  - The analysis stops at 45 Hz because of muscle contamination.
  - Below 1 Hz, drifts dominate.
- **Aperiodic (FOOOF/specparam) in knee mode on 2–40 Hz:**
  - log₁₀P(f) = b − log₁₀(k + f^χ) + Σ G_n(f), with f_knee = k^{1/χ}.
  - Fit quality (r², error) must be checked. OUT: r² below ~0.9 is unreliable.
  - IAF and alpha power = the largest peak in 8–13 Hz, or missing if there is none.
- **Amplitude distribution:** RMS, SD, skewness, excess kurtosis γ₂, fraction beyond 3 SD (0.0027 for a Gaussian), and the KS distance D to a Gaussian. These are read as effect sizes.
- **Variance** per epoch and channel (with its CV across epochs). **ACFW = 2τ₀.₅** (Honey 2012; Golesorkhi 2021).
- **Stationarity (§5.1):** Reverse Arrangement Test on the variance of **20 segments** per epoch (Bendat & Piersol).
  - About 5% of epochs are flagged by chance. Without a trend, A has mean 95 and SD ≈ 15.4 (OUT).
  - Sensitivity of indexes to non-stationarity:
    - most sensitive: DFA, fE/I, 0-1 test, long-window Fano slope, large-scale MSE;
    - moderately sensitive: avalanche counts and sizes, σ, λmax, Welch;
    - least sensitive: phase synchrony, LZC, Katz, Rényi.
  - The user decides whether to include or exclude; the choice must be declared.
- **Quality checks (not axis indexes):**
  - Leave-one-subject-out on the group PSD: flag if robust z > 3 **and** mean change ≥ 0.5 dB.
  - Permutation KS test across subjects (5000 permutations in OUT).
- **RD #5** explains Welch and Hann (in Italian). **RD #6:** 2–40 vs 1–45 Hz is reasonable. Keep 1–45 as the "analysed band" and 2–40 as the "fit band". Optional robustness check on 3–30 Hz. Code unchanged.
- **RD #7 (knee vs fixed):**
  - `descriptive_analysis/spectral.py` uses knee mode (power axis).
  - `edge_of_chaos/config_chaos.py` uses `APERIODIC_MODE='fixed'` (chaos axis).
  - With a knee, the fixed-mode slope is lower (example: 1.80 vs 2.2).
  - RD calls this "the most fragile point". Options:
    - (a) keep the exponent only in power;
    - (b) keep it only in chaos and leave power with offset and alpha peak;
    - (c) keep both and check redundancy.
  - **RD's preference: (b).**

### 2.2 Synchronization (MP §6)
- All indexes use the instantaneous phase of the band-passed signal.
- **Zero-lag-sensitive family:**
  - Kuramoto R(t) = |(1/N)Σ e^{iφ_j(t)}|. GS = mean of R; metastability M = SD of R, within epochs.
  - GS ≈ √(π/4N) for random phases. Use it only for relative comparisons.
  - GS and M are also normalised by **20 circular-shift surrogates**.
  - Phase coherence PC_ij = |⟨e^{i(φi−φj)}⟩_t|, averaged per epoch, then over pairs and as node strength.
  - PLV across epochs. Since E[PLV²] = 1/M, use the unbiased **PPC = (M·PLV² − 1)/(M − 1)**.
- **Zero-lag-insensitive family** (cross-spectrum S_ij = z_i z̄_j):
  - PLI = |⟨sign Im S⟩|;
  - wPLI = |⟨Im S⟩|/⟨|Im S|⟩;
  - dwPLI (can be slightly negative);
  - iCOH = |Im⟨S⟩|/√(⟨|z_i|²⟩⟨|z_j|²⟩).
- **Which family to keep (§6.3).** Keep both when mixing is limited. Keep only the insensitive family with strong mixing: few sensor channels, common reference, or **channels rebuilt from a few components** (the IPS 5-component data). A difference only in the sensitive family = a possible mixing effect.
- **Regional synchrony.** The chance level of R depends on the number of oscillators (2/π ≈ 0.64 for two regional phases). Never compare across regions of different size.
- **RD #15 (circular shift).** Each channel is rotated by a different random lag (`kuramoto.circular_shift_surrogate`), 20 times. The normalised GS and M = true value / surrogate value.
- **Code note (not in MP)** [from the README on `origin/data/5compo-input`]: since 2026-11-02, PLI/wPLI/dwPLI/iCOH come from **multitaper cross-spectra averaged across epochs** (`cross_spectral.py`). The Hilbert-sample version (`lag_insensitive.py`) is kept for comparison. MP v4 describes the Hilbert version (S_ij(t)). See §7.

### 2.3 Avalanches (MP §7)
**Fixed order of the analysis:**
1. detect the avalanches;
2. run the goodness-of-fit test (Clauset);
3. the user decides whether to keep the power-law-dependent indexes;
4. compute the power-law-independent indexes in any case.

**Detection (§7.1):**
1. **Filter:** FIR, 1–40 Hz plus the bands.
2. **Z-score per channel**, using μ and σ over all epochs of that channel.
3. **Threshold θ.**
   - The group density = the mean of the subject densities, with a **95% bootstrap CI across subjects**.
   - A Gaussian with free μ and σ is fitted by least squares.
   - On each side, θ = the first value **beyond 1 SD** where the Gaussian falls below the CI for **≥ 3 consecutive bins**.
   - θ = ½(z⁺_div + |z⁻_div|).
   - The principle follows Shriki 2013 and Maschke 2024 (Fig. 3); "the bootstrap rule is our implementation".
   - θ can be set per group or per group × band; the band-wise divergence point is always recomputed as a check.
   - RD #9 details: 2000 resamplings of subjects (example "12 su 12"); 2.5–97.5 percentiles; min_run = 3, because with ~200 bins 5% would fall outside by chance. OUT: histogram from −6 to +6 SD with 200 bins.
4. **Events.** Excursions above +θ and below −θ are treated separately; each gives one event at the sample of max |z|. A direct crossing from +θ to −θ gives 2 events. (The alternative, Sorrentino 2021, where every supra-threshold sample is active, is not used.)
5. **Time bin Δt.** Three approaches:
   - (i) **mean IEI** of the pooled events (Beggs & Plenz), the reference definition;
   - (ii) **intra-avalanche IEI**: a 2-Gaussian mixture on log₁₀ IEI, crossing point; accepted if **Ashman's D = √2|μ₁−μ₂|/√(σ₁²+σ₂²) ≥ 2**; otherwise the valley of the smoothed histogram; as a last resort **median × 5**. Δt = the mean of the intervals below the cut;
   - (iii) **robustness over a set of bins (suggested)**: e.g. (i), (ii), plus **4, 8 (Maschke), 20 ms**. Keep only the conclusions that hold across them.
   - The same Δt must be used for all compared groups.
   - **RD #10:** factor 5 is arbitrary (`iei.py`, `IEI_FALLBACK_FACTOR = 5`). Flag `method='fallback'`, or drop it and use the mean IEI. **CUE:** the IEI analysis is "currently disabled in the IPS scripts (commit 0b7d27c)".
6. **Avalanches.**
   - Events within L = round(Δt·f_s) samples belong to the same avalanche.
   - S = number of events; T = ⌈(e − s + 1)/L⌉ bins; pattern = channels with at least one event.
   - Avalanches do not cross epochs, and are discarded if they touch the first or last sample of an epoch.
- **Counts and descriptives:** number, rate per second, mean and max S and T. They depend on θ, Δt and the number of channels.

**Is it a power law? (§7.2):**
- **Discrete MLE:** p(x) = x^{−a}/ζ(a, x_min) (Hurwitz zeta), log L = −aΣ ln x_i − n ln ζ(a, x_min). Never least squares.
- **Goodness of fit:** KS D, with a **semiparametric bootstrap p**.
  - **p ≥ 0.1 = plausible, not proven.**
  - **100 replicas** give ±0.05 precision (this is the code default); 1000–2500 are advised for final results.
  - At least **30 avalanches** are required.
  - RD #11: with x_min = minimum (the code default) the bootstrap is purely parametric.
- **x_min:** the default is the **minimum of the data** (as Maschke 2024). The Clauset KS-minimising x_min is always computed as well.
- **Power-law range:** the widest [x_min, x_max] where a truncated power law is not rejected (p ≥ 0.1, at least ½ decade and 30 avalanches). It gives the decades, the cutoff and the % of avalanches inside (Marshall 2016). Less than ~1 decade = weak evidence. A power law with exponential cutoff is also fitted.
- **Alternative distributions:** exponential, log-normal, stretched exponential, truncated PL.
  - **Vuong** normalised LLR for non-nested pairs: R = Σ(ℓ⁽¹⁾−ℓ⁽²⁾)/(√n·sd), p = erfc(|R|/√2).
  - **χ² test** for nested pairs (RD #13: 2Δℓ ~ χ²(1); nested pairs PL/TPL, exp/TPL, exp/stretched exp, in `compare_all_distributions`).
  - Best model = the simplest one never beaten, with a confidence label: strong / moderate / ambiguous.
  - Maschke 2024 and "the example dataset of Section 11" prefer the **truncated PL** in most subjects.
- **Log-log descriptors:** MSE, reduced χ² on 20 log bins, and the Spearman correlation of residuals vs log x. They complement Clauset and never replace it.
- **User's choice (§7.3):**
  - Criteria: Clauset p ≥ 0.1, % in range (e.g. > 50%), number of decades, best model.
  - "**Rigorous**" exponents = the power-law range contains more than 50% of the avalanches.
  - Keeping non-plausible subjects must be declared.

**Indexes that presuppose a power law (§7.4).** They are taken from the fit step in 3 versions: x_min = minimum, Clauset x_min, power-law range.
- τ and α. Mean-field values: τ ≈ 1.5, α ≈ 2.
- Third exponent 1/(σνz): OLS of log⟨S⟩ vs log T over the power-law durations (at least 3 distinct durations), with r² reported. Expected ≈ 2.
- **DCC = |(α−1)/(τ−1) − 1/(σνz)|** (Sethna 2001; Ma 2019).
  - Unstable as τ → 1.
  - A signed DCC (to talk of sub- or supercritical) is an extra choice that must be declared.
  - Figure 9 fits start at 10 events or bins.

**Indexes that do not presuppose a power law (§7.5):**
- **Branching ratio.**
  - σ_bins = ⟨n(t+1)/n(t)⟩ over a global grid with n(t) > 0 (edgeofpy/Maschke).
  - σ_geom: the geometric mean within each avalanche, then across avalanches (Sorrentino 2021).
  - The **ancestors/descendants estimator (Beggs & Plenz) is not used for the axes**.
  - σ grows with the bin, so it is computed **over bins 4 to 35 ms** and reported as a function of the bin. It is biased down by subsampling.
  - Figure 10 example: σ_bins = 0.78, σ_geom = 0.84.
- **Fano factor:** FF = Var/E of event counts per bin.
  - The FF(W) curve uses **15 log-spaced windows**, fitted with 1 slope and with 2 slopes plus a break W₀ (y = a + b₁x + b₂ max(x−x₀, 0)).
  - **ΔBIC > 6 = strong evidence for 2 regimes.**
  - A steep segment means either long-range correlations or rate non-stationarity. To tell them apart, shuffle within blocks of W₀.
- **Repertoire:** unique patterns per second and per avalanche.
  - Diversity = median normalised Hamming distance.
  - Overlap between groups = Jaccard index.
  - Figure 12: 19 channels; P1 and P2 differ in 9/19 electrodes (d_H = 0.47).
- **Amplitude scaling control:** Clauset fit on |z| of random samples, without a threshold. It tests whether the avalanche scaling is just inherited from the amplitude distribution.

### 2.4 Chaos (MP §8)
Computed broadband (1–45 Hz) and per band.
- **0-1 test K:**
  - p + iq = Σ x_j e^{ijc}.
  - K = the median over **1000 values of c in (π/5, 4π/5)**.
  - As in Toker 2022: low-pass, reduce to local min/max, rescale.
  - The low-pass cutoff must be declared, because coloured noise and oversampling bias K.
- **λ_max (Dahmen 2019, "second type of criticality"):**
  - w = SD(C_ij, i≠j)/mean(C_ii); **λ_max = √(1 − √(1/(1+N w²)))**.
  - Covariances are integrated over **1 s windows on the amplitude envelope or on binarized events**, because on band-passed signals the integrated covariance vanishes.
  - Not the Lyapunov exponent λ₁ (Rosenstein), which is available per channel but not in the axis.
  - Exploratory: depends on N, montage and reference; not validated on scalp EEG.
- **LZC (LZ76):** binarized around the median; LZC = c(n) log₂ n / n.
- **Katz FD** = log(L/a)/log(d/a).
- **Rényi H₂** on 16 amplitude bins.
- **MSE:** SampEn with m = 2, r = 0.15 SD; scales 1–20; index = the mean over scales; the curve is tested scale by scale.
- **Entropy production:** **8 k-means states** of the channel vectors; EP = Σ P_ij ln(P_ij/P_ji) at a **10 ms lag** (Lynn 2021). Biased upward with finite data.
  - RD #16: 8 is arbitrary, with no source. Proposal: robustness check with 4 and 16 states.
- **DFA** on the amplitude envelope, windows **1–10 s**. α = 0.5 uncorrelated; 0.5–1 LRTC. The signal must be at least 10× the largest window.
- **fE/I** = 1 − r(wnF, wAmp) (Bruining 2020). Defined only if DFA α > 0.6. Optional and **not used to build the axes**. RD: fE/I windows of 5 s.
- **Aperiodic exponent, fixed mode, 2–40 Hz, broadband only.** Not interchangeable with the knee exponent.
- **RD #14** gives child-level explanations with figures: 0-1 = "drunk walk vs walking in a circle"; λmax = "a class where some pairs talk a lot"; LZ; DFA; fE/I; aperiodic.
- **RD #3 (no boundary filter).** Proposals:
  - (a) remove each epoch's mean before concatenating;
  - (b) a 50 ms Tukey taper at each junction;
  - (c) discard DFA windows that contain a junction.
  - **(a)+(c) recommended.**

### 2.5 Answers to the other doubts (RD; a separate document, "nothing below was added to the paper")
- **#1 FIR vs IIR.** Not an error, but two filters is one more thing to justify. Proposal: use the same Butterworth SOS for the avalanches.
- **#4 FDR.** Keep BH, and:
  - (1) state the question and family in each caption;
  - (2) for the main axis results (4 axes × bands), correct over the whole set;
  - (3) for curves (σ vs bin, FF(W), MSE per scale), use a permutation test on the max instead of BH bin by bin (needs a code change).
  - Weak point: correcting within a band but not across 6 bands (broadband + 5).
- **#8 1–40 vs 1–45.** The only reason is comparability with Maschke (`config_ips_avalan.py`, BANDS). Weak justification. Proposal: 1–45 everywhere, plus 1–40 as a robustness check.
- **#12 Vuong.** Explanation only.

---

## 3. Trajectory analysis (TrajPy guide, traj4d.py)

**Source.** `docs/Guida_TrajPy.docx`, generated from `docs/guida_trajpy_src/`: `build_doc.js`, `section6.js`, `make_figs.py`, `make_figs_4d.py`, `traj4d.py`. Branch `claude/admiring-fermi-fajclz`, last commit cdbfa67, 2026-12-10. Written in Italian and based on **trajpy 1.4.4** source code. Numbers were checked on simulated Brownian motion (40 reps, 300 points).

**What a trajectory is.** The sequence of (P, A, S, C) points computed on successive windows: for example sliding windows around a PPR onset (as in ppr_topo4d), or a subject's successive epochs.

### 3.1 trajpy indexes and the bugs found
`compute_features()` returns 9 values: α, MSD ratio, fractal dim, anisotropy, kurtosis, straightness, gaussianity, efficiency, diffusivity.
- **MSD and α.**
  - `msd_ensemble_averaged_` is in fact |r(t) − r(0)|² on one trajectory. α is fitted on it, using times (not lags), and rounded to 2 decimals.
  - `msd_time_averaged_` divides by (N·d − τ + 1).
  - Check: trajpy α = 0.98 ± 0.33 on 4D Brownian, 300 points; TAMSD on the first 30 lags gives 1.00 ± 0.07.
  - Use only the first ~10–25% of lags.
- **MSD ratio** = MSD(τ₁)/MSD(τ₂) − τ₁/τ₂, with τ₁ = 2, τ₂ = 10 fixed.
- **VACF and Green–Kubo D: wrong.**
  - The VACF is cumulative.
  - D (true value 0.5) comes out as 0.57 ± 2.32 in 2D and 0.96 ± 1.97 in 4D.
  - Use D = MSD(Δt)/(2dΔt), which gives 0.499 ± 0.020.
- **Spectrum:** the mean is not removed, and it returns one dominant frequency per axis.
- **Katz fractal dimension.** D_f = log N/(log N + log(d_max/L)).
  - Uses N × d and rounds coordinates to 2 decimals.
  - Memory O(N²).
  - Not bounded to [1, d] (the confined example gives 2.8).
- **Gyration tensor.** trajpy uses √|T/(N·d)| element-wise with `eig`: complex, and possibly negative, eigenvalues (2 of 40 in 4D).
- **Anisotropy.** A² = 1 − 3(λ₁λ₂ + …)/(Σλ)² uses only 3 eigenvalues, so it is wrong in 4D.
  - General formula: A = d/(d−1)·Σ(λ_i − λ̄)²/(Σλ)².
  - Asymmetry works in 2D only.
- **Kurtosis on e₁** (K = 3 Gaussian, ≈ 1.8 uniform). It is not excess kurtosis, while `velocity_description_` uses excess kurtosis.
- **Straightness and efficiency:** correct, but depend on N (S ~ 1/√N).
- **Gaussianity.** g = (d/3)⟨ΣΔx⁴⟩/⟨ΣΔx²⟩² − 1. trajpy's `moment_` multiplies by d, giving −0.50 (2D) and −0.87 (4D) on Brownian motion instead of 0. The corrected formula gives −0.01 ± 0.05.
- **Confinement probability:** returns 1 − P and ignores the trajectory. Not useful.

### 3.2 Use in the 4D space (TG §6)
- **"Noisy" ≠ "unreliable."** Unreliable = code bugs. Noisy = few independent points.
  - Noise depends on N, not on d. More axes make the estimates *less* noisy.
  - SD of α (true value 1):

    | N | 1 axis | 2 axes | 4 axes |
    |---|---|---|---|
    | 30 | 0.27 | 0.19 | 0.13 |
    | 100 | 0.16 | 0.11 | 0.07 |
    | 300 | 0.13 | 0.09 | 0.06 |

  - Reference values for Brownian motion with N = 300: Katz FD ≈ 1.67 (1D), 1.77 (2D), 1.87 (4D); anisotropy ≈ 0.39 in both 2D and 4D. Straightness ≈ 0.10 (N = 100) and 0.06 (N = 300).
- **Independent points.** N_eff ≈ segment length / window length. Example: 10 s with 2 s windows every 0.1 s gives 81 points but only ~5 independent.
  - The Avalanche axis (σ, power law) and the Chaos axis (λmax, 0-1 test) need long windows, so they limit N for the whole trajectory.
- **Overlapping windows** act as a moving average. Below the window length: MSD ~ τ² (fake α ≈ 2), positive VACF, spectrum cut above 1/window. Use non-overlapping windows, or only lags ≥ the window length.
- **Estimation noise:** MSD(τ) ≈ 2dDτ^α + 2dσ². This lowers α (1.04 → 0.67 → 0.18 in Figure 14) and makes the lag-1 VACF negative. Fit with an offset term, or estimate σ² from the baseline.
- **Axis scaling.** The PC1 scores have different variances (λ₁). **Z-score each axis on a common reference** before computing distances: either all windows of all subjects, or each subject's pre-stimulus baseline.
- **PC1 sign.** Orient each axis and keep it fixed. Sign-invariant: MSD, R_g, anisotropy, straightness, kurtosis, gaussianity. Sign-dependent: mean velocity, eigenvector direction, drift.
- **Correlated axes.** If |ρ| > 0.8 between two axes over time, the space is effectively 3D. The **participation ratio PR = (Σλ)²/Σλ²** (from 1 to 4) measures this.
- **Meaning of each index in P–A–S–C (§6.3):**
  - MSD (4D and per axis);
  - α: < 1 trapped near an attractor; ≈ 1 random; > 1 systematic drift, e.g. approaching a PPR;
  - D (z²/s);
  - R_g;
  - **gyration eigenvectors**, called "the most informative index for your project": they show how the dimensions are coupled within a subject;
  - anisotropy and PR (Brownian 4D gives ≈ 0.39, so compare with surrogates);
  - kurtosis on e₁: 1.5–2 = bimodal (two regimes, e.g. before and during a PPR); 3 = Gaussian; > 3 = rare excursions;
  - straightness (does the trajectory head straight to the PPR region?);
  - gaussianity per axis (sudden jumps);
  - VACF and spectrum per axis.
- **When to reduce dimensions (§6.4).** For interpretation, not to reduce noise:
  - to know which axis changes;
  - when the axes have different α;
  - when one axis is much noisier (compare the lag-1 MSD step);
  - when axes are redundant;
  - for hypotheses about a pair of axes (Avalanches–Synchrony, di Santo 2018). Here use `avalanches_dynamics/state_space.py` for the drift field and fixed points;
  - for plotting.

  Do not reduce when interested in R_g, eigenvectors, anisotropy or PR.
- **Recommended procedure (§6.5):**
  1. Compute the 4 PC1s on windows with a constant step, preferably non-overlapping. Record the window length and step.
  2. Orient the signs and z-score on a common reference.
  3. Check the correlations between axes and the PR.
  4. Compute the 4D and per-axis indexes with the Appendix A functions, **not trajpy**.
  5. Estimate the noise per axis and use lags ≥ the window length.
  6. Compare shape indexes against surrogates that **permute the steps independently on each axis** (200 surrogates in the example).
  7. Summarise per subject (median) and compare groups with Mann-Whitney + FDR.
- **Visualisation (§6.6):** 3 axes plus colour for the 4th (or colour = time); the 6 pairwise planes; per-axis MSD plus eigenvalues.
- **traj4d.py (Appendix A).** Corrected NumPy functions: `tamsd`, `alpha_and_D` (lags 1..max(4, n//10)), `gyration` (np.cov with bias, eigh), `anisotropy`, `kurtosis_main_axis`, `gaussianity`, `straightness`, `efficiency`, `katz_fd`, `all_indices`, `participation_ratio`, `zscore_axes`, `per_axis`, `shuffled_surrogate`. Verified on 50 4D Brownian trajectories of 300 points: α = 0.98 ± 0.06; D = 0.497 ± 0.019; gaussianity = −0.01 ± 0.05.
- **Other trajectory machinery** (from CUE, the code descriptions):
  - `avalanches_dynamics/state_space.py`: within-avalanche trajectories via PCA to 2D; drift field (first Kramers-Moyal coefficient); fixed points; max eigenvalue of a linear fit.
  - `transitions.py`: K k-means states of the patterns with common centroids, transition matrix, memory as mutual information vs shuffled sequences.
  - `patterns.py`: MDS on Hamming distance, PCA of patterns, participation ratio.
- **`ms_dynamics` / `fast_dynamics`: not mentioned** in any of the documents read here.
- **Aya summary §5:**
  - Attractor = a region revisited more than in surrogates (shuffled time order).
  - Reliability: within subject (split-half, epochs) vs across subjects.
  - Trajectories inherit the dependence on which space they are in.

---

## 4. Datasets and the results or claims stated in the documents

### 4.1 Photosensitivity / IPS (PS vs NPS)
- **Data** (CUE, OUT, PPR plan):
  - photosensitive (PS, red) vs non-photosensitive (NPS, blue) patients under intermittent photic stimulation;
  - "dataset con 5 componenti per soggetto": channels reconstructed from 5 ICA components;
  - EEGLAB .set files; bands δ–γ up to 45 Hz;
  - event labels such as "22 Hz/Olhos abertos" (Portuguese);
  - ROI option: extended visual ROI (O1, O2, P3, P4, Pz, T5, T6). OUT mentions a "ROI attuale con 21 canali" (current ROI with 21 channels);
  - 19–24 channels;
  - epochs of 12 s; for stationarity, eyes open 1–6 s and eyes closed 6–11 s.
- **Group size:**
  - PPR plan: "about 15 photosensitive (generalised and occipital) patients", plus an NPS group with other pathologies.
  - OUT example: "6 + 6 subjects" (minimum permutation p ≈ 0.002).
  - RD bootstrap example: "12 of 12".
  - **The "n = 18 vs 20" caveat does not appear in any document read here** [could not verify].
- **Major caveat (Aya summary, Part 2 §4).** "The PS/NPS split was not correct." All group comparisons must be redone with the new classification.
  - Subject-level indexes can be reused.
  - Earlier group results must **not be cited** until confirmed.
  - The classification criterion must be fixed beforehand.
- **Pipeline outputs (OUT, October 2026):**
  - MAIN_IPS.py and plot_ips.py produce 13 figures (fig1–fig14; fig7 was removed), 2 HTML pages, `risultati_eeg.xlsx` with 13 sheets, `results.pkl`, and console printouts.
  - Narrow-band SNR = the stimulus bin / the mean of bins 0.3–1.5 Hz away on both sides (dB). It requires f + 1.5 ≤ 45.
  - Gaussian reference: beyond ±1 SD 31.7%, ±1.5 13.4%, ±2 4.55%, ±3 0.27%, ±4 0.0063%, ±5 0.00006%.
- **Results:** no numerical PS vs NPS results are stated in these documents. The MP example section (§11) is "to be written". MP §7.2 claims the example dataset prefers the truncated PL in most subjects.

### 4.2 Ayahuasca vs placebo (Santo Daime)
- **Data** (`config_aya.py` on `origin/data/5compo-input`):
  - 16 channels, 250 Hz, 5 s epochs, eyes-closed rest or meditation;
  - PRE 6 min; DURING 60 min split into 0–20, 20–40 and 40–60 slots (central window 27–33 min); POST 6 min;
  - each participant did the ceremony twice, once with ayahuasca (AYA) and once with placebo (PLA).
  - Analyses: intra-condition slots; pre/during/post; rest vs aya vs placebo, where the rest is a random 50/50 draw of one of the two pre recordings.
- **Aya summary, Part 1:**
  - 52 indexes per participant (avalanches, synchrony, edge of chaos, spectral/descriptive), from the 16-electrode average and the time average.
  - Topology per electrode: 16 electrodes give coarse maps; FDR is also applied over electrodes.
  - Redundancy: "correlation is not identity". Redundancy must be checked at the level at which the index is used.
  - Single-participant and collective spaces on PC1.
  - Trajectories and attractors.
- **No numerical results are stated.**

---

## 5. PPR phase-transition plan and the Aya research questions

### 5.1 `PPR_transizione_di_fase_piano.docx`
Summary of the 25 Nov 2026 discussion.
- **Goal:** move from describing the indexes to a spatio-temporal, causal account of the PPR.
  - Stimulation = a controlled perturbation. Flash frequency and eye closure are the control parameters; the PPR is the transition.
- **Questions:**
  - D1: why is the PPR generalised and not only occipital (sometimes with a larger effect on motor cortex)?
  - D2: why is it occipital at 5–8 Hz but generalised at ~20 Hz?
  - D3: what is the mechanism?
  - D4: what changes at flash onset, and is the baseline PS EEG different from NPS?
- **Literature (to keep in mind, neither confirm nor refute):**
  - Moeller 2009 and 2012: O → P → F propagation; thalamus only in tonic-clonic seizures.
  - Strigaro 2015; Vaudano 2017; Varotto 2011; Timar 2025.
  - Mukundan 2014: driving below 9 Hz is occipital, above 9 Hz parieto-central.
  - Clinical provocation peak at 14–18 Hz.
  - Lopes da Silva 2003 ("Model III", bistable); Parra 2003 (gamma phase clustering); Vranic-Peters 2024 (critical slowing down); Benedetto 2026.
- **Hypotheses:**
  - Resonance: natural frequency ~10 Hz occipital, ~20 Hz parieto-motor.
  - H1: cortical propagation (lags of tens of ms, O → C).
  - H2: thalamic driver (near-simultaneous onset, zero-lag synchrony).
  - H3: local motor hyperexcitability.
  - Bifurcation vs noise-induced jump: early-warning signs (variance, autocorrelation, DFA rising, λ → 0) mean a drift towards the critical point; no signs mean a noise-induced jump.
- **Contrasts:**
  - same frequency, PPR vs no PPR, same patient, same latency;
  - pre-flash vs flash;
  - PS vs NPS;
  - occipital vs generalised;
  - double alignment: to PPR onset and to eye closure.
- **Methodological cautions:**
  - use the **full-rank** preprocessed EEG (not the 5-component version), with CSD/Laplacian;
  - mark onsets independently of the indexes;
  - after onset the spike-wave inflates every index, so the information is before onset and in the first 100–300 ms;
  - σ, DFA, power law and λmax cannot be estimated on 1 s windows; check bias with surrogates;
  - spatio-temporal cluster tests, an a-priori index set and mixed models (~15 subjects).
- **Steps:**
  - 0: data (PPR marking, full-rank EEG, flash and eye-closure timing);
  - 1: pilot on one patient, with 4 topographies per axis over time plus a 4D trajectory per electrode and region;
  - 2: all patients, aligned, with videos and cluster tests;
  - 3: frequency × electrode tuning curves and early-warning signs;
  - 4: directed flow (spectral Granger / time-varying PDC) for H1–H3;
  - 5: PS vs NPS baseline;
  - 6 (optional): network neural-mass model (GABA-A/B, E/I, thalamocortical).
- **Open:** who marks the PPRs and with what criterion; how many patients have PPR and no-PPR epochs at the same frequency; epoch structure; clinical information.
- **Implemented demo:** `ppr_topo4d_DEMO_simulato.html` (simulated data; see §1.4).
  - Coherence: wPLI in flash ± 1.5 Hz and 2f ± 1.5 Hz bands, or fixed bands; 2 s windows.
  - Chance level = wPLI between independent noise channels (e.g. 2 s window, 3 Hz band: mean ≈ 0.45). Lines drawn above the 99th percentile.
  - Colour = (wPLI − surrogate mean)/(1 − surrogate mean).
  - Time-shifted surrogates are deliberately not used, because of periodic driving.

### 5.2 Riassunto per Aya (Dec 2026)
"Aya" refers to the ayahuasca dataset (16 electrodes; Part 1). [The title could also be read as addressed to a person; uncertain.]
- **Part 1 research questions:**
  - which of the 52 indexes distinguish conditions or participants, and which stay stable;
  - is a global profile enough;
  - which regions differ, and do index families agree spatially;
  - how many independent dimensions the 52 indexes hold, and which indexes represent them;
  - does the collective structure recur in individuals, and how does between-person variance compare with within-person variance;
  - do attractors exist, and are trajectories reliable.
- **Part 2 (PS vs NPS):**
  - do PS differ (closer to or further from criticality), and does it depend on flash frequency (only where there are enough subjects per frequency);
  - occipital ROI vs all channels;
  - mixing inflates zero-lag measures on the ICA-reconstructed channels;
  - new idea: a single PPR as a transition (precursors, critical slowing down as a hypothesis; abrupt vs gradual entry and exit);
  - **the group split was incorrect** (§4.1);
  - new question on PPR mechanisms: common trajectory paths; occipital vs generalised, with the working hypothesis that generalised = propagation beyond visual cortex with large-scale synchrony; mixed responses becoming generalised at high flash frequency.

---

## 6. Inventory

| Item | Location | Version / date | Content |
|---|---|---|---|
| methodology_paper_v4.docx | `origin/claude/vibrant-rubin-ak2tyk`: `docs/methodology_paper/` | v4, commit 5683d42, 2026-12-09 | Paper draft (EN), "A four-dimensional space for EEG dynamics… A descriptive tutorial". §1–9 written; §10 (using the space: clusters, trajectories, window choice, topology) and §11 (example) still to be written. 15 figures. |
| make_v4.py | same folder | 2026-12-09 | Builds v4 from v3 (applies the orange comments; sections reordered: power, sync, avalanches, chaos). |
| make_paper_figures.py; figures/fig01,02,04,08–15 | same folder | 2026-12-09 | Synthetic-data figures: workflow, categories, zero lag, power law, size-duration, branching, Fano, patterns, DFA, fE/I, aperiodic. |
| Risposte_dubbi_methodology_paper.docx | same folder | 2026-12-09 | 16 answers (IT) to the author's doubts, checked against the code, with proposals ("in marrone", i.e. in brown) not added to the paper. |
| make_answers.py, make_answer_figures.py; answers_figures/a01…a16 | same folder | 2026-12-09 | Builder and figures for RD: FIR/IIR, concatenation, Welch/Hann, fixed vs knee, bootstrap threshold, median×5, Clauset bootstrap, Vuong, nested, 0-1, λmax, LZ, circular shift, k-means states. |
| Axes_construction_workflow.docx; site/index.html | `vibrant-rubin`: `docs/axes_workflow/` | commit 65cf387, 2026-12-08 | Steps I–IV of the axis construction, with literature per category and an index × reference table. |
| content.py, build_docx.py, build_html.py, make_figures.py, make_iei_figure.py, make_powerlaw_figure.py; figures fig0,1,3,4,5,6 | same folder | 2026-12-08 | Shared text and builders. Figures: workflow, categories, correlation (simulated), PCA (simulated), IEI time bin (061fbee), Clauset power law (67ef978). |
| Guida_TrajPy.docx; guida_trajpy_src/ (build_doc.js, section6.js, make_figs.py, make_figs_4d.py, traj4d.py) | `origin/claude/admiring-fermi-fajclz`: `docs/` | cdbfa67, 2026-12-10 (section 6 rewritten for P/A/S/C) | trajpy 1.4.4 guide (IT): math, bugs, 4D usage, corrected functions. |
| PPR_transizione_di_fase_piano.docx | `origin/claude/keen-albattani-c5lt9z`: `photosensitive/ppr_plan/` | discussion of 2026-11-25 | PPR-as-phase-transition plan (questions, hypotheses, steps). |
| ppr_topo4d_DEMO_simulato.html | same folder | 7d26da9, 2026-11-25 | Interactive 4-head topographic demo on simulated data (~1.4 MB). |
| Riassunto_per_Aya.docx | `origin/claude/admiring-bardeen-f0qd7i`: root | 2219f5a, 2026-12-01 | Work summary (IT) with research questions; Part 2 on PS/NPS, including the wrong split. |
| CLAUDE.md | `origin/claude/elegant-hamilton-3x4wnf`: root | ed8dd85, 2026-12-01 | Instruction: after any code change, update the "Code Update Explained" artifact (file cards, update log, footer; Italian, for scientists who are not programmers). |
| Code Update Explained (artifact) | https://claude.ai/artifact/8M2HBmKjDbWMJHoTqsHs4f (slug 3b7ba25f-81b3-4196-9a33-bf8c645a36fc) | version 1796123907-73d7; one log entry: 1 Dec 2026, commit d878fd7 | Italian card per file (68 files, ~11,700 lines of Python) for `main` = `elegant-hamilton` at d878fd7 (28 Oct). Does not cover the later branches (aya, docs). |
| Output_analisi_EEG_IPS.docx | `photosensitive/` (identical blob eac5ce9 on all 5 branches; added in 53099d8) | October 2026 | Guide (IT) to every output of MAIN_IPS.py / plot_ips.py. |
| config_aya.py, MAIN_AYA_*.py, README.md | `origin/data/5compo-input` | 7403c75, 2026-11-02 | Ayahuasca pipeline and data description (code; listed here only for context). |
| Criticality_modelli_e_fasi_brain.docx | referenced in AW as the source of the O'Byrne & Jerbi reference numbers | ? | **Not found** in the branches inspected [location unknown]. |
| project-4axes skill | `origin/claude/affectionate-fermat-ghzu5u`: `.claude/skills/project-4axes/SKILL.md` | 496aac6, 2026-12-10 | Skeleton of this knowledge base. |

---

## 7. Open questions and inconsistencies

1. **Is Power a phase transition?** MP v4 says yes ("a transition of its own"). AW (docx and HTML) says "Not a phase transition: reference axis". AW should be updated to match v4.
2. **The Power index list differs.** AW lists SEF50 (median frequency), and the PPR demo uses SEF50 as *the* power measure. MP v4 Table 1 has no SEF50, but includes SNR (which MP itself calls "a quality index and not a neural one"), amplitude stats, ACFW and stationarity. Is the SNR or stationarity really an axis index?
3. **The aperiodic exponent sits in two axes** (knee in Power, fixed in Chaos). RD proposes keeping it only in Chaos (option b). Undecided.
4. **PC1 sign / anchor rule is not fixed.** Three versions exist:
   - "higher = more of the category" (AW; how "more" is defined for each category is not stated);
   - "positive = higher value of the largest-weight index" (TG);
   - the figure code uses the first-index loading or the sum of the loadings.
   An explicit anchor index per axis has not been chosen.
5. **Redundancy correlation.** AW says Spearman. MP only says "a correlation matrix". The threshold of 0.8 is a suggestion, left to the user.
6. **Filters.** FIR 1–40 Hz for avalanches vs Butterworth 1–45 Hz elsewhere. Weak justification (Maschke comparability). Proposal: 1–45 everywhere.
7. **Concatenation junctions** are unfiltered. Proposed fix: demean + drop DFA windows that span a junction. Not implemented.
8. **FDR families.** No correction across 6 bands. Proposals: correct over axes × bands, and use a permutation-max test for curves. Not implemented.
9. **Arbitrary constants without a source:** IEI fallback median × 5; 8 k-means states for EP; Clauset bootstrap of 100 replicas in code (1000–2500 advised).
10. **Branching-ratio estimators and range.**
    - MP excludes the Beggs-Plenz ancestors estimator from the axes, but the code and CUE still compute three estimators.
    - MP says the bin sweep is "4 to 35 ms"; CUE describes the plot as "σ contro time bin 4–30 ms" (σ vs time bin, 4–30 ms) [mismatch].
11. **IEI time-bin selection.** MP presents three approaches, but CUE says the IEI analysis is disabled in the IPS scripts (commit 0b7d27c). Which Δt was actually used for the IPS results is not stated in these documents.
12. **Number of candidate distributions.** MP: "all five models" (PL, exp, log-normal, stretched exp, truncated PL), plus a separately fitted "power law with exponential cutoff". CUE (`MAIN_IPS_AVALAN_BINS_PL`): "best model among six" [mismatch, or the cutoff PL counted separately].
13. **x_min default vs figure.** MP default x_min = data minimum, but the Figure 9 fits "start at 10 events or bins" (illustrative only).
14. **Lag-insensitive estimator.** MP describes a Hilbert-sample cross-spectrum. The README on `data/5compo-input` says multitaper cross-spectra across epochs have been used since 2026-11-02. The paper text may be out of date.
15. **λmax naming.** AW calls it "largest eigenvalue / Lyapunov", while MP stresses it is not a Lyapunov exponent. It is exploratory and N/montage-dependent; EEG validation is "to be found".
16. **EEG references** are still "to be found" or ⚑ for: Fano factor, λmax, Rényi, entropy production, σ (Hobbs 2010), repertoire, GS/metastability, Katz, SEF50.
17. **PS/NPS group assignment was wrong** (Aya summary). All group-level results must be redone; earlier ones are not to be cited. The criterion must be fixed a priori. The PS group size is ~15 (PPR plan). **The "n = 18 vs 20" discrepancy is not mentioned in these documents** [verify in history or code].
18. **IPS data are rebuilt from 5 ICA components.** This inflates zero-lag synchrony. Only the lag-insensitive family is safe, and the PPR plan requires full-rank EEG plus CSD for topography and directed flow.
19. **Unwritten parts of MP:**
    - §10: clusters, trajectories, choice of time window per index, topology;
    - §11: example results from two datasets, although §7.2 already cites the "example dataset of Section 11".
20. **Window length vs estimable indexes.** σ, power law, DFA and λmax need long windows. This limits trajectory resolution (TG §6.2; PPR plan) and is unresolved.
21. **`ms_dynamics` / `fast_dynamics`** do not appear in any document read. If they exist, they are in code or branches outside this scope.
22. **CUE is stale.** It describes commit d878fd7 (28 Oct). The later work is not in it, and CLAUDE.md says to update it after every code change: the ayahuasca branch, the docs, `segments.py`, `cross_spectral.py`, the PPR demo.
23. **`Criticality_modelli_e_fasi_brain.docx`** is referenced in AW but was not located.
