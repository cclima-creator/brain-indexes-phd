# Acute Biphasic Effects of Ayahuasca
- Schenberg EE, Alexandre JFM, Filev R, Cravo AM, Sato JR, Muthukumaraswamy SD, Yonamine M, Waguespack M, Lomnicka I, Barker SA, da Silveira DX; 2015; PLoS ONE 10(9): e0137202; DOI 10.1371/journal.pone.0137202; PMC4589238 (read via PubMed Central; no Drive copy)
- Type: empirical (open-label pharmaco-EEG + plasma pharmacokinetics)
- Read: full (main text and figure captions; no supplement)

## Question
How do EEG oscillations change over the first 2 h after drinking liquid ayahuasca, and which alkaloids (DMT, harmine, harmaline, THH and metabolites) track these changes?

## Data and methods
- 20 experienced ayahuasca users (8 women), recruited; one man excluded before drinking (noisy baseline), two whole EEG datasets discarded for movement (so about 17 EEG datasets; exact analysed n not restated). Plasma from 16. Mean lifetime ayahuasca uses 96.7 (range 5-500).
- **Open label, no placebo**, laboratory room, seated, eyes closed "resting-state", two researchers and a nurse present.
- Brew: UDV "Hoasca", concentrated to 50%. Doses (mg/kg): DMT 1.39, harmine 4.58, harmaline 0.75, THH 5.43 (mean ~300 mg harmine ingested).
- EEG: 64-ch actiCHamp, ref Cz then common average, 2 kHz, no online filter, battery-powered. Ten-minute windows preceding each blood sample: baseline (T0) and 25, 50, 75, 100, 125 min. Downsample to 500 Hz, FIR 0.5-150 Hz, manual bad-segment removal (data loss 4.6-14.8% per window), spherical-spline interpolation, 3-s epochs, Infomax ICA with removal of line, muscle and ocular components.
- Spectra: Hanning 1-30 Hz; multitaper (±10 Hz smoothing) 30-100 Hz. Bands: delta 1-4, theta 4-8, alpha 8-13, beta 13-30, slow gamma 30-50, fast gamma 50-100 Hz. Absolute power (no normalisation stated).
- Stats: permutation F test over time (5000 permutations) with cluster correction; Dunnett post hoc vs baseline. GLMs of band power on plasma concentration of each compound, cluster-corrected. Effect sizes partial eta^2, Cohen's d.

## Main results
- Pharmacokinetics (Tmax, mean min): DMT 133, harmine 150, harmaline 161, THH 191; group-average curves: harmine peak ~50 min, DMT ~75 min, harmaline plateau ~100 min, THH ~150 min. All but one participant vomited (mean 95 min). Harmaline Tmax correlated with time to vomit (R^2 = 0.28).
- **Alpha decrease** at left parieto-occipital electrodes (P7, PO7, O1, O2/Oz cluster, p = 0.04, partial eta^2 = 0.15), significant at 50 min only.
- No delta/theta change; beta cluster at left fronto-temporal sites did not survive post hoc.
- **Gamma increases** after 75-125 min: slow gamma (3 clusters, partial eta^2 0.22-0.31, mainly 100 min) and fast gamma (4 clusters incl. right frontal, right parieto-occipital, left fronto-temporal, left centro-parieto-occipital; partial eta^2 0.25-0.31; 75-125 min).
- Plasma-EEG GLMs: DMT, harmine, harmaline, THH all predicted alpha decreases (broad centro-parieto-occipital) and gamma increases (often whole-scalp for harmaline, THH, harmine). Cohen's d values for these clusters are small (mostly 0.003-0.3).
- No correlation between HRS and any EEG or plasma measure.
- Interpretation: **biphasic** profile - early alpha loss (linked to DMT/harmine) then gamma rise (linked to harmaline/THH).

## Claims about criticality / dynamics and the evidence behind them
- No criticality claim. Mechanistic claims: alpha loss reflects DMT action at 5-HT2A in parieto-occipital cortex (by analogy with psilocybin DCM and ketanserin studies); beta-carbolines have central effects of their own (central MAO-A inhibition; harmine/harmaline/THH affinity for 5-HT2A, SERT). Evidence: correlations with plasma levels only - compounds covary in time, so separation of DMT vs β-carboline effects is not identified.

## Limitations and criticisms
- Authors: no placebo; they argue blinding is anyway broken and placebo sessions add drowsiness bias. Gamma could be muscle; they give four arguments against (no rise in data loss, no beta effect, lateralised topography, ICA removal) - but scalp gamma 50-100 Hz is notoriously EMG-contaminated, and vomiting/nausea/movement increase over time.
- Own: time-on-task, fatigue and drowsiness confounds without a placebo arm; absolute power, so 1/f offset/slope changes are folded into band power; GLMs over many compounds x bands without correction across compounds; small and inconsistent d values; very heavy alkaloid dose relative to lab studies (DMT 1.39 mg/kg vs 0.6-1 mg/kg in Riba/Valle).

## Relevance to this project
- **Power axis**: posterior alpha decrease is a replicated ayahuasca effect (here, Riba 2002/2004, Valle 2016). Timing matters: alpha loss at ~50 min, gamma later. Our DURING 60-min window would mainly capture the early (alpha) phase; POST might pick up later changes. Check where the DURING window sits relative to ingestion.
- **Gamma**: our data at 250 Hz with ~19 channels and 5-ICA-component reconstruction cannot reliably support claims > 45 Hz; any high-frequency increase must be treated as possible EMG (ICA reconstruction with only 5 components may also have removed it).
- **Chaos / Avalanches**: broadband spectral reshaping (less alpha, more high frequency) flattens the spectrum. LZ, entropy and avalanche sizes are sensitive to this; we should report spectral slope/aperiodic fits alongside these indices.
- Placebo vs open label: our dataset has placebo, which is a design strength relative to this paper.

## Key equations / definitions
- Bands as above; partial eta^2 from cluster-level F statistics.

## Related papers cited that we should know
- Don et al. 1998 - field EEG in Santo Daime, 36-44 Hz increase (ref 24).
- Riba et al. 2002 - lyophilised ayahuasca, alpha decrease, beta increase (ref 26).
- Riba et al. 2004 - LORETA (ref 27).
- Stuckey et al. 2005 - gamma coherence, 2 subjects (ref 28).
- Dos Santos et al. 2012 - repeated doses, beta increase, 19-ch average (ref 29).
- de Araujo et al. 2012 - ayahuasca fMRI, visual cortex activation during imagery (ref 41).
- Muthukumaraswamy et al. 2013 - psilocybin MEG (ref 45).
- Kometer et al. 2013 - ketanserin blocks psilocybin alpha changes (ref 47).
- Riba et al. 2006 - ayahuasca SPECT (ref 94).
