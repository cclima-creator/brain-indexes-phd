# Near-Critical Dynamics in Stimulus-Evoked Activity of the Human Brain and Its Relation to Spontaneous Resting-State Activity
- Oshrit Arviv, Abraham Goldstein, Oren Shriki, 2015, Journal of Neuroscience 35(41):13927–13942. DOI: 10.1523/JNEUROSCI.0477-15.2015
- Drive: not on Drive (full text via Undermind, cite key Arv15)
- Type: empirical (human MEG)
- Read: full (via Undermind full-text reader; methods, results, figures, discussion)

## Question
Are stimulus-evoked human cortical dynamics (not only rest) near-critical in the avalanche sense, how do they relate to resting-state avalanches within the same person, and does the branching parameter fluctuate around stimulus onset?

## Data and methods
- 21 healthy right-handed women, 22.6 ± 3.0 y. Whole-head MEG, 248 magnetometers (1 bad → 247), fs 1017.25 Hz, online 0.1–400 Hz.
- Task: visual oddball, grey-scale male faces (45 images, 5 actors) 1000 ms, ISI 1300–1700 ms; press for female faces (16.67%); male faces analysed (task-irrelevant). 4 min rest, 10 stimulus blocks, 4 min rest.
- Epochs: rest 1600 ms (300 ms overlap); stimulus −300…+1300 ms; fixation −300…+1600 ms; central 1000 ms (1300 ms for fixation) analysed.
- Preprocessing: line noise, vibration, heartbeat removal; ICA for blinks/eye/heart (visual selection); epoch rejection for muscle/jumps; offline band-pass **0.8–80 Hz**.
- Events: z-score each sensor (mean/SD over all that subject's data), **±3 SD** (both polarities; ≈0.1% false positives vs best-fit Gaussian); one event at the extreme of each excursion.
- Bin **Δt = 3.93 ms** (4 samples) ≈ mean IEI (3.96 ± 0.59 ms evoked, 3.98 ± 0.63 ms rest). Avalanche = run of bins with ≥1 event bounded by empty bins; size = number of events, duration = number of bins.
- Exponents: MLE (Clauset 2009 cited) with xmin–xmax = all observed avalanches; **no goodness-of-fit p, no likelihood-ratio vs alternatives**. Also κ (Shew 2009 distance to reference power law).
- Branching σ = mean over avalanches of n(2nd bin)/n(1st bin), no exclusion; variants σ_all (all consecutive bin pairs) and σ_last (penultimate/last).
- Shape collapse S(t,T) = F(t/T)·χ(T), χ ∝ T^b, ⟨S⟩(T) ∝ T^(b+1); durations 5–14 bins only (19.7–55.1 ms).
- Surrogate: **phase-shuffled MEG** per channel (spectrum preserved, temporal correlations destroyed). Array-subset analysis for the cutoff.
- Time-resolved σ in 200-ms windows around stimulus; Bonferroni-corrected comparisons to rest.

## Main results
| measure | evoked | rest |
|---|---|---|
| size exponent α | −1.47 ± 0.07 | −1.48 ± 0.09 |
| duration exponent β | −2.01 ± 0.10 | −2.03 ± 0.12 |
| σ | 1.15 ± 0.16 | 1.15 ± 0.22 |
| κ | 0.99 ± 0.02 | 0.98 ± 0.03 |
- Pooled: α = −1.50 both; β = −2.00 / −2.03. σ_all = 0.56 ± 0.07 / 0.56 ± 0.10 (much lower); σ_last = 1.15 ± 0.17 / 1.14 ± 0.23.
- Size cutoff ~100–200 events, grows with number of sensors (R² = 0.93, p < 0.05) → finite-size.
- Within-subject correlations evoked vs rest: IEI r = 0.955, α r = 0.755, σ r = 0.748, κ r = 0.767, β r = 0.702 (all p < 0.0001). Evoked distributions more similar across subjects than rest.
- Shape: b + 1 = 1.48 (evoked), 1.50 (rest); b = 0.37 / 0.40. Crackling-noise prediction (−β−1)/(−α−1) = 2.16 ± 0.15 / 2.18 ± 0.22 — **does not match** ≈1.4–1.5 (attributed to the narrow duration range and pooling).
- Phase-shuffled surrogates: no power law.
- σ time course: preparatory rise from ~−800 ms, peak, then sharp drop; differs from rest in −700…+400 ms (p < 0.05 Bonf.). Evoked: 20.73 vs 19.66 avalanches/s (+5.42%); high-rate window 72–145 ms post-stimulus.

## Claims about criticality and evidence
Near-critical dynamics in both rest and evoked activity (α ≈ −1.5, β ≈ −2, κ ≈ 1, σ ≈ 1, surrogate failure), with transient stimulus-locked gain (σ) fluctuations interpreted as E/I balance changes. Authors explicitly say "near-critical", and that subsampling cannot exclude slightly subcritical.

## Limitations and criticisms
- Stated: sensor subsampling; individuals may differ in distance to criticality; shape collapse over one decade; event-rate differences may reflect head–sensor distance; sensor-level network interpretation.
- Own: σ estimator depends strongly on which bins are used (σ = 1.15 vs σ_all = 0.56!) — a direct demonstration that conventional σ is estimator- and bin-dependent; σ > 1 from first/second bin is a known bias (avalanche initiation). No GOF / LLR vs lognormal; xmin/xmax = full range. Crackling-noise relation fails. Phase-shuffle is a weak null (does not test time-varying drive, Priesemann & Shriki 2018, nor coarse-sampling bias). MEG sensors sum large populations → apparent criticality from reverberating dynamics possible (Wilting & Priesemann 2019).

## Relevance to this project
- **Axis Avalanches**: the closest template for our scalp pipeline: z-score, ±3 SD both polarities, extreme-point event, bin ≈ IEI (~4 ms in MEG), MLE exponents, σ ancestors, phase-shuffled surrogate. Our `binarization.binarize(mode="peak", thresh_type="both")` and `branching_ratio_ancestors` match it. Their σ vs σ_all gap shows why we compute three σ estimators and must not interpret their absolute value; add GOF + LLR (our `power_law.py` does) and the exponent relation.
- Time-resolved σ around stimuli is directly transferable to IPS trains (PS vs NPS): event-locked branching parameter. With 19 EEG channels the size cutoff will be ~tens of events, so fits span little more than one decade.

## Key equations
L(α|x) = Π P_α(x_i); σ = (1/N_av) Σ n_2/n_1; (−β−1)/(−α−1) = b + 1 (with their sign convention).

## Related papers cited that we should know
Shriki et al. 2013 J Neurosci (MEG avalanches at rest); Shew et al. 2009 (κ); Clauset 2009; Friedman 2012 (shape collapse); Beggs & Plenz 2003.
