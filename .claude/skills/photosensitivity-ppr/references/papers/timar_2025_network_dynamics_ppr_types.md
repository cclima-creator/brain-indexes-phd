# Functional network dynamics in photosensitive epilepsy depend on stimulation frequency and photoparoxysmal electroencephalographic response
- Timar L, Deplazes S, Renzel R, Bothmann J, Ledergerber D, Dubcek T, Imbach L (2025). Epilepsia (Swiss Epilepsy Center, Zurich). DOI: 10.1111/epi.18531. PMC12605740. Source: PubMed Central full text; not on the author's Drive.
- Type: empirical (retrospective clinical scalp EEG under IPS)
- Read: full main text, Table 1, figure captions; Appendix S1 (supplementary tables/sections) not read.

## Question
How do local visual responses (P100, ssVEP), PPR power and functional connectivity in the PPR band differ by Waltz PPR type (2, 3, 4) and flash frequency, compared with non-photosensitive epilepsy patients (PWE) and healthy controls (HC)?

## Data and methods
- n = 84: PSE type 2 (n = 11, 29.5 ± 16.5 y, 10 F), type 3 (n = 14, 22.8 ± 12.9 y, 12 F), type 4 (n = 20, 21.1 ± 8.6 y, 19 F); PWE without PPR or eye-closure sensitivity (n = 19, 15 F); HC (n = 20, only 3 F). Type 1 excluded ("frequent ambiguity with type 2"). Type = most severe PPR seen; rated by two independent experts, third for disagreement. Mixed syndromes (JME, eyelid myoclonia 5/45, GTCS-only, CAE/JAE, focal, unclear); many on ASMs.
- IPS per IFCN guidelines; lying, darkened room; 20-min routine EEG; IPS stopped at a PPR or on request. Two systems (NicOne 80%, Micromed), lamps differ only in luminance. Frequencies analysed: 1, 5, 10, 15, 20, 25 Hz (consistently present in all).
- EEG: 23 electrodes, 19 analysed, 256 Hz, 0.01 Hz high-pass, notch, average reference. Python.
- P100: 1-Hz flashes, 1-s epochs (±500 ms), reject > ±100 µV, peak-to-peak amplitude and latency.
- PSD: FFT, 2-s windows, 0-60 Hz, 0.5-Hz bins; occipital (O1, O2), parietal (P3, P4, Pz), frontal (F3, F4, Fz). ssVEP = sum of 3 bins around the flash frequency x 0.5; "PPR power" = power summed at 3, 3.5, 4 Hz.
- Connectivity: phase-locking value (PLV) in 3-4 Hz across segments, all channel pairs and 7 regions.
- Stats: permutation tests (difference of means, 1000 permutations), bootstrap 95% CI, Bonferroni, p < 0.05.

## Main results
- P100: no amplitude or latency difference PSE vs HC; PWE had longer latency than HC (p = 0.008). Trend toward largest P100 in type 4.
- ssVEP (occipital, fundamental): increased only in type 4 vs HC at 5, 15, 20 Hz; type 4 > other PSE types at 10 Hz; PWE > HC at 5 Hz; no PSE vs PWE difference.
- 3-4 Hz "PPR power": higher in all PSE vs HC, largest at 10-20 Hz flicker, increasing with type (4 > 3 > 2); type 4 > other types at 10, 20, 25 Hz and > PWE at 10-25 Hz. Similar at parietal and frontal electrodes. PWE also > HC at 20-25 Hz (broad 1-15 Hz increase in PWE, slight decrease in HC) - authors do not consider this true PPR.
- PLV 3-4 Hz: PWE hypoconnectivity vs HC (centro-fronto-temporal at 5 and 20 Hz; temporo-occipital at 10 Hz). All PSE: centroparietal and centro-frontopolar hypoconnectivity at 10-25 Hz. Hyperconnectivity only in types with propagation: subtle in type 3 (within-frontal, fronto-temporo-occipital), strong in type 4 (frontocentral-frontopolar and frontocentral-occipital at 10-20 Hz). Age (children vs adults) had minor effects.

## Claims about criticality / dynamics and the evidence behind them
- Claim: occipital hyperexcitability is necessary but not sufficient; the PPR depends on large-scale network connectivity (anterior and antero-posterior hyperconnectivity) which determines propagation (type). Evidence: ssVEP increase limited to type 4 and not different from PWE, while connectivity patterns scale with type.
- Interpretation of hypoconnectivity as default-mode network is inferred from scalp regions only.

## Limitations and criticisms
- Stated: ASM effects on P100; HC mostly male vs patients mostly female (ssVEP amplitude is larger in females); few eyelid myoclonia patients; only periodic white flicker.
- Own: (1) "PPR power" at 3-4 Hz is measured on segments that contain the PPR itself, so group differences in 3-4 Hz power and 3-4 Hz PLV are partly a restatement of the clinical classification (type 4 = generalized spike-wave -> high power and high long-range PLV by construction). Circularity. (2) PLV on a single 19-channel average-referenced montage is inflated by volume conduction and by the common reference; no imaginary/lagged measure, no surrogates. (3) IPS stopped at PPR: PSE recordings are truncated at provocative frequencies; segment counts differ between groups. (4) Waltz type is the most severe seen in one session.

## Relevance to this project
- The closest published analogue to our PS vs NPS IPS analysis on clinical scalp EEG (19 channels, 1-60 Hz flicker). Directly informs three of our axes:
  - Power: use their decomposition - fundamental ssVEP band (+/- 0.5 Hz), harmonics, and 3-4 Hz band - per flash frequency and per region. Expect PS > NPS mainly at 10-20 Hz and mainly if PS includes type 3-4 patients.
  - Synchrony: if our PS group shows higher 3-4 Hz phase synchrony, check whether it is only in epochs containing a PPR. Run the analysis twice: all epochs and PPR-free epochs (pre-PPR or non-provocative frequencies). Only the PPR-free result is evidence of a trait. Use wPLI/imaginary coherence because our signals are rebuilt from 5 ICA components (which forces strong spatial correlation: 19 channels are linear mixtures of 5 sources, so PLV between channels will be high regardless of group).
  - Avalanches: PPR epochs will dominate avalanche statistics in PS; exclude or analyse them separately.
- PS/NPS re-check: record for each PS patient the Waltz type (1-4), as Timar's results suggest types 1-2 behave closer to NPS. Type 1 patients may have been labelled PS in our data; decide explicitly.
- Our thresholds (1.7 SD PS / 1.9 SD NPS in photosensitive/config_ips_avalan.py): their uniform analysis across groups is the model to follow; group-specific thresholds would be a confound.

## Key equations / definitions
- ssVEP power(f) = 0.5 x sum of PSD in bins f-0.5, f, f+0.5 Hz; PPR power = 0.5 x sum of PSD at 3, 3.5, 4 Hz.
- PLV = |mean over segments of exp(i(phi_x - phi_y))| in 3-4 Hz.
- Waltz types used: 2 occipital spikes/slow waves with parietal spread; 3 parieto-occipital with frontal spread; 4 generalized spike-wave.

## Related papers cited that we should know
- Moeller et al. 2009, 2013 - EEG-fMRI of PPR; PPR as network phenomenon (occipital-parietal-frontal).
- Gamma-band IPS connectivity study showing anterior hyperconnectivity in PSE (ref 14; probably Varotto et al. 2012 - verify).
- Porciatti et al. 2000 - ssVEP and contrast gain (note in this folder).
- Strigaro et al. - TMS phosphene thresholds and VEP recovery (refs 13, 19).
- Waltz et al. 1992 - PPR types; Kasteleijn-Nolst Trenité et al. 2012 - IPS methodology.
- Baboon study of fronto-parietal synchronisation with PPR (ref 45; Szabó group).
