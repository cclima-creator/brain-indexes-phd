# Project history, part 2: 12 Claude Code sessions (26 Oct–10 Dec 2026)

Source: transcripts read with `list_events` (read only). Sessions are named by the 3 characters that follow the shared prefix `session_01XvNSJ` (for example **3Sg** = `session_01XvNSJ3Sg…`).

Conventions:
- "PC" means the user's Windows machine. The repository there is `C:\Users\Chiara Clima\brain-indexes-phd`.
- "Cloud" means the `/home/user/brain-indexes-phd` container.
- All dates are 2026.
- **[uncertain]** marks something I could not verify from the transcript.

| Session | Dates | Where | Topic |
|---|---|---|---|
| 6AJ | 15 Oct (partial) → 9 Dec | PC | occipital ROI; Aya phase planes; PPR space for 9119460 |
| 3Sg | 26 Nov | PC | 4-min CIBIT talk (HTML presentation) |
| 2Wm | 26 Nov → 2 Dec | PC | PS/NPS data reorganisation, new PS preprocessing, PPR literature/atlas, PPR model |
| 3mj | 30 Nov → 7 Dec | PC | Aya participant trajectories: fast and multi-scale windows, reliability, attractors/flux |
| 1tc | 30 Nov | PC | Aya power redundancy + validity, comments on the pptx |
| 3Le | 1 Dec | Cloud | GitHub guide and "Code Update Explained" artifacts; CLAUDE.md rule |
| 2ew | 1 Dec | Cloud | Riassunto_per_Aya.docx |
| 2ZR | 1 Dec | Cloud | Does a real-data ppr_topo4d HTML exist? (no) |
| 3fN | 2 Dec | PC | 34-point tool publication plan |
| 48c | 8 → 9 Dec | Cloud | axes-construction workflow artifact + docx; avalanche sources; methodology paper v4 |
| 5s4 | 8 → 9 Dec | Cloud | "Indici di criticità EEG" artifact; methodology paper v2/v3 |
| 42r | 10 Dec | Cloud | trajpy 1.4.4 review and guide for the 4D space |

---

## 1. Per-session history

### 6AJ, "Ayahuasca space con medie" (PC; 15 Oct → 9 Dec)

**Coverage gap:** only 5 pages could be read. Paging further back failed with `Invalid before_id`, so anything between the session start and 15 Oct, and parts of the middle, are missing **[uncertain]**.

**15 Oct: occipital ROI for the IPS power analysis**
- Changes:
  - `config_ips.py` gained a `CHANNEL_SET` option: `None` asks at the console, or set it to `"all"` / `"occipital"`.
  - The ROI is O1, O2, P3, P4, Pz, T5, T6, with aliases P7 = T5 and P8 = T6.
  - `MAIN_IPS.py` applies the choice. Output goes to `OUT_DIR\occipital`.
  - `plot_ips.py` got 3 lines so it reads from the matching folder.
  - `topography.py`: with fewer than 12 channels it colours only the area covered by electrodes.
- Pushed to branch `claude/peaceful-galileo-69exrj`. Synthetic tests passed 14/14. Not run on real data.
- Caveats noted at the time:
  - FDR runs over 7 tests instead of about 20.
  - "Channel-mean" measures then describe only the posterior region.

**9 Dec: Aya phase planes (PC)**
- `criticality_space/aya_phase_planes.py` writes `phase_planes_composite.png` and `phase_planes_composite_individual.png` into `C:\Users\Chiara Clima\Desktop\criticality_space_results\ayahuasca_space\trajectories\`.
- Content: Aya and placebo means in the 6 planes of the 4 composites.

**9 Dec: PPR space for patient 9119460 (PC)**
- Script: `photosensitive/ppr_transition/ppr_space.py`. Output: `Desktop\criticality_space_results\photosensitive_space\ppr_space_9119460.html`, next to `photosensitive_space.html` and `photosensitive_band_spaces.html`.
- A `ppr-space` entry was added to `.claude/launch.json`.
- Axes: the 4 composites (Power, Avalanches, Synchrony, Edge of chaos).
- Phases: pre2 → pre1 → PPR → post, each the mean of 5 events ± SEM.
- At the user's request: 3D clouds per phase, and trajectories that join only the 4 phase means (no finer time steps).
- Numbers (matching fig09):
  - PPR: power +2.00, avalanches +1.20, synchrony +0.73, chaos −0.34.
  - Post: chaos +1.04.
- Not committed.

**9 Dec: avalanche boxplot collage**
- `psychedelics/avalanche_boxplot_collection.py` writes `Desktop\eeg preprocessed ayauasca\results\4_pre_during_post_placebo\1_avalanches\figures\boxplot_collection_avalanche_broadband.png`.
- It is a collage of the existing `boxplots_per_index` figures, which were not redrawn.
- Memory note: `reuse-pipeline-boxplots.md`.

### 3Sg, CIBIT talk (PC; 26 Nov 11:40–17:27)

**Goal:** a 4-minute talk at the CIBIT Annual Meeting on 27 Nov 2026.

**Inputs**
- `Desktop\criticality_space_results\presentation_videos\video2_three_phase_transitions.mp4`
- `...\video_ppr_transition_9119460_talk_v2.mp4`
- `Downloads\ppr_topo4d_9119460_ppr2_events.html`

**Narrative given by the user**
- Criticality theory leaves the brain's "phases" confused.
- Three transitions come from the literature: synchrony (async↔sync), avalanches, chaos (convergence↔divergence).
- A fourth, classic one: slow vs fast power, i.e. delta vs beta.
- The PS patient's trajectory in this space; the topology is more informative than the whole-brain average.

**Code** (`C:\Users\Chiara Clima\brain-indexes-phd\criticality_space\presentation_html\`)
- `build.py`, `template.html`, `engine.js`, `make_portraits.py` (stencil portraits).
- Rebuild with `python -m criticality_space.presentation_html.build`.

**Outputs** (`Desktop\criticality_space_results\presentation_html\`)
- `talk_minimal.html`: 11 slides, including an Einstein–Castelo-Branco handshake slide ("physics" / "neurosciences").
- `talk_minimal_no_handshake.html`: 10 slides.
- Both are self-contained and work offline. The cartoon version was deleted.

**Final slide content**
1. Title.
2. Criticality: a lattice with a "control parameter" slider.
3. At the critical point. A video plus a list of properties:
   - scale invariance (continuous zoom);
   - long-range temporal correlations (waves on water);
   - balance of segregation and integration;
   - memory.
   The "connectivity in space and time" item was removed.
4. "Do these properties remind you of something?"
5. Brain: 2 s per property.
6. Handshake.
7. "Which phases in the brain?"
8. Interactive axes:
   - Synchrony: E1/E2 electrodes.
   - Avalanches: avalanche topography.
   - Chaos: two overlapping EEG traces from nearby initial conditions that converge or diverge.
   - Slow↔fast: δ vs β.
9. PPR: 3D path, EEG at 80 µV, red–blue topographies.
10. Conclusions, "one space for many brain states". Conditions placed in the space:
    - resting state between pre1 and pre2;
    - epileptic seizure beyond the PPR;
    - meditation on the opposite side;
    - autism on the absorbing/stable side of the avalanche axis. This was the assistant's guess.
11. Thank you.

**Other**
- Memory note: `talk-html-cibit.md`.
- Caveat: the Einstein and handshake images are watermarked stock previews and are licensed. Do not put them online.

### 2Wm, PS/NPS data reorganisation and PPR work (PC; 26 Nov → 2 Dec)

**26 Nov: group reclassification and new PS**
- **19215995 and 19466864 moved PS → NPS.** 101 files were moved across all folders: raw, AFTER BRAINSTORM, rln, epo, MRI, 5components, component_review, full eeg ICA, and others.
  - Log: `photosensitive and not photosens\moved_PS_to_NPS_log.csv`.
  - All earlier PS/NPS results (criticality, chaos, sync) included them as PS and **must be re-run**.
- **6 new PS preprocessed:** 9224155, 9404732, 13013239, 19266074, 19280816, 24011521.
  - Run in local MATLAB R2022b + EEGLAB 2020.0 (`C:\toolbox\eeglab2020_0`) from the command line.
  - Script: `Desktop\eeg preprocess photosensitive\photoparoxysmal analysis\scripts\preprocess_new_ps.m`. Viewers: `view_new_ps.m`, `view_edf_ps.m`.
  - Continuous data to `routine photosens\EEG\preprocessing maually\rln`; epochs to `eeg photosensitive`.
  - 19280816: the first 2 s were cut.
- **The existing pipeline, checked against the EEGLAB history:**
  - 1 Hz high-pass (not 0.1);
  - no bad-channel interpolation;
  - notch 48–52 Hz;
  - epochs −1 to +11 s, i.e. 12 s, kept for comparability even though the user asked for 10 s.
- **Problems found:**
  - 13013239, 19266074 and 19280816 are recorded at **256 Hz**, while the others are at 1024 Hz. Indices above about 100 Hz are not comparable.
  - 9404732 has no IPS markers. It was later moved to a "maybe not rotina" folder.
- **PPR-by-type folders:** `photoparoxysmal analysis\PPR response by type\` holds generalised (10), occipital (2) and mixed (2).
- **19926626 and 19732303 (EDF only) are NPS** (the user judged this from eegplot) and were preprocessed.
  - EDF + separately read annotations give results identical to the Brainstorm export: 0 µV difference, markers within ≤ 5 ms (tested on 9202467).
- ICA components still to be chosen together **[open]**.

**30 Nov: clinical review of the new PS**
- 9224155: the only clinical note is bifrontal ~4 Hz spike-wave. No PPR documented and no diagnosis.
- **19266074: the user decided it is not PS → NPS.**
- 24011521: PPR at 10, 18 and 20 Hz, clean, good for study.
- 19917378 has an MRI only, no EEG.

**Documents (Drive, folder "data analysis october 2026" → "photoparioxismal phase analysis", https://drive.google.com/drive/folders/1UHDIH-VEn2_IIH_wgctv4ve5dIHlxt1J)**
- `PS_PPR_characteristics.docx`, later merged into `PS_NPS_patients_clinical_info.docx` (https://drive.google.com/file/d/1AX-puMbW0qtysd3kD6RXYVA5SftWPo72/view).
  - Contents: 14 PS, plus 11 old NPS and 4 new NPS, with PPR onsets and an artefact table.
- `PPR_literature_temporal_topographic.docx`, 7 pages, built from abstracts only (46 papers) (https://drive.google.com/file/d/18lQ_Q5Rm5lPql32TAdvVMtLFJeFCG-T2/view).
- PPR atlas:
  - artifact https://claude.ai/artifact/MX213sExTPPajA3fMwzR3q
  - local `Desktop\eeg preprocess photosensitive\photoparoxysmal analysis\ppr_atlas.html`
  - Propagation occipital → parietal → frontal; the thalamus is involved only when the PPR leads to a seizure (Moeller 2013).
- `PPR_phase_transition_todo_and_model.docx`, 7 pages, 2 Dec (https://drive.google.com/file/d/1s3-XnMgxOntrOsDeGQOvxmkJ0JwmXsjy/view).

**1 Dec: PPR model (written, not run on real data, not committed)**
- Location: `photosensitive/ppr_model/`, with `README_MODELLO.md`, `MAIN_DATA`, `MAIN_FIT_VALIDATE` and a fix to `prepost.py`.
- Structure:
  - Each region has a bistable (healthy/pathological) attractor, with λ = excitability. λ in (0,1) means PS; λ < 0 means NPS.
  - 6 Desikan-Killiany regions per hemisphere plus a hidden thalamus, linked by SLF/ILF/IFOF/callosal/thalamo-cortical paths.
  - Window of 2 s.
- Synthetic results:
  - λ recovered within ±0.1;
  - PPR prediction AUC 0.90 vs 0.69 for "frequency only";
  - PPR type correct in 67% of cases.
  - These are circular, because the model generated the data.
- Jansen-Rit node: alpha regime vs a 3–5 Hz spike-wave cycle, reached by raising excitation.

**2 Dec: the user halted the model**
- User: "no. non committare niente… there is a lot to think about before doing this model".
- The todo docx lists:
  - 5 tests to decide which axes are true phase transitions: jump, PS-specificity, hysteresis, early warning signals, flickering. The other axes become "complementary explanations".
  - Avalanche distributions in 2 s PPR windows only by pooling events and patients, without exponents.
  - σ via the MR estimator.
  - Threshold and bin fixed on the baseline.
  - 20 s segments, with eye state paired.
  - Full clean EEG recommended over 5 ICA components; the 5 components kept as a robustness check.
  - NPS controls at the same frequency, plus same-PS trains that gave no PPR.

### 3mj, Aya participant trajectories (PC; 30 Nov → 7 Dec)

**Goal:** detailed per-participant trajectories, Aya vs placebo, at fast time scales. The questions:
- common trajectories;
- recurrent states (attractors);
- repeated sequences;
- axes that lead other axes;
- pre / meditation / post differences.

**Scripts (PC only, not on GitHub)**
- In `psychedelics/participant_space/`: `fast_windows.py`, `fast_space.py`, `fast_dynamics.py`, `ms_windows.py`, `ms_space.py`, `ms_dynamics.py`, `ms_slow.py`, `ms_interleaved.py`.
- In the scratchpad: `report_figs.py` and `flussi_attrattori.html`.
- The assistant said on 1 Dec: "not on GitHub… much work is only on this computer". The last push was to `data/5compo-input`.

**Step 1: fast pilot on P01**
- Windows of 2 s with a 0.5 s step, from Hilbert envelopes and phases computed once on the continuous signal.
- Avalanches on 10 s windows.
- Output: `Desktop\criticality_space_results\ayahuasca_space\participant_windows_fast\P01\P01_fast_space.html` (plus `_av10`).
- How the axes were built:
  - pick the measures computable at that window;
  - drop redundant pairs at |ρ| ≥ 0.8, in the order of the space definition;
  - rank-normalise and z-score;
  - take PC1 per category;
  - **sign fixed so that the anchor measure has a positive loading: rel_delta (Power), sigma_bins (Avalanches), gs_norm (Synchrony), lzc (Chaos)**;
  - pilot fitted on P01's windows only.
- P01 results:
  - power leads chaos by 1–5 s in meditation on both days (Aya z = 9.3, placebo z = 5.1);
  - no slow rotations and no repeated sequences;
  - 9 of 252 tests survive FDR (p from z vs 200 surrogates).
- Why σ fails here:
  - σ needs many avalanches: about 5800 per 6 min block, about 30 per 2 s window.
  - Adjacent-window ρ ≈ 0.1–0.2.
  - Avalanche PC1 is dominated by shared estimation error (ρ = 0.12).
  - Fano factor improves with window length: 0.45 at 2 s, 0.72 at 10 s.

**Step 2: decisions for the multi-scale space ("ms")**
- Each measure is computed on the shortest window where split-half reliability (Spearman-Brown) passes the threshold.
  - Threshold set to 0.75, later lowered to **0.5** (Koo & Li 2016).
  - Candidate windows: 2, 5, 10, 20, 30, 60 s and 6 min.
- All measures are put on a common 0.5 s grid. Windows collect W seconds of valid data across gaps.
- **Normalisation: on each participant's own pre** (user decision).
- PC1 is fitted on all windows of all 19 participants.
- Slow measures are computed over the full 6 min ("do it on 6 min even if it takes hours").

**Reliability method change (1 Dec)**
- Consecutive halves underestimated reliability, because they mix real state change with noise.
- Interleaved 0.5 s halves (even vs odd) were used instead. Table: `reliability_interleaved.xlsx`.

| Measure | First window with interleaved reliability ≥ 0.5 |
|---|---|
| Power, avalanches/s | 2 s (0.75–0.85) |
| LZC | 2 s (0.56) |
| Synchrony (gs, pc, pli, wpli, icoh) | 5 s (0.52–0.58) |
| Avalanche size, duration, repertoire, diversity | 5–10 s |
| FOOOF exponent, offset, alpha peak power | 10 s (~0.66) |
| Kurtosis | 10 s |
| Katz, Rényi | 20 s |
| sigma_bins, ff | 60 s |
| σ ancestors, σ geometric, skew, metastability, alpha peak frequency | never (pure noise) |

**Outputs and results**
- **v1** HTML: `Traiettorie_multiscala_19_partecipanti.zip`, 16 MB (https://drive.google.com/file/d/1q6eUYouMjsTtayj6WnMFD5ID4326CFYZ/view).
- **v2** (interleaved windows) in `Desktop\criticality_space_results\ayahuasca_space\participant_windows_multiscale_v2\`: `Traiettorie_multiscala_v2_19_partecipanti.zip` (https://drive.google.com/file/d/17VjQJm_mRP3AAssXn_UVhz7UuuPUae6l/view).
- Variance explained by phase alone, v1 → v2:
  - Power 63% → 41%;
  - Avalanches 87% → 55%;
  - Synchrony 94% → 55%;
  - Chaos 78% → 77% (still dominated by 6-min SDLE/MSE/K).
- **Findings that hold in v1 and v2:**
  - Aya chaos axis higher in roughly the first 28 min of meditation (trend: q ≈ .12 in v1, ≈ .18 in v2).
  - Under Aya, participants share time courses for Power, Avalanches and Chaos; under placebo only for Power.
    - Method: ρ of each curve vs the mean of the others.
    - Control: 200 circular shifts of 5–55 min, then Wilcoxon.
  - Power varies less in meditation with Aya (q = .02 v1, .024 v2).
  - **No distinct attractors:** one well in every plane and phase. The 8 GMM states mostly mirror session phases (dwell time 2.8 s vs 2.3 s by chance).
  - No repeated sequences.
  - No Aya vs placebo difference after correction.
- **v2 changes:**
  - The v1 "avalanches → chaos at rest" result (16–18/17–18 participants) disappears. It was really "avalanche rate → LZC", because the v1 avalanche axis was rate-dominated (loading −0.99).
  - Two v1 results were artefacts of the 6-min measures: sync leading power under placebo, and common sync under Aya.
  - The placebo avalanche drop in meditation becomes significant (q = .014).
  - A power → chaos trend at rest at 2–10 s (q ≈ .07).
- A rounding artefact (a fake two-well sync landscape at rest) was found and fixed.
- **Axis units:**
  - In the HTML, mean, course and state figures: 0 = the participant's pre.
  - In circulation, flux and landscape figures: z within participant × phase.
  - Flux keeps only directed motion and removes mean reversion.

**Documents**
- Drive folder `aya` inside "data analysis october 2026": https://drive.google.com/drive/folders/1bkCrKyhvZj4CleUpwYfqKuHHGF7LaLGe
  - `Dinamica_veloce_P01_domande_di_ricerca.docx`
  - `Affidabilita_finestre_spiegazione.docx`
  - `Traiettorie_attrattori_risultati_v1.docx` (10 sections, 8 figures)
  - `Traiettorie_attrattori_risultati_v2.docx` (https://drive.google.com/file/d/15JYkDaQbeGKuHhAaviM8kYa013uHJ2X-/view)
- Slide figure: `report_figs\fig_interleaved_split.png`.
- Artifact "flussi e attrattori" (maths of flux and attractors): https://claude.ai/artifact/QNxtXa17YjxHsLCSYZX6H6
- Memory: `fast-trajectory.md`.

### 1tc, Aya power redundancy and validity (PC; 30 Nov)

**Input:** `C:\Users\Chiara Clima\Downloads\conclusions_aya (1).pptx` (slides 3–27 are about power).

**New scripts (not committed)**
- `psychedelics/power_redundancy.py` → `results/power_redundancy/`
- `psychedelics/power_validity.py` → `results/power_validity/`

**Redundancy**
- Data: 17 subjects × 10 blocks (study 8), 55 power indices → 36 families.
- Reduced set of 16 indices: RMS; abs delta/alpha/beta/gamma; rel theta/beta; alpha peak power and frequency; aperiodic exponent; knee; kurtosis BB; non-stationarity BB; ACF width BB; skewness BB; SNR.
- Max within-subject |ρ| = 0.80.

**Validity**
- 13/15 indices reliable (0.81–0.99).
- Eye proxy flat; muscle proxy equal across conditions.
- No aya vs placebo difference and no interaction after correction (q ≥ 0.69, W ≤ 0.14). The interaction is tested as Friedman on aya − pla.
- At 7–13 min: theta/alpha rises and alpha shifts anterior, with no slowing.
- The kurtosis difference at 7–13 min (r = −0.75) survives the proxies.
- Blocks cover 67–113 min post-dose.

**Comments on the pptx**
- "Theta only in aya" is unsupported (p = 0.31).
- Delta in study 5 (q = 0.02) is missing from the pptx and does not replicate in 8c.
- Double-counted measures: RMS ≈ broadband power; kurtosis ≈ fraction beyond 3 SD; rel alpha ≈ alpha peak power.

**User rules recorded in memory**
- The ceremony is eyes-closed meditation in silence.
- "Check existing measures before proposing new ones."

**Documents** (`Desktop\eeg preprocessed ayauasca\results\`): `Power_aya_placebo_sintesi_commenti.docx`, `_tecnico_IT.docx`, `_guide_EN.docx`, `_guide_EN_v2.docx`.

**Memory files:** `power-redundancy.md`, `check-existing-before-new-measures.md`, `ayahuasca-database.md`.

### 3Le, GitHub orientation (cloud; 1 Dec)

- The repo had 68 files and 50 commits (24 Sep – 28 Oct). `main` and `claude/elegant-hamilton-3x4wnf` were identical (d878fd7).
- Artifact "GitHub guide": https://claude.ai/artifact/FdeSXuddZHy8cWgFBu1vJV
- Artifact "Code Update Explained" (Italian, one card per file): https://claude.ai/artifact/8M2HBmKjDbWMJHoTqsHs4f
- `CLAUDE.md` rule: update that artifact on every code change. Pushed to `claude/elegant-hamilton-3x4wnf`.
- **[open]** merge it into main.

### 2ew, summary for the Aya team (cloud; 1 Dec)

- `Riassunto_per_Aya.docx` in the repo root, on branch `claude/admiring-bardeen-f0qd7i`, about 4 pages.
- Aya content:
  - 52 indices on the mean of 16 electrodes, and over time;
  - topology and redundancy;
  - single-participant and collective spaces each built on their own PC1, **so the two spaces differ**;
  - trajectories, attractors, reliability.
- PS/NPS content:
  - the PS/NPS split was wrong, so **all initial results must be redone**;
  - how a PPR evolves; occipital vs generalised; mixed types becoming generalised at high frequencies.
- Additions the assistant flagged as its own: critical slowing down hypothesis, Mann-Whitney + FDR, occipital ROI.

### 2ZR (cloud; 1 Dec, one exchange)

**Question:** does a real-data version of `ppr_topo4d_DEMO_simulato.html` exist? **No.**

**What exists on branch `claude/keen-albattani-c5lt9z`** (commits 55c460c, 09c2f51, 7102a3a, 7d26da9, 25 Nov)
- `photosensitive/ppr_topo4d.py`, `ppr_topo4d_template.html`, `ppr_topo4d_demo.py`
- `ppr_plan/ppr_topo4d_DEMO_simulato.html`, `ppr_plan/PPR_transizione_di_fase_piano.docx`

**Local (per-electrode) measures in the topo4d app**

| Axis | Measure |
|---|---|
| Power | median frequency (SEF50, 1–45 Hz) |
| Synchrony | wPLI node strength above a noise 99th-percentile chance level, plus driving SNR |
| Chaos | lzc_ns (LZ divided by phase-surrogate LZ) |
| Avalanches | rate, leader, reach |

- Head colour = mean z of the axis measures vs pre2.
- Windows: 1 s; synchrony and avalanches 2 s; step 0.1 s. `--csd` is recommended.

**Command:** `python -m photosensitive.ppr_topo4d --file sogg.set --onset 132.4 --end 135.1 --stim-on 128.0 --stim-off 138.0 --stim-freq 18 --patient 9119460 --ppr-label "PPR 1" --csd --out ...`. It must run on the PC with full-rank data.

Note: the PC later had `Downloads\ppr_topo4d_9119460_ppr2_events.html` (used in 3Sg), so a real-data version was produced on the PC at some point **[uncertain when]**.

### 3fN, tool publication plan (PC; 2 Dec)

A 34-point plan, in phases:
- **Phase 0:** IP, licence, name, v1 scope.
- **Phase 1, scientific:**
  - redundancy at |r| > 0.9 across datasets;
  - **normalisation (user data vs a normative reference) is the key decision**;
  - dependence on channels, sampling rate and epochs;
  - minimum window per index;
  - synthetic validation.
- **Phase 2:** separate the core from study code; regression tests.
- **Phase 3, architecture:**
  - A: pip package that generates HTML;
  - B: local app with a localhost GUI;
  - C: upload server (avoid, for privacy);
  - D: browser viewer;
  - recommendation **A + B + D**.
- **Phase 4:** MNE `.set` reader, view modes.
- **Phase 5:** privacy, local-only processing.
- **Phase 6:** Zenodo DOI, CITATION.cff. Sequence: preprint → methods paper (NeuroImage / J Neurosci Methods / eLife) → JOSS.
- **Phase 7:** MkDocs/Sphinx site.
- **Phase 8:** CI and beta testers.

**Outputs** (`Desktop\criticality_space_results\tool_publication\`)
- `Tool_publication_plan_EN.docx`, 5 pages: BSD-3 for code, CC-BY for docs, "research use only, not a medical device".
- `Next_steps_tool_PPR_aya.pptx`, 8 slides:
  1. publish the method;
  2. PS vs NPS as a subcritical Hopf bifurcation (patient 9119460);
  3. Aya attractors.
- `html\` and `_build\` subfolders.
- Memory: `tool-publication.md`.

### 48c, axes workflow + avalanche methodology + paper v4 (cloud; 8 → 9 Dec)

**8 Dec: axes-construction workflow**
- Artifact "Construction of the four axes": https://claude.ai/artifact/L8Pq1PjbsJ2SuFJgNvZDND
- Word: `docs/axes_workflow/Axes_construction_workflow.docx`, 5 landscape pages. The source text is in `docs/axes_workflow/content.py`, so editing it regenerates both the Word file and the page.
- Committed on branch `claude/vibrant-rubin-ak2tyk`.
- **The user's 4 steps:**
  1. categories, with sub/critical/supercritical curves and references from O'Byrne & Jerbi 2022;
  2. indices: a table of 24;
  3. correlation matrix, dropping |ρ| ≥ 0.8;
  4. PC1 = axis.
- Additions the assistant proposed:
  - the threshold applies to |ρ|, and of a redundant pair the more common or more interpretable index is kept;
  - z-score before PCA;
  - fix the PC1 sign so that higher = "more" of that category;
  - report the variance explained by PC1.
- Placement: DFA and fE/I in Chaos (as in the repo); aperiodic exponent in Power.
- The step 3 and 4 figures are simulated, because the real matrix and data were not in the repo **[open]**.

**Avalanche sources and own choices**
1. z-score per channel (Shriki 2013; Maschke 2024).
2. Threshold = point of divergence from the Gaussian (Shriki 2013; Maschke 2024).
   - **Own choice:** the first bin beyond 1 SD where the fitted Gaussian falls below the group's 95% bootstrap CI, averaged over the ± sides.
   - Result: 1.7 SD for PS and 1.9 SD for NPS (fig A1: 1.72 / 1.85). A reviewer may ask for a common threshold.
3. Event = peak of the excursion (Shriki; edgeofpy). Alternative: the excursion mode (Sorrentino 2021).
4. Avalanche = events separated by ≤ 1 bin.

Configuration (`config_ips_avalan.py`):
- `BIN_SAMPLES` (at 1024 Hz): broadband 2, delta 8, theta 4, alpha 2, beta 2, gamma 1;
- `MAX_IEI` 8 ms;
- IEI-based bin disabled on 19 Oct.

**Time bin for the tool, as the user framed it**
1. Mean IEI (Beggs & Plenz).
2. Two-Gaussian fit on log IEI:
   - the assistant corrected the draft: **short = intra-avalanche, long = inter-avalanche**;
   - the code uses the crossing point of the two Gaussians, while the draft says "average intra".
3. **(Suggested)** a hyperparameter sweep to check robustness.

**"Is this exactly how we implemented it?" No: five differences between `power_law.py` / `MAIN_IPS_AVALAN.py` and Clauset 2009**
1. τ, α and DCC use x_min = the data minimum (`XMIN = "min"`). The Clauset KS x_min is only a diagnostic (`clauset_*` columns).
2. The bootstrap p is computed only for the main fit: 100 replicas, `refit_xmin=False`. The full Clauset procedure runs only if `XMIN = None`.
3. Two model comparisons:
   - `compare_distributions`: Vuong, plus χ² for the truncated power law;
   - `compare_all_distributions`: all pairs, giving best model and confidence strong / moderate / ambiguous.
4. Extras beyond Clauset:
   - PL range: the widest range with p ≥ 0.1, ≥ 0.5 decades and ≥ 30 avalanches (Marshall 2016; Ma 2019);
   - log-log error metrics;
   - DCC by least squares (Friedman 2012).
5. No final decision rule exists in the code. "≥ 2 decades" was the assistant's own proposal.

**9 Dec: methodology paper v4** (orange notes = edits to make; blue = doubts, answered in a separate file)
- Section order: 5 Power, 6 Synchronization, 7 Avalanches, 8 Chaos.
- Power is no longer called the "reference". It is described as the most used category and as the slow↔fast transition.
- New 5.1: stationarity and quality checks.
- Figures 1–15 redone on synthetic data. Figures with real data were "parked" for the example section.
- 15 references added.
- Flags:
  - no λmax validation on scalp EEG, so it is presented as exploratory;
  - "truncated PL preferred in the example dataset" was written at the user's request and needs verifying;
  - `sigma_ancestors` is still computed although it is not used for the axes;
  - the SNR noise band of 55–70 Hz contains 60 Hz mains.
- `Risposte_dubbi_methodology_paper.docx` answers 16 doubts. Example: epochs are concatenated with only 1 s trimmed per side, so jumps remain at the joins. Proposal: demean each epoch and drop DFA windows that span a join.
- Drive (main folder):
  - `methodology_paper_v4.docx`, compressed to 5.7 MB from about 20 MB: https://drive.google.com/file/d/1HceOMXhm3wlFW0OZwW10Bx0rmEcgYuss/view
  - `Risposte_dubbi…`: https://drive.google.com/file/d/1vRKwZNtO13BjnIhqEfxYXTF1-YDOsnF-/view
- Section 10, "Applications and examples": 10.1 single index, 10.2 clusters (figure missing), 10.3 trajectories and the window per index, 10.4 topography. Figures 16–21.
- Answers given:
  - Windows are recomputed per dataset.
  - The PPR app step is 0.1 s, not 1 ms. The real resolution is the window.
  - **Trajectory resolution is set by the longest minimum window among the axis indices.**
  - The topographic "avalanche" head is a local indicator, not the avalanche axis.
  - topo4d pathways = the 12 most frequent i→j transitions between consecutive bins. Leader = the fraction of avalanches with ≥ 2 electrodes that start at that electrode.

### 5s4, index reference artifact + methodology paper v2/v3 (cloud; 8 → 9 Dec)

**Artifact "Indici di criticità EEG":** https://claude.ai/artifact/HUmq6y6nu9CMt1VZe4Fmbq
- Every index with its code column, function, formula (63 formulas, KaTeX-checked), validity conditions, sources and comments.
- Refined over about 15 comment rounds:
  - **pure methodology**: every reference to the user's data and databases removed;
  - Power first;
  - avalanches ordered: definition → Clauset goodness-of-fit → **user decides** whether to keep the PL-dependent indices (τ, α, 1/σνz, DCC, reusing x_min and cutoffs from the GoF step) → indices that do not need a PL (branching ratio, Fano factor, repertoire);
  - "avalanche dynamics" card removed;
  - σ: Beggs & Plenz vs Sorrentino. On the example avalanche 2, 4, 3, 2, 1 they give σ = 2.0 vs σ = 0.84. Wilting-Priesemann removed. σ reported as a sweep over 4–35 ms bins (`branching_ratio_bins`);
  - Fano: a two-slope FF(W) figure;
  - synchrony split into zero-lag-sensitive (Kuramoto, PC, PLV, PPC) and insensitive (PLI, wPLI, dwPLI, iCOH), with a "which to keep" card;
  - fE/I optional and outside the axes;
  - λmax (Dahmen) vs the Lyapunov exponent λ1 (Rosenstein; in the code but not run in the pipeline);
  - the stimulus-SNR card and PPR-specific text removed.
- **Code issues flagged:**
  - 5-ICA-component channels have rank ≤ 5, which affects λmax, the participation ratio and Kuramoto/PC/PLV;
  - chaos concatenates epochs with different stimulus frequencies, so there is a jump every 10 s;
  - the aperiodic exponent is computed two ways (chaos `fixed` on 2 s Welch; power `knee` on the whole epoch), and the values are not interchangeable;
  - PLV is computed across epochs that each have a different stimulus frequency;
  - group-specific thresholds make counts non-comparable.

**Paper**
- `methodology_paper_v2.docx`: English, about 6000 words, 12 figures. Sections: intro, 4D space, categories, shared conventions, Power, Avalanches, Chaos, Sync, Table 1.
- `methodology_paper_v3.docx`:
  - "Four observations", including "what we can see, we can understand" (Tufte 1983);
  - references added: Deco & Jirsa 2012, di Santo 2018, Toker 2022, Jirsa 2014, Arviv 2016, Meisel 2012;
  - Table 1 without the "Needs PL" and "Zero-lag" columns.
- v3 is on Drive in "software publication" (folder id 11MIo6TA_ZTDUBdTqpMYIQJhjBXqiPMGb): https://drive.google.com/file/d/1g0AIByX8bU2Ew2oRD6Yi3OhVBdgtO_xy/view
- **Target journals:** Frontiers in Bioinformatics or J Neurosci Methods. The style is concise and friendly.
- **Plan:** a descriptive index part first; then "what the user can do" (clusters in time and space, trajectories with a methodology for choosing windows, topology); then examples from PS or Aya; then a real software release.
- The references were written from memory and must be checked.

### 42r, trajpy review (cloud; 10 Dec, branch `claude/admiring-fermi-fajclz`)

**Bugs found in trajpy 1.4.4**
- ensemble MSD is not an ensemble average;
- wrong normalisation of the time-averaged MSD;
- elementwise sqrt in the gyration tensor;
- fractal dimension uses N = size;
- cumulative VACF;
- confinement probability returns 1 − P;
- `unfold` uses the first position;
- eigenvalues sorted in place.

**Checks on 40 simulated Brownian paths**
- Gaussianity −0.50 in 2D and −0.87 in 4D; it should be 0.
- D: trajpy 0.57 ± 2.32, vs 0.499 ± 0.020 from the MSD (true value 0.5).
- Negative gyration eigenvalues in 2 of 40 paths.

**Output:** `docs/Guida_TrajPy.docx` (16 pages, 13 figures) and `docs/guida_trajpy_src/traj4d.py`.

**Section 6, for the 4D space (each axis = PC1 of a category)**
- SD of α with 30 points: 1D 0.27, 2D 0.19, 4D 0.13.
- Reduce dimensions only for interpretation. Example: α in 4D = 1.36 vs per-axis 1.69 / 0.96 / 0.50 / 0.61.
- **Overlapping windows produce a fake α ≈ 2. Use non-overlapping points.**
- z-score each axis and fix each PC1 sign.

---

## 2. The project diary

- **Location:** the Claude Doc "brain-indexes-phd — Diario del progetto / Project Journal", https://claude.ai/artifact/9BkDsKknQG6gwoyc9Ewbne (doc 42492ef2-fa34-4ba0-bae4-309437ec091f; rev 117 when read). Bilingual IT/EN.
- **Sections:**
  - 0 usage; 1 overview; 2 code structure; 3 indices;
  - 4 photosensitivity (4.1–4.6); 5 ayahuasca (5.1–5.8);
  - 6 spaces and PCA; 7 decisions table; 8 chronology (about 70 commits); 9 automatic update log.
- **How it is kept current:**
  - A Stop hook, `.claude/hooks/doc_check.py`, is registered in `.claude/settings.json`. It fingerprints .py/.m/.js/.md files.
  - The `doc-updater` agent (`.claude/agents/doc-updater.md`) writes the update.
  - Sessions report "diario aggiornato" when code changes (2Wm, 6AJ) and skip the update when only documents changed (3mj).
- **Separate local memory:** `C:\Users\Chiara Clima\.claude\projects\C--Users-Chiara-Clima-brain-indexes-phd\memory\` with `MEMORY.md` as the index. Notes include:
  - talk-html-cibit, fast-trajectory, power-redundancy, check-existing-before-new-measures;
  - ayahuasca-database, tool-publication, reuse-pipeline-boxplots.

**Key diary facts**
- **Datasets:**
  - IPS: 10 PS vs 11 NPS before the reclassification, 5 ICA components, 12 s epochs.
  - Full photoparoxysmal EEG: 21 channels at 1024 Hz.
  - Aya: 16 channels, 250 Hz, 5 s epochs; PRE/POST 6 min, DURING 60 min.
  - Software: Python env `miniconda3/envs/eeg_mse`; MATLAB R2022b + EEGLAB 2020_0.
- **4D space v2, frozen 2026-11-05** (`definition.py`, `build_space.py`):
  - 4 composites with theory-given signs and equal weights;
  - redundant measures (|ρ| ≥ 0.8) dropped;
  - z vs a reference (NPS for PS; Aya pre + placebo pre);
  - axes scaled to −1..+1.
- **Group results:**
  - Chaos PS vs NPS d = 1.39 (Holm .033).
  - PS PCA: 52 → 29 measures. Horn keeps PC1 and PC2; PC2 d = 1.58, p = .003.
  - PLS-DA LOO 43% (overfits).
  - Aya PCA (study 8): 34 measures, 6 PCs; space C = PC6/PC2/PC1, permutation p = .001.
  - Band spaces: PS chaos theta d = −1.69 (Holm .035).
- **Measures per axis in the correlation sets:** Aya 16/10/4/7, PS 13/7/5/7.
- **Participant space (section 5.5):**
  - correlation of own axes with group axes: Power 0.50, Avalanches 0.89, Synchrony 0.78, Chaos 0.90;
  - P01 PC1 variance 36 / 35 / 30 / 42%;
  - n = 19: Power with placebo +0.79 (p = 0.002);
  - `clusters.py` k = 2.
- **Caveat:** these PS results predate the PS→NPS moves of 26–30 Nov.

---

## 3. Tool publication plan (consolidated)

1. **Methodology paper:** descriptive and tutorial in style, for Frontiers in Bioinformatics or J Neurosci Methods.
   - Versions: v2/v3 (5s4) → v4 + Section 10 examples (48c).
   - On Drive: "software publication" for v3, the main folder for v4.
   - Sequence in 3fN: preprint → methods paper → JOSS once software exists.
2. **Software:**
   - pip package that generates HTML, plus a local GUI on localhost, plus a browser viewer. No upload server.
   - Licences: BSD-3 for code, CC-BY for docs, Zenodo DOI, "not a medical device".
3. **Scientific prerequisites still to do:**
   - a normalisation strategy (normative reference);
   - minimum windows per index, recomputed per dataset;
   - acquisition dependence;
   - synthetic validation;
   - redundancy across datasets.
4. **Teaching artifacts:**
   - Indici di criticità EEG (HUmq6y6nu9CMt1VZe4Fmbq)
   - Construction of the four axes (L8Pq1PjbsJ2SuFJgNvZDND)
   - flussi e attrattori (QNxtXa17YjxHsLCSYZX6H6)
   - TrajPy guide

---

## 4. Cross-session synthesis

### (a) Scripts and outputs that exist only on the PC (not on GitHub, or not committed)

| File (repo-relative unless absolute) | Session | Status |
|---|---|---|
| `psychedelics/participant_space/{fast_windows,fast_space,fast_dynamics,ms_windows,ms_space,ms_dynamics,ms_slow,ms_interleaved}.py` | 3mj | stated "not on GitHub" (1 Dec) |
| `report_figs.py`, `flussi_attrattori.html` in the PC Claude scratchpad (`C:\Users\CHIARA~1\AppData\Local\Temp\claude\…\scratchpad\`) | 3mj | temp folder, at risk of loss |
| `psychedelics/power_redundancy.py`, `psychedelics/power_validity.py` | 1tc | not committed |
| `criticality_space/presentation_html/{build.py,template.html,engine.js,make_portraits.py}` | 3Sg | no commit seen **[uncertain]** |
| `criticality_space/aya_phase_planes.py` | 6AJ | no commit seen **[uncertain]** |
| `photosensitive/ppr_transition/ppr_space.py`, `.claude/launch.json` entry | 6AJ | "Non ho fatto commit" |
| `psychedelics/avalanche_boxplot_collection.py` | 6AJ | no commit seen **[uncertain]** |
| `photosensitive/ppr_model/*` (README_MODELLO.md, MAIN_DATA, MAIN_FIT_VALIDATE, prepost.py fix) | 2Wm | explicitly not committed; user said do not commit |
| `Desktop\eeg preprocess photosensitive\photoparoxysmal analysis\scripts\{preprocess_new_ps.m,view_new_ps.m,view_edf_ps.m}` | 2Wm | outside the repo |
| `C:\Users\CHIARA~1\AppData\Local\Temp\ps_reorg\{make_doc.js,ppr_lit.js}` | 2Wm | temp folder |
| Tool publication `_build\` scripts in `Desktop\criticality_space_results\tool_publication\` | 3fN | outside the repo |

On cloud branches only (not merged into main):
- `claude/keen-albattani-c5lt9z` (ppr_topo4d)
- `claude/vibrant-rubin-ak2tyk` (docs/axes_workflow, paper v4)
- `claude/admiring-fermi-fajclz` (trajpy guide)
- `claude/admiring-bardeen-f0qd7i` (Riassunto_per_Aya)
- `claude/elegant-hamilton-3x4wnf` (CLAUDE.md)
- `claude/peaceful-galileo-69exrj` (occipital ROI)
- `data/5compo-input` (the last PC push)

### (b) Consolidated decisions on the 4 axes

1. **Categories:** Power (slow↔fast, delta vs beta), Avalanches, Synchrony, Chaos (edge of chaos). Order in the paper: Power, Synchronization, Avalanches, Chaos (v4).
2. **Two constructions coexist:**
   - (i) the **frozen group space v2** (5 Nov): theory-signed composites, equal weights, z vs reference, scaled to −1..1;
   - (ii) **PC1 per category**: after redundancy pruning (|ρ| ≥ 0.8, in the definition order), rank / z-transform, PCA. This is used in the participant spaces and in the paper workflow, and recommended in 48c (z-score first, report the variance explained).
3. **Sign:** fixed so that the anchor has a positive loading: rel_delta (Power), sigma_bins (Avalanches), gs_norm (Synchrony), lzc (Chaos). This is oriented like the group axis.
   - Consequence: positive Power = more delta (slow). In 3mj "alpha drop → power axis" was read accordingly.
4. **Placement of indices:** the aperiodic exponent sits in Power; DFA in Chaos; fE/I is optional and outside the axes; λmax is exploratory; `sigma_ancestors` is not used for the axes.
5. **Synchrony:** the user may keep only zero-lag-insensitive indices (PLI, wPLI, dwPLI, iCOH) when volume conduction is a concern.
6. **Avalanches:**
   - z per channel;
   - Gaussian-divergence threshold, group-specific (PS 1.7 / NPS 1.9);
   - peak events;
   - fixed bins;
   - Clauset GoF before any PL-dependent index, with the user choosing whether to keep them;
   - σ reported over a bin sweep.
7. **Per-participant space:**
   - PC1 is fitted on all windows of all participants;
   - normalisation on each participant's own pre;
   - each index uses its own minimum reliable window: interleaved split-half ≥ 0.5, on a 0.5 s grid;
   - trajectory resolution = the longest minimum window among the axis indices;
   - noisy indices stay on the 6 min blocks.
8. **Trajectory analysis:**
   - use non-overlapping points (overlap fakes α ≈ 2);
   - work in 4D and reduce dimensions only for interpretation;
   - do not trust trajpy 1.4.4 without the fixes.
9. **PPR space:** the 4 composites, with trajectories through the means of 4 phase windows (pre2, pre1, PPR, post).

### (c) Open questions and to-dos

- **Re-run all PS vs NPS results** after the reclassifications:
  - 19215995 and 19466864 moved to NPS;
  - 19266074 to NPS;
  - 19926626 and 19732303 added to NPS;
  - new PS added (9224155 and 9404732 doubtful).
  - The diary's PS group results (d = 1.39, etc.) predate these changes.
- Choose the ICA components for the new patients. Decide on 256 Hz files: resample, or exclude high-frequency indices.
- Group-specific vs common avalanche threshold (reviewer risk).
- Concatenation jumps in chaos/DFA; the two definitions of the aperiodic exponent; rank ≤ 5 effects; PLV across stimulus frequencies.
- Which axes are true phase transitions: the 5 tests in the PPR todo docx. The PPR model is on hold.
- Is the avalanche axis worth keeping at fast scales? σ is noise below 60 s. Should the avalanche axis use only reliable measures (Fano, size)?
- Aya:
  - only trends for the chaos axis (q ≈ .18);
  - no attractors;
  - the v1 "avalanches → chaos" claim must be rephrased as rate → LZC.
- Paper:
  - check the references written from memory;
  - the cluster figure (10.2) is missing;
  - verify "truncated PL preferred";
  - convert the formulas to Word equations;
  - the open question on replacing the schema figure (5s4).
- Software:
  - normative-reference normalisation;
  - architecture A+B+D;
  - licence and name still to fix.
- Git:
  - merge the cloud branches and CLAUDE.md;
  - push the PC-only scripts listed in (a).
- 6AJ history before 15 Oct is unreadable **[uncertain]**.
