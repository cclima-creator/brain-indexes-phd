# A scoping review for building a criticality-based conceptual framework of altered states of consciousness
- Charles Gervais, Louis-Philippe Boucher, Guillermo Martinez Villar, UnCheol Lee, Catherine Duclos, 2023, Frontiers in Systems Neuroscience 17: 1085902 (published 25 May 2023). DOI: 10.3389/fnsys.2023.1085902. Drive file name: fnsys-17-1085902.pdf. Drive: https://drive.google.com/file/d/1qUevqH6Hr-ULu2cmAVyOEr-9J8sizygg/view
- Type: review (scoping review, PRISMA-ScR)
- Read: full text, all tables (1-5, 7-9) and figure captions; reference list not read. The continuation page of Table 6 (epilepsy; e.g. Hagemann 2021, Fekete 2021 rows) is missing from the extracted text; its content is covered in the main text. Table cells are partly scrambled in extraction (population/method columns), so per-study details below come from the main text where possible.

## Question
What is the evidence that altered states of consciousness (ASC) - disorders of consciousness (DOC), sleep, anesthesia, epilepsy, psychedelics/shamanic states, delirium, meditation - are deviations from a critical state, and in which direction (sub- vs supercritical)?

## Data and methods
- Web of Science and PubMed, inception to 7 Feb 2022, keyword pairs "criticality" + {sleep, coma, unresponsive wakefulness syndrome, sedation, anesthesia, DOC, epileptic seizure, meditation, delirium, REM, NREM, MCS, consciousness, vegetative state, psychedelic, EEG, fMRI}; English or French; Covidence screening by 3 reviewers (2 votes needed).
- Included: primary studies in humans or animals measuring criticality in an ASC. Excluded: healthy wake/task-only studies, model-only data, reviews.
- 427 papers found, 378 excluded, 49 included: sleep 13, anesthesia 18, DOC/coma 5, epilepsy 12, psychedelics/shamanic 4, delirium 1, meditation 2 (some in several categories). 33 human, 15 animal, 1 both. 55% published in the last 5 years.
- Methods in included papers: neuronal avalanches 21 (43%), LRTC 13 (27%: DFA 9, autocorrelation 2, Hurst 2), pair correlation function (PCF) 3, stability parameter 2, branching parameter 1, phase lag entropy 1, other 8.
- No quality assessment, no meta-analysis, no effect sizes.

## Main results
- Sleep: NREM/SWS mostly a deviation from criticality (DFA: Allegrini 2013, 2015, Paradisi 2013; fMRI Hurst exponent with exponential autocorrelation decay in deep sleep, Tagliazucchi 2013; rats: Wang 2019, Lombardi 2020, Ribeiro 2010; human ACF: Meisel 2017b; fMRI avalanche clusters with maximal deviation in N2, Bocaccio 2019). Contrary: Priesemann et al. 2013 (SWS closest to criticality, larger avalanches); Dehghani 2012 found no power law in any state. Sleep deprivation moves away from criticality and sleep restores it (Meisel 2013; also the 2006 study listed as "Freeman et al." in the review).
- Anesthesia (humans): deviation in all studies - PCF reduction (Kim & Lee 2019 sevoflurane; Kim M. 2021), phase lag entropy (Lee 2019), increased ECoG stability under propofol (Alonso 2014), stronger structure-function coupling (Stramaglia 2017), lower LRTC and complexity at LOC (Pullon 2022); sedation preserved scale-free node statistics (Liu 2014). Animals: mostly loss of power laws (Scott 2014, Fagerholm 2016, 2018, Fekete 2018, Ribeiro 2010), but Hahn 2017 (isoflurane, cat V1, closer to criticality) and Hudetz 2016 (desflurane, power law kept under deep anesthesia) disagree; Varley 2020b: propofol shrinks avalanches, ketamine wake-like; Ponce-Alvarez 2022: anesthesia supercritical (fMRI in monkeys).
- DOC: deviation in all 5 studies (avalanche slope attenuation in 171 patients, Fekete 2021; lower PCF, Kim M. 2021; PLE, Lee 2019; higher dimensionality, Abeyasinghe 2020; loss of scale-free node degree in UWS, Liu 2014). Direction unclear; the authors cite Toker et al. 2022 for DOC being either sub- or supercritical.
- Epilepsy: ictal = supercritical (Hurst increase, Yan 2016; phase-locking interval distributions deviate, Meisel 2012; Li 2005 rats); interictal power laws present (Cranstoun 2002, Worrell 2002), branching parameter no different focus vs contralateral (Hagemann 2021), but stronger LRTC in the focus (Parish 2004, Monto 2007) and larger MEG avalanches during interictal epileptiform activity (Arviv 2016). Preictal: slightly subcritical (Hagemann 2021), critical (Cerf 2004), or non-power-law (Fekete 2021). Antiepileptic drugs reduce avalanches and LRTC (Meisel 2020).
- Psychedelics/shamanic: closer to criticality - LSD brain harmonics closer to power law (Atasoy 2017), LSD/psilocybin increase fractal dimension (Varley 2020a), shamanic trance increases beta/gamma PCF (Huels 2021); exception: sub-anesthetic ketamine reduces PCF (Kim M. 2021).
- Delirium: reduced alpha ACF (Kim H. 2021); caffeine increased it.
- Meditation: focused-attention meditation suppressed LRTC in experts (Irrmischer 2018); novices' MEG high-frequency avalanches closer to critical exponent (Dürschmid 2020).
- Synthesis (Fig. 3): NREM subcritical, seizures supercritical, psychedelics closer to criticality than normal wake, which is assumed slightly subcritical.

## Claims about criticality / dynamics and the evidence behind them
- Claim: ASC are deviations from criticality; direction mostly unreported. Evidence: vote-count over heterogeneous studies, many with n < 10 or animals.
- Claim: healthy wake is slightly subcritical (citing Priesemann 2013, 2014; Fekete 2018; Toker 2022) and psychedelics move it toward criticality. Based on 3-4 small fMRI/EEG studies using non-comparable measures (harmonics, fractal dimension, PCF).
- Speculative clinical proposals: anesthetics to treat supercritical DOC, psychedelics or caffeine for subcritical DOC/anesthesia emergence.
- They note that criticality measures cannot distinguish the kind of transition/bifurcation (transcritical, Hopf, fold), so deviations may be inconsistent across measures.

## Limitations and criticisms
- Stated: heterogeneous methods, species, modalities; terminology problems ("avalanche" used both for LFP avalanches and EEG/fMRI point processes); papers that measure LRTC/DFA without the word "criticality" are missed by the search; no theoretical/model papers; whole-brain measures reduce criticality to one number.
- Own: this is a vote count with no appraisal of methods (thresholds, binning, power-law statistics, surrogates, subsampling), so "deviation from criticality" often just means "a measure changed". Equating DFA/Hurst/LZ complexity/PCF changes with distance to a critical point is a strong assumption (e.g. higher Hurst exponent during seizures is read as supercritical, but LRTC peak at criticality, so increases could also mean approaching it). The review lists Lempel-Ziv compressibility as "a measure of criticality", which is not established. Some attributions look garbled (e.g. caffeine effect attributed to Irrmischer et al. 2018 in the discussion, but to Kim H. et al. 2021 in the results and Table 8; Table 4 rows do not match the main text for Fagerholm 2016 species). Critics are only cited in one sentence (Beggs & Timme 2012; Destexhe & Touboul 2021). The claim "psychedelics closer to criticality" rests on four studies, one of which (ketamine) goes the other way.

## Relevance to this project
- Ayahuasca vs placebo: this is the main citation for the expectation "psychedelics move dynamics toward criticality"; our results should be framed as a test of that (with avalanche exponents and branching ratio `avalanche_criticality/branching_ratio.py`, DFA/LRTC `edge_of_chaos/chaos_indexes.compute_dfa`, `compute_fei_ratio`, synchrony variability `synchrony_criticality/kuramoto.metastability`). Note the evidence base is weak and none of the included psychedelic studies used avalanche analysis or ayahuasca/DMT.
- PS vs NPS under IPS: the epilepsy section supports a supercritical-shift hypothesis for ictal and IED periods (Arviv 2016 MEG avalanches larger during IEA; Meisel 2012 phase-locking intervals), but interictal results are mixed, and PPR is not a seizure in most NPS/PS recordings; we should state the expected direction per index explicitly.
- Methods: the review's definitions are loose (e.g. "DFA exponent between 0.5 and 1 indicates LRTC", branching parameter m = 1 critical); our pipeline should cite primary methods papers (Hardstone 2012, Wilting & Priesemann MR estimator) rather than this review.
- Warns about inconsistency across measures: report all four axes for the same subjects with the same preprocessing (19 channels, 5-ICA reconstruction) to avoid exactly the heterogeneity the review complains about.

## Key equations / definitions
None formal. Working definitions: m = 1 critical, m > 1 supercritical, m < 1 subcritical; DFA α in (0.5, 1) indicates LRTC; ACF power-law decay with exponent between −1 and 0 indicates LRTC; PCF = variance of order parameter (phase coherence) across oscillators, maximal at criticality (Yoon et al. 2015; Kim & Lee 2019).

## Related papers cited that we should know
- Priesemann et al. 2013 (sleep states, SWS closest to criticality), 2014 (slightly subcritical wake).
- Meisel et al. 2013 (sleep deprivation), 2012 (seizures), 2017b (timescales abolished in NREM), 2020 (antiepileptic drugs reduce criticality signatures).
- Tagliazucchi et al. 2013: fMRI Hurst exponent across sleep.
- Bocaccio et al. 2019: fMRI avalanches across sleep stages.
- Dehghani et al. 2012: no power-law avalanches in cat, monkey, human (critic).
- Scott et al. 2014; Fagerholm et al. 2016; Fekete et al. 2018, 2021: anesthesia and DOC avalanches.
- Hahn et al. 2017; Hudetz et al. 2016: anesthesia closer to or preserving criticality (dissenting).
- Varley et al. 2020a (fractal dimension LSD/psilocybin), 2020b (propofol vs ketamine avalanches).
- Atasoy et al. 2017: LSD connectome harmonics.
- Huels et al. 2021: shamanic trance PCF (EEG).
- Kim & Lee 2019; Kim M. et al. 2021; Lee et al. 2019: PCF, PLE, anesthesia and DOC.
- Alonso et al. 2014; Solovey et al. 2015: stability parameter (edge of stability) under propofol.
- Arviv et al. 2016: MEG avalanches in epilepsy.
- Hagemann et al. 2021: branching parameter in epilepsy (iEEG).
- Irrmischer et al. 2018; Dürschmid et al. 2020: meditation.
- Ponce-Alvarez et al. 2022: anesthesia supercritical in fMRI.
- Toker et al. 2022: DOC sub/supercritical (edge of chaos; published after the search).
- Destexhe & Touboul 2021; Beggs & Timme 2012: critiques/caveats.
- Zimmern 2020: review of clinical applications of criticality.
