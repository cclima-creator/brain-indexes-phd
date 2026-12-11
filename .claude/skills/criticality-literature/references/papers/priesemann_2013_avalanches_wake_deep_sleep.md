# Neuronal avalanches differ from wakefulness to deep sleep – evidence from intracranial depth recordings in humans
- Viola Priesemann, Mario Valderrama, Michael Wibral, Michel Le Van Quyen, 2013, PLoS Computational Biology 9(3):e1002985. DOI 10.1371/journal.pcbi.1002985. Not on Drive (Undermind, cite key Pri13).
- Type: empirical + model
- Read: full
- Reading-list entry #68.

## Question
Do human intracranial LFP avalanches change across vigilance states, and does this indicate a change in distance to criticality?

## Data and methods
- 5 patients with refractory partial epilepsy, presurgical depth electrodes; 9–20 days of recording (mean 16). Two seizure-free nights per patient (10 nights, ≥ 2 sleep cycles); wake 1–4 h for 8/10 nights.
- Contacts analysed 44, 48, 45, 50, 61 (248 total, 7 excluded); mostly neocortical plus hippocampus/amygdala (no difference in contribution, cluster test p = 0.30).
- Sleep scoring (Somnologica, checked with time-frequency): wake, REM, S2, S3/S4 combined; S1 excluded.
- 400 Hz, low-pass 40 Hz (4th-order Butterworth).
- Events: area of each positive deflection lobe between zero crossings, thresholded per contact and per state segment to impose the same event rate r = 0.1, 0.25, 0.5 or 1 Hz.
- ⟨IEI⟩ = 1/(rN); bins 1/32 to 4 ⟨IEI⟩ (factor-2 steps). Avalanche = consecutive non-empty bins; size = events; duration = bins.
- Fits: power law and power law with exponential cutoff f(s) ∝ e^(−αs) s^(−τ) by MLE (Clauset 2009; Klaus 2011), compared with exponential, Poisson, lognormal, stretched exponential; KS goodness-of-fit.
- σ = mean of n(t)/n(t−1) over non-empty preceding bins. Normalised s̄, d̄, σ per night. Cluster-based randomization across rates and bins (Maris 2007).
- Model: 3D BTW 25×25×25 (15,625 sites), propagation efficacy dE varied up to 0.6% around 1; subsampled 4×4×4 = 64 sites. Virtual LFP from a spiking SOC model.

## Main results
- All states pooled: cutoff fit τ = 1.41 ± 0.06, α = 0.0286 ± 0.009; pure power law τ = 1.58 ± 0.06. Cutoff power law best among alternatives but fails KS (p < 0.01), also for the model. Distributions extend to s ≈ 50 (≈ number of contacts). Slope depends substantially on bin width.
- By state (cutoff fit): S3/S4 τ = 1.52, α = 0.0064; S2 τ = 1.46, α = 0.0169; wake τ = 1.32, α = 0.0415; REM τ = 1.24, α = 0.0573. State effect on α p < 0.001; pairwise mostly p < 0.05 (S3/S4 vs S2 and REM vs wake trends p < 0.08).
- Normalised s̄, d̄ and σ larger in SWS than wake and REM. σ at 1 ⟨IEI⟩ slightly below 1 (no per-state numbers given).
- No signature of supercriticality in SWS (no peak at s ≈ N).
- Model: dE slightly below 1 gives smaller avalanches; tiny changes (≤ 0.6%) reproduce the state differences.

## Claims about criticality / dynamics and the evidence
- Human brain is close to but below criticality in all states; SWS closest, wake intermediate, REM furthest (by α). Evidence: cutoff parameter α, normalised sizes/durations/σ, model with small changes of efficacy.
- Independent of criticality: SWS has stronger inter-areal correlations, REM more fragmented dynamics.

## Limitations and criticisms
- Authors: 5 epileptic patients, clinical placement; heavy subsampling (cutoff at ≈ 50); fits fail KS; synaptic strength inferred from a toy model; S1 excluded, S3/S4 merged; rate-equalised thresholds mean amplitude differences are removed by design.
- Own: the result that deep sleep is "closest to criticality" conflicts with other work arguing for criticality in wake and departure in deep sleep/anesthesia (e.g. Tagliazucchi et al. 2016); it depends on α measuring distance, which also reflects slow-wave synchrony (large co-activations) rather than branching. Later work by the same group (Priesemann 2014; Wilting 2018) moved to τ and MR estimates. Epileptic tissue may be included.

## Relevance to this project
- Axis: Avalanches. Closest methodological template for scalp EEG among the reading list:
  - Rate-equalised thresholding (same event rate per channel and condition) is a strong control for PS vs NPS and ayahuasca vs placebo, where amplitude/power differ: our `binarization.py` uses SD thresholds; we should add a fixed-rate option and test robustness.
  - Bin in units of ⟨IEI⟩ = 1/(rN); sweep 1/32–4 ⟨IEI⟩.
  - Fit cutoff power law and report α (cutoff) in addition to τ: α is a continuous index of deviation, more stable than τ with few channels.
  - Expect the cutoff at s ≈ N_channels (19).
- Caveat: large synchronous slow waves (and photic driving) raise s̄ and lower α without implying a change of branching; check with Fano/MR.

## Key equations / definitions
- ⟨IEI⟩ = 1/(rN)
- f(s) ∝ e^(−αs) s^(−τ)
- σ = ⟨n(t)/n(t−1)⟩ over non-empty preceding bins
- Shape scaling S(t,d) ∼ F(t/d) d^b

## Related papers cited that we should know
- Beggs & Plenz 2003.
- Priesemann, Munk & Wibral 2009: subsampling.
- Clauset, Shalizi & Newman 2009: power-law fitting.
- Klaus, Yu & Plenz 2011: statistics of avalanche power laws (cutoff fitting).
- Bak, Tang & Wiesenfeld 1987.
- Maris, Schoffelen & Fries 2007: cluster-based permutation.
