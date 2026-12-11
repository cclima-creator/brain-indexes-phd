# Lack of cortical contrast gain control in human photosensitive epilepsy
- Porciatti V, Bonanni P, Fiorentini A, Guerrini R (2000). Nature Neuroscience 3(3):259-263. DOI: 10.1038/72972. Drive: https://drive.google.com/file/d/1uoU6PKmUCVyFB43kl4wRjqPJXoM8ns-_/view (file name "qauJdE-nn0300_259.pdf", ResearchGate copy)
- Type: empirical (steady-state VEP, patients vs controls)
- Read: full (text, Table 1, figure captions, methods, references)

## Question
Which stimulus parameters (temporal frequency, luminance vs chromatic contrast) reveal cortical hyperexcitability in photosensitive epilepsy (PSE), and is the normal contrast-response nonlinearity (gain control) intact?

## Data and methods
- 11 patients with "pure" idiopathic photosensitive epilepsy with occipital-onset seizures (Guerrini's idiopathic photosensitive occipital lobe epilepsy; mean age 18 ± 3 y, 3 males); 12 controls (15.2 ± 3.2 y, 6 males). 9/11 patients on AEDs (mostly valproate, some carbamazepine, phenobarbital). Table 1 gives each patient's IPS photosensitivity range (e.g. 10-30, 18-25, 15-25, 5-15, 4-50 Hz) and pattern-reversal range.
- Stimuli: horizontal sinusoidal gratings, 2 c/deg, Michelson contrast 3-90% (half-octave steps), sinusoidal contrast reversal 3-24 Hz; luminance (black-white) and equiluminant red-green (equiluminance set by flicker minimisation at 15 Hz; yellow filter). Mean luminance 14 cd/m2, 14° x 14°, 100 cm, monocular, central fixation. Stimulation limited (one eye, small field, sine-wave, short runs) to avoid PPR.
- Recording: Oz and Fz referenced to Cz, 0.3-100 Hz, 2 kHz, >= 160 sweeps averaged with amplitude rejection; DFT 2nd-harmonic amplitude and phase; noise from zero-contrast runs (~0.3 µV). EEG monitored: no epileptiform activity during sessions.
- Indices: saturation index (from c1/2, the contrast giving half-max response; 1 = no saturation); latency decrement = slope of latency vs contrast between 20% and max contrast. Two-way ANOVA, t-tests.

## Main results
- Temporal tuning (90% contrast luminance): controls show two peaks (3-8 Hz and 16-20 Hz) with a dip at 10-12 Hz; in PSE peaks are less defined, some patients respond at 10-12 Hz, overall VEP larger (F1,271 = 6.2, p = 0.012). Latency from phase slope equal (106.7 vs 107.7 ms).
- Contrast at 4-10 Hz: controls saturate at ~20% contrast; patients identical at low contrast (same threshold) but do not saturate and reach higher amplitudes at max contrast (F1,236 = 17.6, p < 0.001). Saturation index 13.45 ± 2.39 (controls) vs 2.8 ± 0.63 (PSE), p = 0.0008. Latency decrement 19.52 ± 6.18 vs 1.64 ± 5.15 ms/unit contrast, p = 0.04. Indices correlated in controls (R = 0.72) not in patients (R = 0.12). Little overlap between groups in the 2-D scatter.
- Contrast at 16-22 Hz: no group difference (no saturation in either group).
- Chromatic (red-green equiluminant): temporal function peak ~5 Hz, larger amplitude in PSE (F1,197 = 20.9, p < 0.001) but saturation index not different (2.1 vs 1.81, p = 0.54).

## Claims about criticality / dynamics and the evidence behind them
- Claim: a cortical contrast gain-control (divisive normalisation) stage is missing or impaired in PSE, for low temporal frequency, high luminance contrast. Evidence: loss of amplitude saturation and phase advance. Interpretation draws on bicuculline abolishing VEP saturation in cat (so GABAergic) - inferred, not tested.
- Mechanism framing: efficacy of a trigger depends on firing a hyperexcitable visual cortex, synchronisation and size of the activated population. No dynamical model.

## Limitations and criticisms
- Small n (11 vs 12), patients older than controls, mostly medicated (VPA reduces VEP; would bias toward null). Only Oz; no source localisation. Only one specific syndrome (occipital PSE), so may not generalise to generalized PPR (JME, Jeavons).
- Saturation is a steady-state, averaged phenomenon; the link to the PPR is by analogy (no PPRs recorded).
- Own: "magnocellular" is not tested directly; luminance-vs-chromatic contrast is only a partial proxy for M vs P pathways (the authors do not claim M vs P explicitly).

## Relevance to this project
- Power axis: suggests the PS vs NPS difference should be largest in evoked amplitude at the flash frequency (SSVEP / photic driving) in the low-mid frequency range, and that a non-saturating, roughly linear-gain response is the signature. Our IPS is full-field flash (no contrast steps), so we can test only frequency dependence: compare driving amplitude at each flash frequency and its harmonics in O1/O2/Oz between PS and NPS (after re-checking the PS/NPS labels).
- Avalanches axis: loss of divisive normalisation means larger, less bounded cascades; one can expect heavier tails of avalanche size distributions in PS occipital channels during IPS. Our thresholds (1.7 SD PS / 1.9 SD NPS in photosensitive/config_ips_avalan.py) differ between groups; a group-specific threshold could hide or create exactly this amplitude-distribution difference - use one common threshold for any between-group comparison.
- Synchrony/Chaos: no direct data; gain control failure is a candidate mechanism for runaway synchronisation (link with Wilkins' "critical area" idea and Somers 1995 V1 model notes).
- Constraints: our data are 19-channel scalp EEG rebuilt from 5 ICA components; occipital evoked responses should survive ICA reconstruction only if a component captures them - check that the driving response is not removed.

## Key equations / definitions
- Saturation index from the individual contrast-response function (based on c1/2 relative to maximum contrast; 1 = linear, no saturation) - exact formula garbled in the extracted text.
- Latency from phase: latency = phase slope / 4 (2nd harmonic), converted with the stimulus period.

## Related papers cited that we should know
- Wilkins, Darby, Binnie 1979 Brain - neurophysiology of pattern-sensitive epilepsy.
- Binnie, Findlay, Wilkins 1985 EEG Clin Neurophysiol - moving vs oscillating patterns.
- Guerrini et al. 1995 Epilepsia - idiopathic photosensitive occipital lobe epilepsy.
- Carandini, Heeger, Movshon 1997 J Neurosci - normalisation in V1 simple cells.
- Harding & Jeavons 1994 - Photosensitive Epilepsy (book).
- Ishida et al. 1998 Epilepsia - "Pocket Monsters" seizures.
