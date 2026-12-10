# DMT-Induced Shifts in Criticality Correlate with Self-Dissolution
- Irrmischer M*, Aqil M*, Luan L, Wang T, Engelbregt H, Carhart-Harris R, Linkenkaer-Hansen K, Timmermann C (2026). The Journal of Neuroscience 46(2): e0344252025. DOI: 10.1523/JNEUROSCI.0344-25.2025 (*equal contribution)
- Drive: https://drive.google.com/file/d/1Bn2vdZzaeTiQoJYZ8VAa8pTI0YM9C-dz/view
- Type: empirical (EEG, placebo-controlled DMT)
- Read: full (8 pages, methods, results, figure captions, discussion, references). No supplementary material.
- Competing interest stated: K. Linkenkaer-Hansen is a shareholder of Aspect Neuroprofiles BV (develops physiology-informed measures, i.e. fE/I-type biomarkers).

## Question
Does intravenous DMT change markers of criticality of oscillations (LRTC by DFA, direction by fE/I), and do these changes relate to self-dissolution?

## Data and methods
- Two pooled placebo-controlled, single-blind, within-subject studies (Timmermann et al. 2019; 2023b); final n = 27 healthy experienced users (12 F, mean age 34.1 ± 8.7) after removing participants with muscle/movement artifacts. Study 1 (n = 12): dose-finding, placebo first then DMT one week later; doses 7 mg (2), 14 mg (3), 18 mg (1), 20 mg (4) [these add to 10 although 12 are said to come from Study 1]. Study 2 (n = 15): 20 mg DMT fumarate vs saline, counterbalanced, 2 weeks apart. IV over 30 s + 15 s saline flush. EEG at baseline and 20 min post-injection.
- EEG: 31 scalp channels (10-20), BrainAmp MR, FCz reference, AFz ground; visual removal of artifact segments, ICA cleaning (details in source papers).
- Subjective: VAS after effects subsided: self ("I experienced a disintegration of my usual sense of self or ego"), time, space, thoughts wandered, overall intensity.
- DFA on amplitude envelope: FIR band-pass (Blackman window, 1 Hz transition band), Hilbert envelope, integrated profile, linear detrending, RMS fluctuation F(t) with 50% overlapping windows; fit range **2-30 s** for alpha (8-13 Hz shown in Fig. 1); theta and beta also analysed (band limits not given in the text). Neurophysiological Biomarker Toolbox in Python (Diachenko et al. 2024).
- fE/I (Bruining et al. 2020): filter, Hilbert envelope, signal profile in **5 s windows with 80% overlap**, windows normalised by mean amplitude, detrended, normalised fluctuation function per window; fE/I = 1 - r(windowed normalised fluctuation, windowed amplitude). Set to NaN if DFA ≤ **0.6**.
- Stats: per-channel paired t-tests DMT vs placebo (p < 0.05), mean over significant electrodes reported; correlations with subjective ratings use DMT post-injection minus DMT baseline; Pearson r; Benjamini-Hochberg FDR q < 0.10 within band. No surrogate testing of DFA (e.g. shuffled or phase-randomised envelopes) and no cluster correction.

## Main results
- DFA decreased vs placebo in theta (Δ = -0.06, p < 0.0001), alpha (Δ = -0.09, p < 0.0001), beta (Δ = -0.06, p = 0.0004), widespread over the scalp.
- fE/I decreased in alpha (Δ = -0.18, p = 0.0003), mainly parietal/occipital; in beta only left-occipital (Δ = -0.14, p = 0.0005). Interpreted as a shift toward **subcritical** (inhibition-dominated) dynamics.
- Self-dissolution correlated with ΔDFA in theta (r(25) = -0.61, p = 0.001) and alpha (r(25) = -0.56, p = 0.005), at most electrodes. Other VAS items: no significant correlations reported.

## Claims about criticality and the evidence
- Claim 1: DMT moves alpha-adjacent oscillations away from criticality. Evidence: lower DFA exponents. Alternative readings: lower DFA can come from lower SNR of the band envelope when alpha power collapses (the authors argue power and LRTC are distinct, citing Linkenkaer-Hansen 2007, but no power-matched control is shown), from non-stationarity during the 20 min of rapidly changing drug effect, and from muscle/movement artefacts that remain after cleaning.
- Claim 2: the shift is subcritical. Evidence: lower fE/I. fE/I depends on the Poil 2012 CROS model assumptions; it is undefined when DFA ≤ 0.6, so subjects/channels with the strongest DFA drop are excluded (selection bias); no description of how many NaNs.
- Claim 3: entropy increases while complexity decreases. This is a definitional argument (DFA between 0.5 and 1 maps white vs pink noise; Rosso 2007 statistical complexity), not a measurement of entropy.
- They explicitly contradict the entropic brain hypothesis' "closer to criticality" claim while agreeing on increased entropy, and speculate that supercritical effects may be in high gamma (>40 Hz) not accessible here.

## Limitations and criticisms
- Authors: self-report items not explained to participants; high-gamma not accessible; experience not time-locked to EEG.
- Own: (1) Single-blind, strong expectancy/arousal confounds (DMT vs saline unmistakable). (2) Pooled studies with different doses and settings (CRF vs EEG-fMRI scanner environment for Study 2; MR-compatible cap). (3) Contrasts for drug effects use placebo; correlations use baseline-to-DMT within-session differences: two different contrasts. (4) Mean over "significant electrodes" for box plots is circular (double dipping) and inflates effect sizes. (5) r = -0.61 with n = 27 and 5 VAS items x 3 bands x many electrodes; FDR q < 0.10 is lenient. (6) DFA fit up to 30 s on a recording whose length per condition is not stated; the drug effect is non-stationary (onset ~20 s, peak minutes). (7) No surrogate/IAAFT control and no control for alpha power changes. (8) "Subcritical" inferred from a model-based index with an industry-linked author.

## Relevance to this project
- Axes: Synchrony/LRTC side of criticality (DFA, fE/I) and Power. Directly relevant to the ayahuasca dataset (ayahuasca contains DMT plus MAO-A inhibitors; slower onset, longer plateau than IV DMT).
- Repo: `edge_of_chaos/chaos_indexes.compute_dfa` and `compute_fei_ratio` with `FEI_WINDOW_S = 5.0`, `FEI_OVERLAP = 0.8`, `FEI_DFA_THRESHOLD = 0.6` match this paper's fE/I settings exactly. Our DFA fit range `DFA_FIT_S = (1.0, 10.0)` differs from their 2-30 s; to compare with this paper, add a run with 2-30 s (only if segments are ≥ 300 s, i.e. 10x the max window). Our epochs and the 5-ICA reconstruction must be long and continuous enough; concatenated epochs (`CONCATENATE_EPOCHS`) introduce discontinuities that bias DFA.
- Ayahuasca vs placebo: prediction from this paper = lower alpha/theta/beta DFA and lower alpha fE/I (subcritical) under ayahuasca, with ΔDFA correlating with ego-dissolution (if a comparable item, e.g. EDI or a VAS, exists in our dataset). Conflicting predictions from the entropic brain/REBUS (closer to criticality) and from Maschke 2024/Toker 2022 (psychedelics reduce chaoticity toward the edge of chaos): our 4-axis design can test whether avalanche, synchrony and chaos axes move in the same or opposite direction. Must control for the large alpha power drop (power-matched or SNR-stratified DFA, and report the aperiodic slope).
- PS vs NPS: indirect. fE/I gives a direction (E vs I dominance) that is mechanistically relevant for photosensitivity (cortical hyperexcitability predicts fE/I > 1 in occipital alpha/beta for PS). But IPS-locked segments are driven, non-stationary and short: DFA/fE/I need long stationary segments, so compute them on resting/pre-IPS baselines, not on the 10 s stimulation trains.
- EEG constraints: 19 channels and ICA reconstruction will not change per-channel DFA much, but reconstruction from 5 components makes channels highly correlated, so per-channel tests are not independent; use cluster or ROI statistics.

## Key equations / definitions
- F(τ) ∝ τ^α (DFA); α = 0.5 uncorrelated, 0.5 < α < 1 LRTC, ≈1 pink noise.
- fE/I = 1 - r(nF(w), A(w)) over 5 s windows, 80% overlap; NaN if α ≤ 0.6. fE/I < 1 inhibition-dominated (subcritical), > 1 excitation-dominated (supercritical).

## Related papers cited that we should know
- Bruining et al. 2020 Sci Rep: fE/I definition (note in this folder).
- Diachenko et al. 2024 Imaging Neurosci: fE/I across frequencies; Python NBT toolbox.
- Poil et al. 2012 J Neurosci: CROS model, avalanches and LRTC from E/I balance.
- Linkenkaer-Hansen et al. 2001 J Neurosci: LRTC in human oscillations; Hardstone et al. 2012 Front Physiol: DFA tutorial.
- Krzemiński et al. 2017 NeuroImage: breakdown of LRTC in anesthesia.
- Irrmischer et al. 2018 Hum Brain Mapp: meditation suppresses LRTC.
- Timmermann et al. 2019 Sci Rep; 2023 PNAS: DMT EEG and EEG-fMRI (source datasets).
- Carhart-Harris et al. 2014; Carhart-Harris 2018; Carhart-Harris & Friston 2019: entropic brain, REBUS.
- Mediano et al. 2023 bioRxiv: psychedelic complexity increases driven by high frequencies.
- Walter & Hinterberger 2022 Neurosci Conscious: meditation, DFA and avalanches (note in this folder).
- Meisel et al. 2017 Sci Rep: LRTC decline with sustained wakefulness.
