# Serotonergic Psychedelics Temporarily Modify Information Transfer in Humans
- Alonso JF, Romero S, Mañanas MÀ, Riba J; 2015; International Journal of Neuropsychopharmacology 18(8): pyv039; DOI 10.1093/ijnp/pyv039; PMC4571623 (read via PubMed Central; no Drive copy)
- Type: empirical (pharmaco-EEG, directed connectivity)
- Read: full (main text; supplementary Figures S1/S2 not included in the PMC text)

## Question
Does oral ayahuasca change the direction of information flow between frontal and posterior scalp EEG regions, and does this follow DMT plasma levels and subjective effects?

## Data and methods
- n = 10 healthy male volunteers, all with previous psychedelic experience. Double-blind, randomized, balanced crossover, placebo vs ayahuasca, sessions 1 week apart.
- Ayahuasca as freeze-dried, encapsulated material; dose equivalent to 0.75 mg DMT/kg ("medium" dose from Riba 2001).
- EEG: 3-min eyes-closed recordings, **19 scalp leads** (10-20: Fp1/2, F3/4, Fz, F7/8, C3/4, Cz, T3/4, T5/6, P3/4, Pz, O1/2), linked-mastoid reference, EOG. Analogue band-pass 0.1-45 Hz, 250 Hz, digitally resampled to 100 Hz. Time points: baseline, 15, 30, 45 min, 1, 1.5, 2, 2.5, 3, 4 h.
- Artifacts: blind source separation (Romero 2008; Alonso 2010). Then one 60-s segment, zero-phase Chebyshev II order 8, 0.5-35 Hz.
- Transfer entropy (Schreiber 2000), lag of one sample (10 ms at 100 Hz), pairwise (not conditioned on other channels); pdfs by marginal equiquantal binning (6000 points per 60 s).
- 19 x 18 = 342 directed pairs. Baseline subtracted (post minus pre), then ayahuasca vs placebo with two-sided Wilcoxon signed-rank per pair, uncorrected p thresholds .01/.05/.1; omnibus: number of significant pairs vs binomial null (threshold 44 pairs).
- Robustness: Granger causality (MVGC toolbox) at 2 h, model order 8 (AIC), also 4 and 16.
- Subjective: VAS intensity, HRS (6 subscales), APZ (OSE, AIA, VUS) at 4 h; DMT plasma at 0.5-4 h. Pearson correlations, uncorrected (exploratory).

## Main results
- Significant TE changes vs placebo at 1.5, 2 and 2.5 h only. At 2 h: widespread **TE increases from posterior to anterior** leads. At 1.5 and 2.5 h: **TE decreases from anterior to posterior** leads. The same direction pattern was seen descriptively from 45 min to 4 h.
- TE change count, DMT plasma concentration and VAS intensity all peak at 1.5-2.5 h.
- HRS: all 6 subscales increased (e.g., intensity 1.93 vs 0.10, t = -5.98); APZ: VUS increased (5.60 vs 0.00), OSE and AIA not significant after FDR.
- Fp2->P3 TE decrease correlated with HRS perception (r = -0.64), cognition (r = -0.665), intensity (r = -0.736), and APZ OSE/AIA/VUS (r about -0.68 to -0.71), uncorrected, n = 10. Posterior-to-anterior increases did not correlate with subjective scores. Anterior-minus-posterior TE imbalance correlated with HRS volition (r about -0.65).
- GC reanalysis reproduced posterior-to-anterior increases at 2 h but with fewer significant pairs.
- Supplementary current-density analysis (LORETA-type) replicated Riba 2004: broadband reductions in precuneus/cuneus and cingulate.

## Claims about criticality / dynamics and the evidence behind them
- Claim: psychedelics disrupt hierarchical top-down control (frontal -> posterior) and enhance bottom-up (posterior -> frontal) information flow, consistent with predictive-coding accounts (later formalised as REBUS). Evidence: pairwise scalp TE; no source-level or conditional analysis. No criticality claim.
- Interprets broadband power decreases as cortical activation (alpha-BOLD inverse relation), and links posterior dominance to 5-HT2A-rich deep-layer pyramidal excitability (citing Muthukumaraswamy 2013 DCM).

## Limitations and criticisms
- Authors: pairwise TE ignores common drivers from other nodes.
- Own: n = 10, all male and psychedelic-experienced; uncorrected per-pair tests (binomial omnibus only), uncorrected correlations. Scalp TE with linked-mastoid reference and volume conduction: TE between neighbouring electrodes can be driven by shared sources and by changes in signal-to-noise (alpha power drop) rather than true directed transfer. TE at 1-sample lag on 100-Hz data mainly reflects the spectral content; a change in spectral shape (alpha loss, flatter slope) alone can alter TE. No surrogate (e.g., time-shifted or phase-randomised) null for TE.
- "Increase at 2 h flanked by decreases at 1.5 and 2.5 h" is a fragile pattern with n = 10.

## Relevance to this project
- **Synchrony axis**: this is the closest precedent for our dataset - oral ayahuasca vs placebo, ~19 scalp channels, 250 Hz, eyes closed, BSS artifact removal. Their time course (effects peak 1.5-2.5 h) warns that our DURING 60-min window may sit on the rising limb; check the timing of our DURING segment relative to intake.
- If we compute any directed measure, we must condition on alpha power change and use surrogate nulls; with our 5-ICA-component reconstruction, channel signals share components, so pairwise TE/GC between channels would be strongly inflated - better compute it between components or not at all.
- Antero-posterior asymmetry is a concrete prediction to test on our synchrony indices (e.g., PLV/wPLI frontal-posterior vs within-posterior).

## Key equations / definitions
- TE(y->x) = sum p(x_{n+1}, x_n, y_n) log[ p(x_{n+1} | x_n, y_n) / p(x_{n+1} | x_n) ].

## Related papers cited that we should know
- Riba et al. 2004 - LORETA of ayahuasca: posterior cingulate/parietal power decrease.
- Muthukumaraswamy et al. 2013 - psilocybin MEG broadband desynchronization, DCM of layer-5 excitability.
- Carhart-Harris et al. 2012 - psilocybin fMRI, reduced mPFC/PCC activity and coupling.
- Stuckey et al. 2005 - ayahuasca EEG gamma coherence.
- Riba et al. 2006 - ayahuasca SPECT: frontomedial perfusion increases.
- Barnett & Seth 2014 - MVGC toolbox.
- Boly et al. 2011 - top-down frontal connectivity loss in disorders of consciousness.
