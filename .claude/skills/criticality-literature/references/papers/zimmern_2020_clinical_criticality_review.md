# Why Brain Criticality Is Clinically Relevant: A Scoping Review
- Zimmern V (2020). Frontiers in Neural Circuits 14:54. DOI: 10.3389/fncir.2020.00054
- Drive: https://drive.google.com/file/d/1F1w0DKk-DNWw5FYkajhwycamx9lK0wnz/view
- Type: review (scoping review, PRISMA-ScR)
- Read: full text including the 7 summary tables (some table cells, e.g. the study/method columns, lost in extraction so not every table row could be attributed to its study) and the reference list (sampled for DOIs). Figures read as captions only.

## Question
What is the current and potential clinical relevance of brain-criticality research in humans across anesthesia, epilepsy, neurodegeneration, neurodevelopment, cognition, psychiatry and sleep?

## Data and methods
- PubMed + Web of Science from inception to March 2020; terms "criticality anesthesia/brain/epilepsy/neural/neurology/seizure/sleep" plus snowballing. Single reviewer screening. Excluded: general reviews, theory without data, non-human, connectome-only or mainly modelling papers. 78 studies included.
- Tables flag with an asterisk the studies whose power-law estimation meets criteria equivalent to or stricter than Clauset et al. 2009.
- Introductory primer: Ising model, order/control parameter, first vs second order transitions, Griffiths phase / quasi-criticality in finite systems (Moretti & Muñoz 2013), branching parameter, LRTC/DFA, critical slowing down, flickering, 1/f noise (0.5 < β < 1.5), power-law testing, exponent relations, shape collapse, SOC and homeostatic plasticity (Ma et al. 2019).

## Main results (per domain, as summarised by the review)
- Anesthesia: VAR-model critical eigenvalues track induction (Alonso et al. 2014, ECoG); LRTC increased in frontocentral beta under light sevoflurane (Thiery et al. 2018) vs breakdown of LRTC under deep anesthesia (Krzemiński et al. 2017; the review describes the latter as macaques, a point to verify); UWS vs anesthesia fMRI degree distributions (Liu 2014, not Clauset-compliant; Achard 2012 truncated PL in both).
- Epilepsy: two opposite readings. (a) "Earthquake approach": seizure energies and inter-seizure intervals are power-law/Omori-like (Worrell 2002; Osorio 2009, 2010; Cook 2014: ISI exponent ≈ -1.5, Hurst long memory 3-40 days), suggesting seizures are SOC events. (b) "Avalanche approach": resting brain critical, seizures/interictal discharges depart from criticality with a "knee/shoulder/bump" (Meisel 2012 PLI; Arviv 2016 avalanche sizes; Osorio 2009; Roberts 2014 burst suppression). Reconciliation via different observables (Milton 2012), dragon-kings, double criticality. Other markers: critical slowing before seizures (Cerf 2004), variance oscillations suggestive of Hopf (Meisel & Kuehn 2012), status epilepticus as failed critical transition (Kramer 2012), increased branching with firing in resected tissue (Hobbs 2010), stronger LRTC near the focus and its reduction by lorazepam (Monto 2007; Parish 2004), Hurst exponent improves MEG focus detection (Witton 2019).
- Neurodegeneration: AD reduced alpha/beta synchronization fluctuations, DFA correlated with MMSE (Stam 2005); reduced alpha bursts and LRTC in early AD MEG (Montez 2009); PD: STN LRTC increased by levodopa (Hohlefeld 2012), DFA of phase synchrony correlates with severity (West 2016).
- Neurodevelopment: LRTC increases from childhood to ~25 y then stabilises (Smit 2011, ~1430 subjects); preterm burst-shape metrics predict outcome; infant avalanches power-law at 6 and 12 months (Jannesari 2020); spectral exponent decreases with age (Vyšata 2014).
- Cognition/attention: focused attention reduces criticality signatures (Fagerholm 2015; Irrmischer 2018a,b); theta LRTC inversely related to working memory (Euler 2016); 1/f slope predicts processing speed (Ouyang 2020); fluid IQ closer to a spin-glass boundary (Ezaki 2020); ASD lower Hurst/DFA (Lai 2010; Jia 2018).
- Psychiatry: MDD theta LRTC absent (Linkenkaer-Hansen 2005) vs increased with severity (Lee 2007; Gärtner et al. 2017); schizophrenia reduced alpha/beta LRTC (Nikulin 2012; Moran 2019); neurofeedback increases alpha LRTC (Zhigalov 2016; Ros 2014 PTSD); psilocybin increases BOLD variance and repertoire (Tagliazucchi 2014), connectome-harmonic studies show psychedelics push dynamics from subcritical toward criticality (Atasoy 2017, 2018).
- Sleep: LRTC findings conflicting (increase in deep sleep, Weiss 2011; breakdown, Tagliazucchi 2013, Allegrini 2013/2015), often without power control (Meisel 2017); sleep deprivation drives toward supercriticality (Meisel 2013: avalanche exponent -3/2 and branching 1.17 at start, rising with wake time; LRTC decline, Meisel 2017); iEEG avalanches largest in SWS, smallest in REM, awake slightly subcritical (Priesemann 2013, not Clauset-compliant); Dehghani 2012 found no power laws in spikes/LFP under Clauset criteria; fMRI cluster power laws in sleep confirmed (Bocaccio 2019).

## Claims about criticality and the evidence
- The review is broadly favourable ("the evidence suggesting that the resting brain is in a critical state is strong") but lists six controversies: (1) inconsistent terminology (avalanche, edge of chaos, synchrony, extended/intermittent/self-organized, statistical vs dynamical criticality); (2) no demonstrated control parameter; (3) many studies lack Clauset-level power-law testing; (4) inconsistent definitions of avalanches and seizure energy; (5) different kinds of LRTC (crucial-event LRTC vs Hurst LRTC) may be confused; (6) DFA may produce finite-size artefacts on non-stationary data (Bryce & Sprague 2012).
- It also notes that a branching parameter of 1 can occur in supercritical states (Hesse & Gross 2014) and that 1/f noise is necessary but not sufficient (Bédard 2006).

## Limitations and criticisms
- Single reviewer, no risk-of-bias assessment, no quantitative synthesis; positive-leaning framing; the 0.5 < β < 1.5 "1/f" definition and the treatment of LRTC as synonymous with 1/f are loose. Several summaries in the text are simplified (e.g. LRTC "geometric return" description); null-model critiques (Touboul & Destexhe 2010; Priesemann & Shriki 2018; Wilting & Priesemann 2018 subsampling) are mentioned only briefly or not at all. Covers literature only to March 2020.

## Relevance to this project
- Use as a map of clinical literature and of the opposite predictions for epilepsy.
- PS vs NPS (photosensitive epilepsy, IPS): the review offers two incompatible frames. If seizures are SOC events, PS should show heavier tails/longer memory in event statistics; if seizures are departures from criticality, PS during IPS should show supercritical or hypersynchronous signatures (larger avalanche tails/"bumps", higher branching, longer phase-locking intervals, LRTC changes near the "focus", i.e. occipital). Concrete markers listed: branching parameter vs firing (Hobbs 2010), avalanche size deviations in interictal activity (Arviv 2016, MEG, close to our scalp setting), PLI distribution (Meisel 2012), variance/critical slowing before transitions (Meisel & Kuehn 2012). Our `avalanche_criticality/` (sizes, DCC, branching sweep), `synchrony_criticality/` (R, metastability) and an added variance/autocorrelation early-warning analysis would cover these. Benzodiazepine/antiepileptic medication of PS patients can lower LRTC (Monto 2007): record and control medication.
- Ayahuasca vs placebo: psychedelic section frames them as moving the brain from slightly subcritical toward criticality (Atasoy) or supercritical (Tagliazucchi 2014, entropic brain). Contrast with the later DMT result (Irrmischer 2026, subcritical alpha LRTC). Meditation studies (Irrmischer 2018) show LRTC suppression, so LRTC decreases are not drug-specific.
- Methods checklist to follow from controversies 3-6: Clauset fitting with LR tests (`power_law.py`), consistent avalanche definition reported in full (threshold, IEI/bin), DFA with power control and adequate stationarity, and naming which "criticality" each axis tests.
- EEG constraints: most cited human studies are MEG/iEEG; scalp-level results with 19 channels and ICA reconstruction should be framed as "criticality-related signatures", not proof.

## Key equations / definitions
- p(x) = C x^-α for x > x0; S(f) ∝ f^-β (β = 0 white, 1 pink, 2 brown); branching parameter σ = descendants/ancestors; exponent relation (α-1)/(β-1) relation for size/duration/<S>(T) (shown as an equation image, lost in extraction).

## Related papers cited that we should know
- Arviv et al. 2016 J Neurosci (doi 10.1523/JNEUROSCI.0809-16.2016): deviations from critical dynamics in interictal epileptiform activity.
- Monto et al. 2007 Cereb Cortex (doi 10.1093/cercor/bhl049): abnormal LRTC in seizure-free subdural EEG near epileptogenic zones.
- Hobbs, Smith & Beggs 2010 J Clin Neurophysiol (doi 10.1097/WNP.0b013e3181fdf8d3): aberrant avalanches in epileptic tissue.
- Meisel et al. 2012 PLoS Comput Biol (note in this folder).
- Priesemann et al. 2013 PLoS Comput Biol (doi 10.1371/journal.pcbi.1002985): avalanches across sleep, awake subcritical.
- Dehghani et al. 2012 Front Physiol (doi 10.3389/fphys.2012.00302): no power laws under Clauset criteria.
- Meisel et al. 2017 Sci Rep (doi 10.1038/s41598-017-12140-w): LRTC decline with sustained wakefulness.
- Krzemiński et al. 2017 NeuroImage (doi 10.1016/j.neuroimage.2017.07.047): LRTC breakdown in anesthesia.
- Thiery et al. 2018 NeuroImage (doi 10.1016/j.neuroimage.2018.05.069): LRTC distinguish wakefulness from induced unconsciousness.
- Fagerholm et al. 2015 J Neurosci (doi 10.1523/JNEUROSCI.3694-14.2015); Irrmischer et al. 2018 Hum Brain Mapp (doi 10.1002/hbm.23971).
- Colombo et al. 2016 Front Physiol (doi 10.3389/fphys.2016.00576): LRTC and insomnia.
- Botcharova, Farmer & Berthouze 2014 Front Syst Neurosci (doi 10.3389/fnsys.2014.00176): markers of criticality in phase synchronization.
- Tagliazucchi et al. 2012 Front Physiol (doi 10.3389/fphys.2012.00015): point-process fMRI criticality.
- Wilting & Priesemann 2019 Curr Opin Neurobiol (doi 10.1016/j.conb.2019.08.002).
