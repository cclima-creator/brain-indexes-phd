# Amplitude entropy captures chimera resembling behavior in the altered brain dynamics during seizures
- Authors: Saptarshi Ghosh, Isa Dallmer-Zerbe (equal contribution), Barbora Rehak Buckova, Jaroslav Hlinka. 2025, Scientific Reports 15:14212. DOI 10.1038/s41598-025-97854-y
- Drive: https://drive.google.com/file/d/1Xsx7JIMIn7i4QvsCgVNYXztyryrtMNBB/view
- Type: method + empirical
- Read: full main text, figure captions, methods; supplementary figures (SF1-SF16, Table ST1) not in the file; reference list skimmed.

## Question
Can a simple cross-channel measure of amplitude heterogeneity ("Amplitude Entropy", AE), motivated by amplitude chimera states, track the transition into and out of focal seizures in iEEG?

## Data and methods
- Data: public SWEC-ETH iEEG dataset (Bern/ETH Zurich), 16 drug-resistant focal epilepsy patients (12 TLE, 3 PLE, 1 FLE), 36-100 electrodes per patient (strips, grids, depth; types not labelled), 100 seizures (2-14 per patient, 10-1002 s), each with 3 min pre and 3 min post. Pre-filtered 0.5-150 Hz, fs = 512 Hz, artifact channels removed, expert onset/offset annotations; no seizure-onset-zone labels.
- Processing: 4th-order Butterworth band-pass (forward-backward) into delta 0.5-4, theta 4-8, alpha 8-12, beta 12-35, low gamma 35-80, high gamma 80-150 Hz (plus broadband); Hilbert analytic amplitude (AA) per channel.
- AE(t): at each sample, histogram of AA across the m channels with fixed bin width Delta_bin = 10 (bin range = min-max of AA across channels at that time), Shannon entropy AE = -sum p_i log p_i. Other bin widths tested (supplement): only scaling changes.
- Averaging: seizures of different lengths aligned by NaN padding (alternative time-normalisation gave similar results); two-step average (seizures within patient, then patients).
- Statistics: linear mixed-effects model (fitlme), AE ~ segment (pre, seizure, post), random intercept per subject, Wald tests, Bonferroni alpha = 0.05/18 = 0.00278. Exploratory post hoc: seizure effect (seizure - pre) vs clinical variables (Spearman, Wilcoxon; uncorrected).

## Main results
- AA distribution across channels is narrow before seizures and long-tailed during seizures (a few channels with very high amplitude).
- AE increases from pre-seizure to seizure and returns after, in all bands (significant after Bonferroni); a local AE peak at seizure onset in about half of patients, then a rise to a plateau interpreted as recruitment of the network.
- Seizure effect larger in TLE than extratemporal (mean 0.79 +/- 0.40 vs 0.24 +/- 0.30, p < 0.05 uncorrected; 12 vs 4 patients, driven by one PLE patient). Poor surgical outcome (n = 5) descriptively lower effect (0.41 vs 0.76), not significant. Longer seizures in good-outcome patients (218 vs 69 s, p < 0.05 uncorrected). Effect negatively correlated with number of seizures per patient (r = -0.62, p < 0.05 uncorrected).
- Absolute AE values scale with frequency because of the 1/f amplitude decay combined with a fixed bin width.

## Claims about criticality / dynamics and the evidence behind them
- Claim: seizures are "amplitude chimera-like" states (coexisting coherent/incoherent sub-populations), complementary to phase chimeras and hypersynchrony. Evidence: only the heterogeneity of instantaneous amplitude across channels; no measure of spatial coherence within sub-populations. The authors themselves agree with critics (Haugland; Omel'chenko) that "natural-world chimera" claims are speculative and that their observation is hard to link to model-based amplitude chimeras.
- Claim: AE tracks recruitment during seizure spread. Evidence: AE time course; no onset-zone labels to verify.

## Limitations and criticisms
- Authors: no SOZ labels; electrode types unknown; small groups for clinical comparisons, uncorrected exploratory tests; patient heterogeneity (onset peak not always present).
- Own (important): with a fixed absolute bin width and a bin range set by the min-max amplitude, AE mechanically increases with the spread (range/variance) of amplitudes across channels; a seizure that simply raises amplitude in some channels will raise AE without any "chimera" structure. AE is therefore close to a log of the cross-channel amplitude range/SD, and is not scale-invariant (it depends on signal units, gain and band). No comparison with trivial baselines (cross-channel SD, coefficient of variation, max/median amplitude), no surrogate test, no normalisation per channel. The sample-wise estimate with m ~ 36-100 channels gives a coarse histogram; bias of entropy with few samples is not addressed.

## Relevance to this project
- Axes: Power (amplitude) and Synchrony (spatial heterogeneity); related to our amplitude-distribution analyses (`photosensitive/MAIN_IPS_AMPLITUDE_DIST.py`, `descriptive_analysis/amplitude.py`) and entropy indices (`compute_renyi_entropy` in `edge_of_chaos/chaos_indexes.py`, which is temporal, not cross-channel).
- Photosensitive dataset: a spatial heterogeneity index of envelope amplitude across channels during IPS could capture a focal occipital amplitude increase (SSVEP or PPR) against a quiet background, i.e. an occipital "sub-population". If we try it: (1) z-score or log-transform each channel's envelope relative to its own baseline before computing the cross-channel distribution, otherwise AE just tracks amplitude; (2) with ~19 scalp channels and 5-ICA-component reconstruction, channels are strongly correlated, so cross-channel histograms have very few independent samples (effective ~5) and volume conduction smooths heterogeneity; prefer a simple robust statistic (cross-channel coefficient of variation or occipital/global amplitude ratio) and compare with channel-shuffled or phase-randomised surrogates; (3) report it per IPS frequency and band.
- Ayahuasca/psychedelics: alpha suppression under ayahuasca is spatially non-uniform (mainly posterior); a cross-channel amplitude heterogeneity measure would change mechanically with the posterior alpha drop. Do not interpret such a change as "chimera-like" dynamics or as entropy in the entropic-brain sense; it is a topographic amplitude effect.
- Methodological lesson for us: entropy computed from histograms with fixed absolute bins is confounded by scale; our Renyi entropy uses `bins=16` per signal, which is scale-free only if bin edges follow each signal's range: check how `compute_renyi_entropy` / neurokit2 symbolisation sets edges.

## Key equations / definitions
- Analytic amplitude AA_c(t) = sqrt(x_c(t)^2 + H{x_c(t)}^2).
- AE(t) = -sum_i p_i(t) log p_i(t), p_i(t) = fraction of channels whose AA falls in bin i (fixed width Delta_bin = 10, range min-max across channels at t).

## Related papers cited that we should know
- Kuramoto & Battogtokh; Abrams & Strogatz: original phase chimera states.
- Zakharova et al.: amplitude chimeras (Stuart-Landau oscillators).
- Andrzejak et al.: chimera-like states and seizure synchronisation in a few patients.
- Lainscsek et al.: chimera-like network reorganisation at seizure onset (one patient).
- Espinoso et al. (ref 50): focal onset channels increase while non-onset channels decrease large-scale phase locking during seizures (see espinoso_2022 note).
- Burrello et al.: SWEC-ETH iEEG dataset.
- Haugland (critical review) and Omel'chenko: critiques of broad "chimera" claims in real systems.
- Schindler et al.: time normalisation of seizure segments; seizure synchronisation dynamics.
(Years not extracted from the reference list for these entries.)
