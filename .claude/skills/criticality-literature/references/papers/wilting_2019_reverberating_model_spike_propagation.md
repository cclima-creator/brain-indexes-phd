# Between perfectly critical and fully irregular: a reverberating model captures and predicts cortical spike propagation
- Jens Wilting, Viola Priesemann, 2019, Cerebral Cortex 29(6):2759–2770 (volume/pages from the reading list; DOI 10.1093/cercor/bhz049 from Undermind metadata). The text read was the arXiv version 1804.07864v2 (12 March 2019, earlier title "On the ground state of spiking network activity in mammalian cortex"). Not on Drive (Undermind, cite key Wil18b).
- Type: empirical + model
- Read: full (main text, Materials and Methods, Supplementary 1–4, figures). Read from the preprint; minor differences with the journal version are possible.
- Reading-list entry #93.

## Question
Is spiking cortex in vivo closer to the asynchronous-irregular (AI) state (m = 0) or to criticality (m = 1)? Estimate m without subsampling bias and test whether a branching model at the estimated m predicts other observables better than AI or near-critical models.

## Data and methods
- Macaque lateral prefrontal cortex during a short-term memory task: 12 sessions, up to 16 microelectrodes/tetrodes.
- Cat visual cortex (area 18), anesthetized, spontaneous: 50 sorted single units (dataset pvc3, CRCNS).
- Rat dorsal CA1, open-field foraging: 8 datasets, 4 or 8 shanks (31, 64 or 55 channels), single- and multi-unit spikes.
- Population spike count a_t, bin Δt = 4 ms (propagation time between neurons).
- MR estimator: slopes r_k of a_{t+k} on a_t, fit r_δt = b·m^(δt/Δt). Max lag: rat 10 s (k_max = 2500), cat 600 ms (k_max = 150), monkey 2 s (k_max = 500). Estimates consistent under further subsampling down to about 5–10 neurons. Conservative stationarity/exponential-fit checks: 14 of 21 recordings pass.
- Model: branching network N = 10^4, each active neuron has κ = 4 random postsynaptic targets each activated with p = m/κ; Poisson input h/N per neuron, h = R Δt N (1 − m) to match the measured rate R. Three matched models: AI (m = 0), in vivo-like (m = m̂), near-critical (m = 0.9999). Cat example: m̂ = 0.98, n = 50, R = 7.25 Hz → h = 290 (AI), 5.8 (reverberating), 0.029 (near-critical).
- Same subsampling as the experiment (n units drawn from the model). Avalanche = activity between empty bins (size = summed activity). Model comparison by likelihood of avalanche distributions.

## Main results
- m̂ = 0.963–0.998, median 0.98; τ = 100 ms – 2 s, median 247 ms. Cat m̂ = 0.98 (Fig. S1: 0.979), τ = 188 ms. Monkey sessions 0.953–0.996; rats mostly 0.998 (one 0.977).
- Population-activity distribution p(a_t): in vivo-like model best in 15/21 experiments (4 and 40 ms bins).
- Avalanche size/duration distributions: neither exponential (AI) nor power law (near-critical); reverberating model favoured by likelihood in 18/21 experiments.
- Spike-count cross-correlations (cat): reproduced, from ≈ 0.004 at 4 ms to ≈ 0.3 at 2 s bins; in most monkey and rat recordings measured correlations were smaller than predicted.
- Single-unit ISI distributions and Fano factors (median ≤ 10, mostly ≈ 1) do not discriminate AI from reverberating dynamics.
- Predictions: whole-network Fano factor ≈ 40 at 4 ms, ≈ 4000 at bins of seconds (m = 0.98); one extra spike triggers ≈ 20–1000 extra spikes; externally generated activity 0.1–7%, median 2%.

## Claims about criticality / dynamics and the evidence
- Cortex operates in a reverberating, slightly subcritical regime (m ≈ 0.98, τ of hundreds of ms), between AI and critical. Evidence: MR estimates in three species; matched model predicts avalanche and activity distributions better than both alternatives in most recordings.
- Deviations of in vivo avalanches from power laws are not merely subsampling artefacts: a subcritical model explains them.
- Single-neuron statistics look Poisson-like even when the network has long memory: subsampling hides collective dynamics.
- Authors cannot exclude "as close to criticality as possible" (quasicriticality limited by input, finite size, refractoriness).

## Limitations and criticisms
- Authors: minimal phenomenological branching model (no morphology, heterogeneity, inhibition explicitly, topology); effective m lumps E and I.
- Own: m depends on Δt (m = e^(−Δt/τ)), so only τ is comparable across studies; 7/21 recordings failed the checks (non-stationarity is common); avalanche distributions were not studied across bin sizes; spikes only, no LFP/EEG.

## Relevance to this project
- Axis: Avalanches. The paper is the template for replacing "σ ≈ 1?" with "where on the m axis, and with what τ?". For our EEG: compute summed event counts per bin across the 19 channels (or 5 ICA components), apply MR with k_max covering several hundred ms to seconds, require the exponential (and no-offset) fit to pass, report m with Δt and τ.
- Our `branching_ratio_sweep()` (4–18 ms) shows σ varies with bin: expected, because both subsampling and m = e^(−Δt/τ) depend on Δt. Compare τ across bins instead of σ.
- Use matched models: simulate a branching network with m̂ and rate matched to our event rate, subsample to 19 "sensors", and compare avalanche distributions with those of m = 0 and m = 0.9999 models: a principled null for our power-law fits in `power_law.py`.
- Caution for EEG: a scalp event is not a spike; volume conduction makes channels non-independent, which the model does not include.

## Key equations / definitions
- r_δt = b·m^(δt/Δt); τ = −Δt/ln m; m = e^(−Δt/τ)
- h = R Δt N (1 − m) (input matched to rate)
- Avalanche: contiguous non-empty bins; size = summed activity.

## Related papers cited that we should know
- Wilting & Priesemann 2018 Nat Commun: MR estimator.
- Priesemann et al. 2014: driven slightly subcritical in vivo.
- Beggs & Plenz 2003: avalanches in slices.
- Williams-García et al. 2014: quasicriticality.
- Zierenberg et al. 2018: homeostasis and input set m.
