# Project history from past Claude Code sessions, part 1 (s1 to s12)

Sources: the transcripts of 12 sessions, read with `list_events` (user and assistant events only, 100 per page, paged backwards).

- Times are UTC from the event timestamps.
- Several PC sessions were imported in one block, so all their events carry the same timestamp (for example `2026-11-20T20:22:49`). Their real dates are therefore approximate.
- "PC" means the user's Windows machine. The repo clone is at `C:\Users\Chiara Clima\brain-indexes-phd`.
- The Python env is `C:\Users\Chiara Clima\miniconda3\envs\eeg_mse\python.exe`. Older sessions mention an Anaconda env called `eeg_mse`, run from Spyder.
- Code run on the PC is mostly NOT on GitHub unless a branch is named.
- Marked [uncertain] where I could not verify. Marked [partial] where I did not read the whole session.

---

## s1 — Brain indexes PhD repository structure (session_01E6UXg89mgsmNubqb1grUfV)

**When and where**
- 2026-10-13 09:51 to 2026-10-16 12:58, plus 2026-10-20 15:08–15:16.
- A cloud session on the repo `cclima-creator/brain-indexes-phd`, branch `claude/peaceful-galileo-69exrj` (not main).
  - The first push failed with 403 (the GitHub App was not linked); later pushes worked.
- The user ran the code locally:
  - clone at `C:\Users\Chiara Clima\brain-indexes-phd`, Spyder, env `eeg_mse`;
  - data and output under `C:\Users\Chiara Clima\Desktop\eeg preprocess criticality\analysis_output_ips\`.

**Goal:** organise the repo and build the descriptive and spectral pipeline for the photosensitive IPS data (PS vs NPS).

**Repo state found.** These folders already existed:
- `avalanche_criticality/`: `1_binarization_and_avalanches_detection.py`, avalanches_repertoire_size_similarity, `branching_ratio.py`, power_law_cutoff, power_law_exponent_relation, power_law_slope.
- `edge_of_chaos/`: 0-1_chaos_test, Lyapunov_exponent.
- `syncrony_criticality/`: Phase_coherence, Phase_locking_value, global_syncrony, kuramoto_param, metastability.

**Files created**
- Empty packages: `descriptive_analysis/`, `photosensitive/`, `psychedelics/`, `autism/`.
- 11 scripts the user had first written with "free Claude" (7 Oct 2026) were uploaded:
  - `descriptive_analysis/`: amplitude, spectral, snr, summary_stats, plots;
  - `photosensitive/`: config_ips, io_eeg, MAIN_IPS, plot_ips, report, test_modules.
- Imports were fixed for the package layout, and a `.gitignore` was added.

**Commits and decisions, in order**
1. e9343aa: initial layout.
2. 9f67b2d: figure and statistics changes.
   - Paper style with English labels.
   - PSD plotted up to 45 Hz (`PSD_PLOT_FMAX=45`).
   - fig5/fig6 band tests: Mann-Whitney with BH-FDR over 5 bands, on one value per subject (the mean over channels).
   - fig7 removed; fig8 split by group.
3. 1ac552b: `_save` retries, or falls back to `_new.png`. This fixes Windows OSError Errno 22 on locked or OneDrive files.
4. fig8: a least-squares Gaussian fit per group, plus a ±1..5 SD table. Deviation regions must last ≥3 consecutive bins.
   - Bug found: the fit was ≈N(0,1) by construction, because of z-scoring.
   - Later the SD levels were set by `SD_LEVELS` = (1, 1.5, 2, 3, 4, 5).
5. SNR.
   - Harmonics above 45 Hz are set to NaN, and fig4 stops at 45 Hz.
   - Broadband SNR = mean power 1–45 Hz / mean power 55–70 Hz (the noise estimate). It is printed per subject, with a group test.
   - The PSD is still computed up to 70 Hz.
6. 7c7df7c: quality-control and descriptive additions.
   - Epoch counts (fig9).
   - Reverse Arrangement stationarity test: 20 segments, p<0.05, so ~5% are expected by chance (fig10).
   - Variance, ACF width at half height (ACFW), and a KS permutation test with 5000 permutations across subjects (fig11).
   - Robust two-pass aperiodic fit over 2–40 Hz (fig12). Validation: a true exponent of 1.5 is recovered as 1.51.
   - `topography.py`:
     - fig13 shows the bands; fig14 shows variance, ACFW, aperiodic exponent and alpha peak;
     - Mann-Whitney per channel with FDR across channels;
     - white circle = q<0.05, black dot = uncorrected p<0.05.
   - New config parameters: STAT_N_SEGMENTS, STAT_ALPHA, ACF_MAX_LAG_S, APERIODIC_RANGE, KS_N_PERM.
   - 13 Excel sheets; 12 tests pass.
7. Topography fix: old 10-20 names T3/T4/T5/T6 mapped to T7/T8/P7/P8. This fixed an overlapping-electrode error on the real data.
8. b093d3a: FOOOF 1.1 with a knee.
   - Knee frequency f_k = k^(1/χ).
   - Why: a straight-line fit on a knee spectrum gives 1.02 when the true value is 1.8.
   - Adds `alpha_peak_hz`, `alpha_peak_power` and the settings `APERIODIC_MODE`, `FOOOF_SETTINGS`, `ALPHA_PEAK_BAND`.
   - Falls back to the line fit if fooof is missing.
9. 53099d8: Word guide `photosensitive/Output_analisi_EEG_IPS.docx` (7 pages).
10. Leave-one-out PSD (fig1b, sheet `psd_leave_one_out`).
    - A subject is influential if its contribution is > median + 3·MAD AND ≥ 0.5 dB (`LOO_Z_THRESH`, `LOO_MIN_DB`).
11. `CHANNEL_SET` option.
    - `all`, or an occipital ROI (O1, O2, P3, P4, Pz, T5/P7, T6/P8). The ROI output goes to `OUT_DIR\occipital`.
    - Topomaps are restricted when there are fewer than 12 channels.

**Real-data numbers the user reported**
- fig5, log10 band power, Mann-Whitney p:

  | Band | p | q |
  |---|---|---|
  | alpha | 0.0317 | 0.0944 |
  | gamma | 0.0378 | — |
  | beta | 0.0725 | — |
  | delta | 0.307 | — |
  | theta | 0.46 | — |

- fig6, relative power: all ns (q 0.86).
- fig8, Gaussian fit:

  | Group | σ | Beyond ±3 SD | Beyond ±5 SD |
  |---|---|---|---|
  | PS | 0.777 | 1.085% | 0.117% |
  | NPS | 0.938 | 0.624% | 0.0085% |

  So PS has ~14× more samples beyond 5 SD.

**Artifacts**
- Code guide: https://claude.ai/artifact/RwAE2ZQiPPZJGej8uBauvt
- An incomplete Claude Doc, artifact 7349a0bf… (the user had no Google Docs access).

**Issues flagged**
- Labels without "Hz" are parsed as a stimulus frequency: "Olhos fechados/condition 3" becomes 3 Hz.
- The 21-channel "ROI" is almost the same as all channels.
- The 55–70 Hz noise band contains 60 Hz mains (Brazil).
- `ROI_CHANNELS` only affects the narrowband SNR and fig3.

**2026-10-20 exchange (IEI)**
- IEI code is on main:
  - `avalanche_criticality/iei.py`;
  - `photosensitive/MAIN_IPS_AVALAN.py` and `plot_ips_avalan.py`;
  - figures figA11–A14 go to `OUT_DIR\avalanches`.
- `config_ips_avalan.py` says the robust IEI was switched off on 19/10/2026. The bin now comes from fixed per-band `BIN_SAMPLES`. Thresholds are 1.7 SD and 1.9 SD.
- On synthetic data the method mostly uses its fallback (threshold = median×5), because Ashman's D < 2.
- Probable bug, not fixed: in `iei_group_tests` the beta-band FDR is all NaN, because a single NaN p makes the whole band NaN.

---

## s2 — Accesso remoto cartella desktop (session_01XvNSJ33WhzEX76SVECfHvq)

**When and where:** 2026-11-20 16:51–20:22, on the PC.

**Goal:** set up remote access and project bookkeeping.

**Done**
- Created `C:\Users\Chiara Clima\OneDrive\Accesso_Remoto` (with `LEGGIMI.txt`) and a Desktop shortcut.
- The project journal is a bilingual artifact: https://claude.ai/artifact/9BkDsKknQG6gwoyc9Ewbne
  - It is maintained by a Stop hook `.claude/hooks/doc_check.py`, an agent `.claude/agents/doc-updater.md` and a state file `.claude/doc_state.json` (131 files tracked). All are in the repo's `.claude/` on the PC.
  - User rule: update the journal only for substantive code or analysis changes. The hook now ignores `.md` files and `presentation_videos/`.
  - A memory note `journal-substance-only` was saved.
- `summary_effects.py` was added to the journal.
- Remote Control:
  - enabled for this session, and set as the default for new sessions;
  - 34 project sessions found; the 5 most recent were woken and connected;
  - also reachable: "Indici su finestre temporali" and "Pulizia codici e immagini".

---

## s3 — Indici su finestre temporali (session_01XvNSJ1g1dFNGSgqJu8K3zK)

**When and where**
- Visible transcript runs from ~2026-11-20 15:00 to 2026-11-21 10:54, on the PC. Run with `PYTHONPATH=. -m ...`.
- The earlier part is only in a compaction summary. The full log is on the PC at `C:\Users\Chiara Clima\.claude\projects\C--Users-Chiara-Clima-brain-indexes-phd\e42b73de-...jsonl` [partial].

**Goal:** compute the indices on short time windows per ayahuasca participant, build a continuous participant space, and reduce the indices by correlation.

**Output folder:** `C:\Users\Chiara Clima\Desktop\criticality_space_results\ayahuasca_space\participant_windows\`

**Scripts (PC only)**
- `psychedelics/participant_space/MAIN_WINDOWS.py`
  - 30 s windows, broadband only.
  - A DURING bin needs ≥4 of 6 epochs. `N_EQUAL=4`, `K_CHUNK_S=14.5`.
  - Takes ~37 min per participant with 7 processes. Skips missing condition files.
- `space.py`: two kinds of axes.
  - P axes: per-participant PC1 per category, oriented like the group axis.
  - G axes: the group space K. Windows are projected via percentile → `norm.ppf` → z → dot v, clipped at about ±2.7 SD. Missing values = 0.
  - Has a participant selector.
  - Colours: Aya pre orange, during red, post brown; placebo light green, blue, dark green.
- `video.py`: participant videos with `power_ends` labels.
- `centered_space.py`
  - Each ceremony is shifted so that its 6-min pre mean is the origin. P09 placebo uses its first 5 min as the origin.
  - The group mean/median is shown where at least half the participants contribute, with ±SEM.
- `summary_effects.py`
  - Effects are in units of the participant's window SD.
  - `med` = during − pre; `post` = post − pre; `trend` = Spearman correlation with minute; `slot1–3`; `base` = pre aya − pre pla; `drug`; `drug_c` = med_aya − med_pla.
  - Collective effect = median plus a sign count.
  - Writes `summary_effects.xlsx`.
- `axis_report_figures.py`: new.
- `criticality_space/fig_correlations_sets.py`: new.
  - Writes `step1_correlations_{groupA,aya_space_axes,ps_space_axes}.png` in `Desktop\criticality_space_results`.
  - Defines `GROUP_A_REMOVED`, each removed measure with the partner that is kept:

    | Removed | Kept partner |
    |---|---|
    | aperiodic_offset | aperiodic_exponent |
    | mean_size | sigma_bins |
    | similarity | diversity |
    | gs | gs_norm |
    | metastability | metastability_norm |
    | pc_mean, plv_mean | ppc_mean |
    | cov_width_env | lambda_max_env |
    | sdle_lambda | lzc |

**Measure hierarchy (decision)**
- 54 measures are implemented. The original correlation figure shows 46 (`CAND`). The 8 missing are `log10_abs_*`, skew, frac_nonstationary and frac_patterns_once.
- **Group A (37 measures):** a measure is removed only if |ρ| ≥ 0.8 in all 3 views (PS between subjects, Aya within subject, Aya between subjects).
- **Per-space axis sets:** greedy `drop_redundant` at |ρ| ≥ 0.8 within each category, on that space's own data.

  | Space | Total | Power | Avalanches | Synchrony | Chaos | Max remaining within-axis ρ (P/A/S/C) |
  |---|---|---|---|---|---|---|
  | Aya | 37 | 16 | 10 | 4 | 7 | 0.75 / 0.77 / 0.44 / 0.61 |
  | PS | 32 | 13 | 7 | 5 | 7 | 0.80 / 0.69 / 0.74 / 0.75 |

  These sets are NOT nested inside group A.
- **Frozen composite indices** (`criticality_space/definition.py`, `INDICES`). Each is an equal-weight mean of z-scores, with signs from theory.
  - Power: rel_delta, rel_theta, rel_beta, rel_gamma, alpha_peak_power, acfw_ms.
  - Avalanches: sigma_bins, mean_duration_bins, ff, repertoire_per_avalanche, diversity.
  - Synchrony: gs_norm, ppc_mean, dwpli_mean, icoh_mean.
  - Chaos: lzc, k, excess_kurtosis.
  - The collective space uses the rule "|ρ| ≥ 0.8 in 2 of 3 views".
  - Some frozen measures are missing from the per-space axis sets: ppc_mean (Aya space); rel_beta, acfw_ms, mean_duration_bins and diversity (PS space).
- **Axis construction (space K)**
  - rankit → z → correlation matrix → PC1 per category. This is unsupervised.
  - Sign anchors: rel_delta, sigma_bins, gs_norm, lzc.
  - Aya loadings:
    - Power: rel_delta +0.86, kurtosis +0.81, rel_theta +0.77, acfw +0.65; alpha_peak_power −0.86, abs alpha −0.59.
    - Avalanches: ff +0.87, diversity_mean +0.86, repertoire_per_avalanche +0.83, diversity +0.68, σ +0.62, repertoire_rate +0.59; avalanche_rate −0.32.
    - Synchrony: dwpli +0.75, icoh +0.75, gs_norm +0.54; metastability −0.54.
    - Chaos: lzc +0.82, K +0.82, sdle_decay +0.59; renyi_h2 −0.70, entropy_production −0.66.
  - In PS the group signal was mainly on PC2, and the supervised space failed leave-one-out.
- Claude Doc "Indici: finestre temporali e riduzione per correlazione": https://claude.ai/artifact/Q18NSV1C6Doo2R8Mc7Dk2C

**Results on P01–P05**
- Word doc `Interpretazione_spazio_continuo_P01-P05.docx`: https://drive.google.com/file/d/1ObpuPBEA9mYX19ZEXzEdBqbbRu3Fh1_b/view
- Ceremony vs pre:
  - Power +0.57 (4/5 participants) with Aya, +1.54 (5/5) with placebo;
  - Synchrony positive in 0/5;
  - PPC and PC decrease in 10/10;
  - avalanche size and σ decrease in 5/5.
- Drug effects:
  - Katz drug_c 5/5 (+0.53); Rényi drug 5/5 (+0.80);
  - kurtosis higher with placebo;
  - alpha_peak drug_c +1.47 (4/5); Power axis drug_c −1.71;
  - base for Edge of chaos 5/5, so the Aya pre already differs from the placebo pre. Open: is the pre recorded before or after intake?

**Results on 13 participants** (centred space, provisional): mean shift from pre.

| Axis | Aya | Placebo |
|---|---|---|
| Power | +0.53 | +1.66 |
| Avalanches | −0.70 | −0.64 |
| Synchrony | −0.44 | −0.41 |
| Edge of chaos | +0.39 | +0.45 |

**Final run on 19 participants**
- P18 is not in the dataset; P09 has placebo only; P17 has no Aya rests.
- Videos: `participant_windows\Pxx\video_Pxx_continuous_space.mp4`.
- Word doc `Assi_spazio_continuo_19_partecipanti.docx`: https://drive.google.com/file/d/1CYWZVq7w9eaF8jK8nGFPZ1JLGe_9tnuW/view (Drive folder "phd / data analysis october 2026").
- Results:
  - Power: Aya +0.56 (ns), placebo +0.79 (p=0.002); Aya below placebo in 15/18.
  - Avalanches: Aya −0.58, placebo −0.83. This is a ceremony effect, not a drug effect.
  - Synchrony: small effect. The large PPC/PC drop is not captured by the axis.
  - Chaos axis: rises the same with both. The drug effect shows only in single indices (Katz, Rényi and LZC up; DFA down), because Rényi and LZC load with opposite signs and cancel.
  - The P01–P05 finding "alpha drops less with Aya" is not confirmed (+0.10, ns).
- Wilcoxon p-values are uncorrected.
- HTML pages on Drive:
  - `participants_centered_space.html`: https://drive.google.com/file/d/1uKzxxht5hd1WhwRmjX6nKCKRUbz3EZ5t/view
  - `participants_space.html`: https://drive.google.com/file/d/1w2gqAaS-Wv0ORZXG3XEmPmj9nz7HxVIi/view
- Memory notes on the PC: `never-overwrite-figures`, `participant-continuous-space.md`.

---

## s4 — SNN workshop presentation redesign (session_01XvNSJ1ciBgEVJ9UverGQJX) [skim]

- 2026-11-20, on the PC. Not EEG analysis.
- Files:
  - `Downloads\workshop snn 11-2026 - redesign dark.pptx`;
  - `...redesign fun.pptx` (36 slides, background videos 43.7 MB);
  - assets in `Downloads\workshop snn animations\static\`.

---

## s5 — Indici ridondanti nelle presentazioni (session_01XvNSJ3P2xjTCTWfbAirUBe)

**When and where:** 2026-11-20 ~11:18, on the PC.

**Grammar fixes in Google Slides**
- "results photosensitive", 44 fixes: https://docs.google.com/presentation/d/1Oe-Jex75J8_R1TaSTeuKAUK2V6psQJ5ck21rJBZcYj0/edit
- "Copia di conclusions_aya", 23 fixes. wPLI was corrected from "weighted phase locking value" to "weighted phase lag index": https://docs.google.com/presentation/d/1P4jH5VC7DnEP3IisjH3GE4S8uG9rGfn2vc7L5DCztoc/edit

**Redundancy analysis**
- Spearman correlations in the 3 views, using a scratchpad script `redund.py` (not saved in the repo) built on `criticality_space.load_indices.load_all` and `fig_correlations.CAND`.
- Identical by construction:
  - λmax ↔ covariance width (ρ 1.00);
  - PLV ↔ PPC, since PPC = (M·PLV² − 1)/(M − 1) (ρ 0.98–1.00);
  - RMS ↔ variance ↔ broadband absolute power;
  - GS ↔ GS_norm; metastability ↔ metastability_norm; diversity ↔ similarity (±1).
- Near-identical:
  - PC ↔ PLV ↔ PPC 0.97–0.99;
  - PLI ↔ wPLI 0.80–0.98;
  - σ ↔ mean size 0.81–0.94 (σ ↔ duration 0.96 in PS);
  - aperiodic exponent ↔ offset 0.82–0.99;
  - LZC ↔ MSE ↔ Katz ↔ relative beta/gamma 0.75–0.93 (Katz ↔ ACF −0.94 in PS);
  - relative alpha ↔ alpha peak power 0.72–0.91.
- Redundant in one dataset only:
  - repertoire_rate ↔ number of avalanches 0.95 (PS);
  - repertoire_rate ↔ repertoire_per_avalanche 0.93 (Aya).
- Probably redundant, not checked numerically: kurtosis ↔ fraction beyond 3 SD; DFA ↔ Fano slope.
- Not redundant:
  - size vs duration in Aya (ρ 0.2–0.4);
  - σ arithmetic vs σ geometric;
  - wPLI vs iCOH;
  - Katz vs Rényi;
  - λmax on the envelope vs λmax on events.
- Proposed minimum set:
  - Synchrony: PLV or PC, plus wPLI;
  - Avalanches: size, duration, repertoire;
  - Chaos: Katz or LZC, plus Rényi, DFA and λmax.
- Added to section 3 of the journal.

---

## s6 — Video presentation of the brain criticality project (session_01XvNSJ5vb5NnrZHnzk2sNcJ) [skim plus key content]

**When and where:** ~2026-11-18 to 11-24, on the PC.

**Videos**
- Code:
  - `criticality_space/presentation_videos/`: style.py, video1_criticality.py, video2_phase_transitions.py, video3_ayahuasca.py, video3_participant.py;
  - `photosensitive/ppr_transition/video_ppr_transition.py`.
  - Rendering uses MATLAB for encoding.
- Outputs, first in `Desktop\presentation_videos` and then moved to `Desktop\criticality_space_results\presentation_videos\`:
  - video1_why_criticality.mp4 (23 s);
  - video2_three_phase_transitions.mp4 (54 s);
  - video3_ayahuasca_vs_placebo.mp4 (n=17, P16 signals), plus _P01, _v2, _v3 (54 s);
  - video_ppr_transition_9119460_talk_v3.mp4 (48 s);
  - video0_what_eeg_measures.mp4 (20 s, plus a 25 s version);
  - `Downloads\workshop snn animations\hebbian_learning.mp4`.
- Drive folder `presentation_videos`, id 1Pd5e1ZDnPohyf9UIM4-kXKEmMS_d53GB.
- Video 1: the user noted that no real power laws were found in the data.

**Criticality space of composites (`criticality_space/build_space.py`)**
- z relative to the mean and SD of all pre rests; signs from theory; frozen definition v2.
- Outputs: `criticality_space_scores.xlsx`, `criticality_space.html`.

**Aya space (`criticality_space/aya_space.py`)**
- Outputs in `Desktop\criticality_space_results\ayahuasca_space\`: `ayahuasca_space.html` and `.xlsx`, `ayahuasca_band_spaces.html`, `trajectories\`.
- 175 six-minute blocks: pre, minutes 7–13, 27–33 and 47–53, post.
- Axis variants:
  - C: 3 PCs that separate the 4 states (PC6, PC2, PC1);
  - K: by category;
  - KW: by category, within person;
  - A: PC1–3;
  - D: Aya vs placebo (PC3, PC5, PC2).
- C and D are optimistic, because they use the state labels.

**Epoch equalisation (open)**
- Current method: the minimum number of epochs within each participant (mostly 64–71; P02 41, P17 42, P15 56, P08 57), as the mean of 5 contiguous stretches.
- Proposal: equalise across participants (41, or 56 without P02 and P17), and compute block values on 4-epoch pieces.
- Not implemented.

**`clusters.py` (2026-11-23)**
- Output in `participant_windows\clusters\`.
- Method: 4 axes × 7 bins; Ward clustering; k = 2–6 chosen by silhouette; null of 500 shuffles; 300-run bootstrap with Jaccard. n = 17 (P09 and P17 excluded).
- Every analysis chose k=2, p=0.002:

  | Analysis | Silhouette | Result |
  |---|---|---|
  | Participants | 0.22 | {P01, P02, P08, P11, P13} (Jaccard 0.85) vs the other 12 (0.95) |
  | Days pooled | 0.34 | both days of the same person in the same group for 15/17 |
  | Drug contrast | 0.31 | P01, P08 vs the rest (Jaccard 0.55) |

- Interpretation: the split is by amplitude (how far from pre), not by the shape of the trajectory.
- Bug fixed: numpy string-dtype bin labels, now object dtype.
- Open: re-cluster on normalised shape.

---

## s7 — Rigenerazione figure kurtosis (session_01XvNSJ68ecZqRFRfQaBeMNL) [partial: the part before 2026-11-19 14:21 was not read]

**When and where:** 2026-11-19 to 11-20, on the PC.

**Goal:** PPR transition analysis for patient 9119460.

**Code (PC only):** `photosensitive/ppr_transition/MAIN_PPR_TRANSITION.py`, `plot_ppr_transition.py`, `config_ppr_transition.py` (PPR_ONSETS, REF_SPAN 440–1060 s).

**Output folder:** `C:\Users\Chiara Clima\Desktop\eeg preprocess photosensitive\photoparoxysmal analysis\photoparioxismal phase transition 9119460\`, including `ppr_transition_results.xlsx`.

**Design**
- 5 PPR events at 553, 574.8, 596, 759.3 and 805.2 s.
- 4 windows of 2 s around each: pre2 (−4..−2 s), pre1 (−2..0), PPR (0..2), post (2..4).
- 1024 Hz, 21 channels.
- Friedman test plus exact Wilcoxon. With n=5 the minimum possible p is 0.0625.
- z relative to IPS reference windows.
- `log10_var` = per-channel variance of the unfiltered 2 s window, log10, then the mean over channels.

**Avalanche figures**
- `fig02_boxplots_avalanche_reduced.png`: `AVAL_DROP` removes sigma_geometric, sigma_ancestors, frac_patterns_once, ff.
- `fig02_boxplots_avalanche_minimal.png`: `AVAL_MINIMAL` = avalanche_rate_hz, mean_size, sigma_bins, repertoire_per_avalanche, diversity_mean.
  - Why: repertoire_rate ↔ avalanche_rate ρ 0.98; mean_duration ↔ mean_size 0.94; similarity = 1 − diversity; diversity ↔ diversity_mean 0.9.
  - mean_size ↔ σ 0.85: both were kept, because σ is the criticality index.
  - diversity ↔ mean_size 0.90: diversity partly reflects larger avalanches.
  - repertoire_per_avalanche is the only truly independent one (ρ −0.14 with mean_size).
- Phase medians:
  - rate 7.5 → 72;
  - σ 0.57 / 0.44 / 0.79 / 0.51 across the 4 phases;
  - repertoire_per_avalanche 0.87 → 0.59.

**Chaos figure:** `CHAOS_MINIMAL` = lzc, katz_fd, renyi_h2 → `fig02_boxplots_chaos_minimal.png`.
- The user chose "keep the first three". The assistant had suggested lzc and possibly sdle_lambda.
- Indices judged meaningless in 2 s:
  - excess_kurtosis (dominated by single transients);
  - entropy_production (too few transitions for 64 cells);
  - sdle_decay (the slope of an already noisy estimate; values 31 → 28 → 23 → 31, p=0.021).
- sdle_lambda is borderline.
- lzc ↔ acfw −0.90 and sdle ↔ acfw −0.91: they reflect spectral slowing, not separate complexity information. katz ↔ lzc 0.86.

**Stats figures:** `fig02_boxplots_{power_rows, avalanche_minimal, chaos_minimal}_stats.png` and `fig02_boxplots_synchrony_wpli_stats.png`.
- Power z = 2.7–8.0.
- FDR q<0.05: log10_abs_theta, rel_theta, log10_var (q 0.047); avalanche_rate, sigma, repertoire_per_avalanche, wpli_win_mean (q 0.045).
- Chaos: none significant (q 0.063–0.088).
- wPLI: consistent in 5/5 events, but z = 1.5.

---

## s8 — Analisi EEG placebo: accoppiamento e bande (session_01XvNSJ5t9UuGSKEVBiQP8Uf)

**When and where:** on the PC. All events carry the import timestamp 2026-11-20 20:22:49, so the real date is around 11-19/11-20 [uncertain]. 66 events; fully read.

**Goal:** turn the connectivity and chaos results into English slide text, and check the interpretation. No new code.

**Connectivity (wPLI by zone, placebo, pre/during/post)**
- User's reading, summarised for slides:
  - Alpha (strongest): during vs pre, lagged coupling drops across the whole scalp (q<0.05, including an occipital patch); it recovers post vs during. This is a transient decrease.
  - Broadband: same pattern, probably driven by alpha.
  - Delta: effect on T7–T8 (significant Kendall W); drops during, rebounds after.
  - Beta: temporal drop during; strong temporal and temporo-central rebound post (q<0.05), while midline FP–F–C–P links keep falling.
  - Theta and gamma: essentially nothing.
- INTRA figure (three 20-min slots), taken from the screenshots, marked "to verify":
  - wPLI rises in the last 20 min in both groups, mostly in alpha; stronger in placebo.
  - Aya shows an early dip in delta and beta.
- How to read the figure:
  - column 1 is Kendall's W (Friedman omnibus, 0–1, no direction);
  - columns 2–4 are effect sizes r for 20–40 vs 0–20, 40–60 vs 0–20 and 40–60 vs 20–40.

**0-1 test K, chaos**
- Highly significant (W=0.48) despite boxplots that look the same. Why: paired tests; with n=19, Wilcoxon p ≈ 4·10⁻⁶ if all subjects decrease.
- The effect is tiny: 0.985 → 0.980, and K stays near the ceiling (~0.98).
- Caveats:
  - with the 13 Hz low-pass, K tracks rhythmicity, so more alpha or theta gives lower K;
  - both groups decrease, so the drug claim needs Δaya vs Δplacebo.
- Pre/during/post K slide:
  - Placebo: post < pre (*) and post < during (**); pre vs during is ns. So "chaoticity increases in placebo" is NOT supported.
  - Aya: Friedman q=0.039, W=0.20; only during vs post p=0.018 uncorrected.
  - n is 16 vs 18. The post effect is driven by a few subjects (0.87, 0.90, 0.915).
  - Resting and meditation states are not comparable. Segment lengths need checking, since K depends on N.

**Avalanche repertoire, minimum counts**
- There is no formal minimum. Rule of thumb: below ~100 avalanches the estimate is noisy.
- Options: equalise the avalanche count by subsampling, use rarefaction curves, or normalise.
- Avalanche counts read from `avalanche_results.xlsx` (sheet `subject_band_metrics`), 16-channel montage, median (minimum):

  | Study | delta | theta | alpha | broadband | beta | gamma |
  |---|---|---|---|---|---|---|
  | INTRA | ~4000 (1500) | ~10000 | ~13000 | ~15000 (10800) | ~21000 | ~37000 |
  | pre/during/post | ~1150 (700) | ~2900 (1570) | ~3900 | ~4700 (2600) | ~6700 | ~10500 |

- Unique patterns are 10–25% of avalanches (repertoire_per_avalanche 0.10–0.25).
- Minimum number of electrodes:
  - Possible patterns = 2^units − 1. These should be ≥10× the unique patterns observed, so ≥12–14 units are needed. The current 16 electrodes are near the minimum.
  - With 6 zones there are only 63 possible patterns, and the count saturates.
  - For zone-level work, use Shannon entropy of the pattern distribution, or zone participation computed from the 16 electrodes.
  - Why grouping differs from connectivity: grouping electrodes into zones changes the measure itself (size, duration and σ are capped by the number of units).

---

## s9 — Delta diminuisce nel Word (session_01XvNSJ2yHU3CdzV8ywYbfyF)

**When and where:** 2026-11-23 11:17–11:19, on the PC. Short; fully read.

**Question:** the Word doc (19 participants) says relative delta goes "↑ in ceremony", but the INTRA figures show delta decreasing.

**Answer, from `participant_windows\summary_effects.xlsx` (sheet `collective`):** the Word compares meditation with pre; the figures compare slots within the ceremony.

| Relative delta | Aya | Placebo |
|---|---|---|
| 0–20 min − pre | +0.59 (13+/4−) | +0.87 (16+/2−) |
| 20–40 − pre | +0.26 (11+/6−) | +0.89 (14+/4−) |
| 40–60 − pre | +0.28 (10+/7−) | +0.29 (12+/6−) |
| trend within the hour | −0.22 (1+/17−) | −0.21 (1+/18−) |
| post − pre | −0.30 (3+/14−) | −0.33 (3+/15−) |
| med (whole ceremony − pre) | +0.39 (12+/5−) | +0.64 |

- Conclusion: delta jumps at entry, falls through the hour, and ends below pre in the post rest.
- The Word row should become "↑ vs pre at entry, then ↓ within the hour, below pre post", with the verdict "partial" instead of "confirm". The assistant offered to rewrite it; whether it was done is not visible.

---

## s10 — Immagine assi costruzione avalanche (session_01XvNSJ5BPnVdNjpYSQKrRrB)

**When and where:** 2026-11-23 11:43–12:14, on the PC. Fully read.

**Teaching figure**
- New script `criticality_space/axis_construction_figure.py` (options `--lang en`, `--method pc1`).
- Outputs in `Desktop\criticality_space_results\`:
  - `axis_construction_avalanche.png` and `_EN.png`: equal weights, (z_size + z_BR + z_rep)/3, "sign from theory";
  - `axis_construction_avalanche_PC1.png` and `_PC1_EN.png`: PC1 weights 0.67·z_size + 0.66·z_BR + 0.34·z_rep, from simulated data.
- Marked as teaching material, so the journal was not updated.

**Key clarification: two axis constructions coexist in the code**
1. **General / frozen space** (`definition.py`, `build_space.py`).
   - Equal weights; the sign of each measure fixed by theory.
   - The memory note says the user rejected data-driven loadings for this space, because the space must be reusable unchanged on future databases (autism) and the PC1 sign is arbitrary.
   - Agreed rules of 2026-11-05: (1) drop a measure if |ρ| ≥ 0.8 in 2 of 3 views; (2) a measure enters only if theory gives it a direction; (3) equal weights.
   - Selection is blind to group labels.
   - Rule: "never change definition.py after seeing results; new dated version".
2. **Per-category axes** (`ps_category_axes.py` for PS/NPS; `band_spaces.py` for the bands and Aya).
   - Remove redundant measures (|ρ| ≥ 0.8), then rank → z → PCA; the axis is PC1.
   - Weights and relative signs come only from the data; group labels never enter.
   - Theory only chooses which measures belong to each category and the global orientation, via the anchor (rel_delta, sigma_bins, gs_norm, lzc).
   - "High = more critical" labels are interpretation added afterwards.

**Definition history (from the memory note `criticality-space.md`, 2026-11-05)**
- v1:
  - power = +rel_delta +rel_theta −rel_beta −rel_gamma −alpha_peak_power +acfw;
  - avalanche = σ_bins + duration + ff + repertoire_per_avalanche;
  - synchrony = gs_norm + ppc + dwpli + icoh;
  - chaos = lzc + K.
- v2 changes:
  - diversity added to avalanche, a declared exception to rule 1;
  - excess_kurtosis (+, intermittency) added to chaos, replacing renyi_h2 (redundant with it).
  - Consequence: chaos α in IPS = 0.10, with PS kurtosis z up to 31 from paroxysms.
- Reference for z: NPS (PS data); Aya pre + placebo pre (Aya data).
- Axes scaled to −1..+1 by dividing by max|value| per index. Caveat: the chaos scaling is dominated by one outlier (P07 slot 40–60, z = −5.6).
- Methods docs: `Desktop\criticality_space_results\*_v2.docx`, generated by `criticality_space/make_methods_doc.js`.

**PS space loadings (recomputed now, current IPS data with SDLE; 21 subjects, 10 PS and 11 NPS; |loading| ≥ 0.30 shown)**
- Power: abs theta +0.90, kurtosis +0.66, abs alpha +0.66, abs gamma +0.65, rel_delta +0.63, abs beta +0.45, rel_theta +0.37; aperiodic exponent −0.66, alpha peak power −0.54, rel_gamma −0.42. Removed as redundant with rel_delta: rel_beta, ACFW.
- Avalanches: σ_ancestors +0.90, σ_bins +0.83, avalanche rate +0.74, σ_geometric +0.63, ff +0.33. Repertoire per avalanche (+0.09) and fraction of unique patterns (−0.11) are not part of the axis. Duration, size and diversity are redundant with σ_bins (ρ 0.91 / 0.96).
- Synchrony: gs_norm +0.89, dwPLI +0.82, iCOH +0.73, metastability +0.50, PPC +0.47.
- Chaos: LZC +0.73, SDLE decay +0.72, K +0.40, λmax envelope +0.30; Rényi −0.88, λmax events −0.70. Katz, MSE and SDLE λ are redundant with LZC; entropy production (+0.15) does not contribute.
- PC1 explained variance: 29% (power), 37% (avalanches), 49% (synchrony), 37% (chaos). Parallel analysis finds 2 dimensions for power and for avalanches. Loadings are unstable with n=21.
- Differences from Aya: metastability is + in PS but −0.54 in Aya; PPC is in the PS synchrony axis; the PS avalanche axis is driven by σ and rate (rate is + here, − in Aya).
- PS vs NPS:

  | Axis | Cohen d | AUC | p (Mann-Whitney) |
  |---|---|---|---|
  | Power | 1.06 | 0.80 | 0.022 |
  | Avalanches | 0.32 | — | 0.50 |
  | Synchrony | 0.10 | — | 0.46 |
  | Chaos | 0.62 | — | 0.13 |

- Stale file: the Desktop `photosensitive_band_spaces.html` dates from 6 Nov, before SDLE was added. Its chaos d is 0.73; it needs regenerating.

---

## s11 — Photoparoxysmal response causal model (session_01XvNSJ4TUswfa9hZfyySict) [partial: read 2026-11-25 11:02 to 2026-11-26 10:46]

**When and where:** a CLOUD session, branch `claude/keen-albattani-c5lt9z` of cclima-creator/brain-indexes-phd. It had no PC access (Remote Control folder list was empty).

**Literature and causal model (pasted by the user, ~11:02 on 11-25)**
1. Why the PPR is generalised:
   - it propagates cortically occipital → parietal → frontal; the thalamus enters only when it evolves into a tonic-clonic seizure;
   - parietal (intraparietal sulcus) and premotor cortex activate seconds before;
   - reduced V1→M1 inhibition (TMS);
   - the alpha network inhibits visual and sensorimotor cortex less;
   - stronger anterior and occipito-fronto-central connectivity, while VEPs are normal.
2. Stimulation frequency:
   - driving stays occipital below 9 Hz and spreads parieto-central above 9 Hz;
   - network differences between patients and controls lie at 10–20 Hz; clinical peaks at 14–18 Hz;
   - gamma phase synchrony at stimulus harmonics precedes the PPR.
   - Hypothesis: stimulus frequency acts as a control parameter. Test with PLV vs frequency, separating occipito-parietal from parieto-motor pairs.
3. Mechanism: a bistable "Model III" pushed by the stimulus; pathological visual gamma synchronisation; critical slowing down (variance and autocorrelation rise near the PPR).

**Outputs**
- Word plan `PPR_transizione_di_fase_piano.docx` (2 pages: questions, literature, hypotheses, design, methods cautions, steps).
  - Drive, folder "data analysis october 2026 → photoparioxismal phase analysis": https://drive.google.com/file/d/1_GWhDB12jeCpBtlO1q_X5ptBfiCzugZJ/view
  - Also in the repo at `photosensitive/ppr_plan/`.
- New code on the branch (pushed):
  - `photosensitive/ppr_topo4d.py`, `ppr_topo4d_template.html`, `ppr_topo4d_demo.py`;
  - demo `photosensitive/ppr_plan/ppr_topo4d_DEMO_simulato.html`, on simulated EEG.
  - This builds the HTML page "Topographic 4D space of the PPR". Usage: `python -m photosensitive.ppr_topo4d --file X.set [--epoch k] --onset --end --stim-on --stim-off --stim-freq [--eyes-closed] --before 6 --patient --ppr-label --csd --out`.

**Design decisions (11-25)**
- Global indices are dropped from the topographies because they have no topography: branching ratio, pattern repertoire, power-law exponents, DCC, metastability, 0-1 test, λmax.
- Local measures per axis:
  - Power = median frequency 1–45 Hz. The aperiodic exponent on 1 s is unreliable.
  - Synchrony = wPLI node strength in a chosen band, with lines for the most connected pairs, plus photic driving SNR at f and 2f. Option `--sync-method plv`.
  - Chaos = LZ / LZ of phase-randomised surrogates, to remove the spectral effect.
  - Avalanches = event rate, share of avalanches started (leader), mean electrodes reached (reach).
- Each head shows the whole axis: the mean of the z (vs pre 2) of its measures.
- Panels: the full EEG of all channels in sync, and an event-propagation panel (8 ms bins, arrows for transitions, frequent paths).
- Page translated to English.
- Coherence bands "flash" (stimulus frequency ±1.5 Hz) and "flash 2f" are the default.
- Problem found: on 1 s windows the chance wPLI of independent noise is 0.64 in the flash band (95th percentile up to 1.0), ~0.5 in theta/delta and 0.27 in beta. Fixes:
  - coherence uses 2 s windows;
  - a per-band chance threshold from band-filtered noise; lines only above the 99th percentile (~2 false lines of 210);
  - colour = excess over chance = (wPLI − chance)/(1 − chance);
  - time-shifted surrogates were NOT used, because periodic driving would survive the shift;
  - ±1.5 Hz rather than ±1 Hz because of too few cycles (`FLASH_HALF_WIDTH`).
- Limitation: wPLI misses exactly zero-lag locking; that is covered by photic driving.

**11-26**
- Data advice: use preprocessed data with only artifact ICs removed, not the 5-component (`_5comp`) data, which make topographies and coherence reflect only 5 sources.
  - Do not remove ICs that contain the PPR.
  - Report interpolated channels.
  - No low-pass below 45 Hz.
- Wrote a hand-off prompt for a local PC session (this became s12).

---

## s12 — Accesso cartella (session_01XvNSJ5Ao4h2hUjXnd2Tm7z)

**When and where:** 2026-11-26 ~10:50 to 13:47, on the PC.
- Worktree `C:\Users\Chiara Clima\brain-indexes-phd-topo4d`, branch `claude/keen-albattani-c5lt9z`.
- The early part is known only from a compaction summary.

**Goal:** generate the topographic 4D page for patient 9119460, PPR 2, on full-rank data.

**Data**
- Used `...\photoparoxysmal analysis\full eeg PS ICA\9119460_full_ica.set`.
  - The first file had rank 6.
  - The user first said NPS ICA by mistake; the NPS folder has no 9119460.
  - The user's choice: remove only eye and muscle ICs.
- PPR 2 timing: onset 574.8 s, end 576.29 s (from a GFP estimate in `ppr_onset_estimates.xlsx`), flashes 567.312–577.312 s at 18 Hz, eyes closed at 573.062 s.
- Command:

  ```
  python -m photosensitive.ppr_topo4d --file "...\full eeg PS ICA\9119460_full_ica.set" --onset 574.8 --end 576.29 --stim-on 567.312 --stim-off 577.312 --stim-freq 18 --eyes-closed 573.062 --before 6 --patient 9119460 --ppr-label "PPR 2" --csd --zref 440 1060 --out ...
  ```

**Outputs, in `Desktop\...\analysis_output_ips_5compo\ppr_topo4d\`**
- `ppr_topo4d_9119460_ppr2.html`: first version.
- `ppr_topo4d_9119460_ppr2_events.html`.
- `ppr_topo4d_9119460_ppr2_pc1axes.html`: final version.

**Event and avalanche fixes (commit 7a0f160, not pushed)**
- The user doubted the avalanche dots.
- Fixes:
  - events are now detected on the displayed EEG (original reference, not CSD);
  - z per channel over the whole IPS block 440–1060 s;
  - 1–40 Hz, bins of 2 samples;
  - selectable ±1.7 SD (default, the PS threshold) or ±3 SD;
  - the propagation panel covers the whole segment, with a phase strip and click-to-seek.
- Event counts on the page: 1036 events / 402 avalanches at 1.7 SD; 433 / 153 at 3 SD.
- C3 and T3 have many pre-PPR events, probably muscle.
- Only 52% of events coincide between CSD and EEG.

**Explanations given**
- How each head is computed: per-electrode z vs pre 2 (−4..−2 s), SD floor = ¼ of the segment SD, 1/d³ interpolation.
- Meaning of the per-electrode chaos indices:
  - K and SDLE are true chaos tests; SDLE decay is the only index that separates chaos from noise.
  - LZC, MSE and Katz measure complexity or irregularity and depend on the spectrum.
  - Rényi and kurtosis describe the amplitude distribution.
  - DFA and fE/I need long data.
  - λmax/covariance width and entropy production are montage-wide only.

**Axis rebuild (user request 13:21): the same principle as the other spaces**
1. Remove indices that are meaningless on a single electrode.
2. Remove redundant indices.
3. Take PC1 as the axis.
4. Interpret it from the loadings.

Implementation:
- New `photosensitive/ppr_topo4d_axes.py`; commit e55a31c (not pushed).
- Candidates: project measures computable per electrode on 2 s windows. Excluded: montage-wide measures, MSE and K.
- Redundancy |ρ| ≥ 0.8, keeping definition measures first. Measures undefined in >20% of windows are dropped.
- PC1 fitted on 301 windows of 2 s from the IPS block (440–1060 s), ≥1 s from all 7 PPRs, ranked within electrode. Option `--ref-exclude`.
- Anchors: rel δ, σ, PLV, LZ.

| Axis | Var PC1 | In the axis | Removed | Meaning |
|---|---|---|---|---|
| Power | 28% (4 PCs pass parallel analysis) | δ, θ, ACFW, aperiodic exponent +; β, γ (rel and abs) − | offset; alpha peak (undefined in 29% of windows) | slow rhythms / steep 1/f ↔ fast |
| Synchrony | 67–78% (1 PC) | PLV, dwPLI, PLI + | wPLI, iCOH (ρ up to 0.98 with dwPLI) | overall coupling strength |
| Chaos | 40% (3 PCs) | LZ, Katz, SDLE λ, SDLE γ +; kurtosis −0.21 | Rényi (ρ −0.93 with kurtosis) | irregular / unpredictable ↔ regular; the high end is noise-like (γ>0), not deterministic chaos |
| Avalanches (1.7 SD) | 53% (1 PC) | local σ, duration +, rate +0.33 | size (ρ 0.89 with duration) | long propagating ↔ short dying avalanches |

- At 3 SD, σ, duration and size are undefined in 70% of windows, so that axis reduces to event rate.
- Mean over electrodes, in SD of the IPS block:

  | Phase | Power | Synchrony (flash) | Chaos | Avalanches |
  |---|---|---|---|---|
  | pre 2 | −0.96 | −0.32 | +0.58 | −0.08 |
  | pre 1 | −0.46 | +0.62 | +0.03 | +0.22 |
  | PPR | +0.39 | +0.91 | −1.39 | +1.84 |

  - Synchrony in the flash band already rises in pre 1.
  - Caveat: pre 1 windows with a centre later than −1 s include the onset.
- SDLE exists only in the user's uncommitted working tree. It is optional on the branch, so the page was run from a scratch copy; the computation takes ~16 min.
- Earlier observations (first version):
  - flash-band coherence rises modestly over parietal and central sites at −2..−1 s;
  - the occipital median-frequency drop is confounded by eye closure;
  - occipital LZ drops in the last 0.5 s.
- Push of 7a0f160 and e55a31c was offered but not confirmed.

---

## Cross-session synthesis

### (a) Scripts and assets that exist only on the PC (not on GitHub main) [as far as the transcripts show]

**Ayahuasca participant space**
- `psychedelics/participant_space/`: MAIN_WINDOWS.py, space.py, video.py, centered_space.py, summary_effects.py, axis_report_figures.py, clusters.py.

**`criticality_space/`**
- definition.py, build_space.py, load_indices.py, fig_correlations.py, fig_correlations_sets.py, aya_space.py, band_spaces.py, ps_category_axes.py, axis_construction_figure.py, make_methods_doc.js;
- `presentation_videos/`: style.py, video1_criticality.py, video2_phase_transitions.py, video3_ayahuasca.py, video3_participant.py;
- `presentation_html/build...`: talk page, seen in the s12 hook message.
- [uncertain] whether some of these were pushed later.

**PPR transition**
- `photosensitive/ppr_transition/`: MAIN_PPR_TRANSITION.py, plot_ppr_transition.py, config_ppr_transition.py, video_ppr_transition.py; `ppr_onset_estimates.xlsx`.

**SDLE code** (`edge_of_chaos`, `sdle_lambda`/`sdle_decay`): in the uncommitted working tree only, according to s12.

**`.claude/` tooling**
- hooks/doc_check.py, agents/doc-updater.md, doc_state.json, launch.json.
- Memory notes in `C:\Users\Chiara Clima\.claude\projects\C--Users-Chiara-Clima-brain-indexes-phd\memory\`: criticality-space.md, participant-continuous-space.md, never-overwrite-figures, journal-substance-only, and others.

**On GitHub branches, not main**
- `claude/peaceful-galileo-69exrj`: s1 descriptive, spectral and topography pipeline (the IEI code is on main).
- `claude/keen-albattani-c5lt9z`: ppr_topo4d, plus local commits 7a0f160 and e55a31c, not pushed.

**Scratch, not saved:** `redund.py` (s5).

**Results and documents**
- `Desktop\criticality_space_results\...`
- `Desktop\eeg preprocess photosensitive\photoparoxysmal analysis\...`
- Drive "phd / data analysis october 2026" (the Word docs and HTML pages listed above).

### (b) How the 4 axes are built, and which indices are kept or removed

1. **Frozen composite space** (`definition.py` v2, 2026-11-05)
   - Equal-weight mean of z, with theory signs. z vs a reference (NPS; Aya pre + placebo pre). Scaled ÷ max|value|.
   - Indices:
     - Power: +rel_delta, +rel_theta, −rel_beta, −rel_gamma, −alpha_peak_power, +acfw;
     - Avalanches: σ_bins, duration, ff, repertoire_per_avalanche, diversity;
     - Synchrony: gs_norm, ppc, dwpli, icoh;
     - Chaos: lzc, K, excess_kurtosis.
   - Rules: redundancy |ρ| ≥ 0.8 in 2 of 3 views; a measure must have a theoretical direction; blind to labels; never edited after seeing results.
   - Why: reusable on new databases such as autism.
2. **Per-category PC1 spaces (PS space, Aya space K)**
   - Greedy redundancy drop at |ρ| ≥ 0.8 on that dataset → rankit/z → PC1. The anchor fixes only the global sign; weights and relative signs come from the data.
   - Sets: Aya 37 (16/10/4/7), PS 32 (13/7/5/7). They are not nested in group A (37 = removed only if redundant in all 3 views).
3. **Removed as redundant (all views)**
   - aperiodic_offset (→ exponent), mean_size (→ σ), similarity (→ diversity), gs (→ gs_norm), metastability (→ _norm), pc/plv (→ ppc), cov_width_env (→ λmax_env), sdle_lambda (→ lzc).
   - Also identical by construction: RMS ↔ variance ↔ broadband power.
4. **Short windows (2 s, PPR)**
   - Avalanche minimal set: rate, mean_size, σ, repertoire_per_avalanche, diversity_mean.
   - Chaos minimal set: lzc, katz, renyi.
   - Not meaningful in 2 s: kurtosis, entropy production, sdle_decay.
   - Topographic axes: only local measures; MSE and K excluded; global indices excluded (BR, repertoire, power-law exponents, metastability, λmax, entropy production).
5. **Topographic 4D axes:** the same 4-step PC1 principle (s12 table).

### (c) Open questions and loose ends

- **Epochs and windows**
  - Equalise epochs across participants (41 or 56) vs within each participant; 4-epoch pieces (s6).
  - Check equal segment lengths for K and repertoire; equalise avalanche counts (subsampling or rarefaction) (s8).
- **Aya design**
  - The Aya pre already differs from the placebo pre (Edge-of-chaos base 5/5). Is the pre recorded before or after intake? (s3)
- **Chaos axis**
  - In the Aya K space, Rényi (−) and LZC (+) cancel, so the drug effect is invisible on the axis (s3).
  - In the PPR topography the chaos axis is noise-like irregularity, not chaos (s12).
  - What "chaos" means as a construct is unresolved.
- **Synchrony axis**
  - Misses the large zero-lag PPC/PC drop in Aya (s3).
  - Metastability flips sign between PS (+) and Aya (−) (s10).
- **Statistics**
  - Uncorrected Wilcoxon p-values in the 19-participant report (s3).
  - Direct Δaya vs Δplacebo tests are missing in several slides (s8).
  - Statistical power with n=5 PPRs (min p 0.0625) (s7).
- **Clustering:** re-cluster on normalised trajectory shape (s6).
- **IEI:** robust IEI switched off on 19/10; FDR NaN bug in `iei_group_tests` beta (s1).
- **Axis sets:** nest the per-space sets inside group A? (s3)
- **PS space:** loadings unstable with n=21; 2 dimensions for power and avalanches; regenerate the stale `photosensitive_band_spaces.html` (s10).
- **Slowing confound:** lzc and SDLE ≈ ACF slowing (ρ −0.90/−0.91); a partial correlation controlling for ACFW is suggested (s7).
- **Word docs:** the relative-delta row needs rewording to "partial" (s9).
- **PPR topography**
  - Push commits 7a0f160 and e55a31c; commit SDLE to the repo.
  - Run other PPRs and patients.
  - Possible muscle contamination at C3 and T3.
  - Power and chaos are multi-dimensional (4 and 3 PCs) (s12).
- **IPS config:** the 60 Hz mains frequency lies in the 55–70 Hz SNR noise band; labels without "Hz" are misparsed (s1).
- **Not read:** s7 before 2026-11-19 14:21; the early parts of s3, s11 and s12 are known only via compaction summaries or were not paged.
