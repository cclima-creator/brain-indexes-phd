# Power-law statistics and universal scaling in the absence of criticality
- Jonathan Touboul, Alain Destexhe, 2017, Physical Review E 95: 012413. DOI 10.1103/PhysRevE.95.012413, PMID 28208383 (no PMC full text). Preprint 2015 (arXiv). Not on Drive.
- Type: model / theory
- Read: full text (14-page preprint) read INDIRECTLY through the Undermind full-text reader (sub-agent summary with numbers and figure locations), because PubMed has no full text and arxiv.org is blocked in this session. Not read line by line by me; values below are as reported by that reader. Simulation bin width and exact thresholds are not stated in the paper according to the reader.

## Question
Can non-critical networks reproduce all the usual hallmarks of criticality: power-law avalanche size and duration, power-law <S>(T), shape collapse? If so, which tests could discriminate?

## Data and methods
- Model 1: Brunel (2000) sparse E-I LIF network: 80% E / 20% I, connection probability ε = 0.1 (C = εN), delay D = 1.8 ms, J = 0.2 mV, refractory 2 ms, threshold 20 mV, reset 10 mV. Main avalanche example: synchronous-irregular (SI) regime, N = 1000, g = 5, ν_ext/ν_thr = 0.9. AI regime has no silences, so network-level spike avalanches cannot be defined there. Regime diagram SR/SI/AI in an appendix.
- Model 2 (surrogate): N = 2000 independent Poisson neurons sharing a rate equal to the positive part of an Ornstein–Uhlenbeck process (α = σ = 1). Variant with reflected Brownian rate in appendix.
- Avalanches: active time bins between silent bins; size = number of spikes, duration = number of bins.
- Fits: MLE with xmin by KS minimization and GOF p-value (Clauset); exponent γ of <S>(T) by power-law fit; shape collapse by rescaling time to T and amplitude by T^(γ−1).
- Analytical derivation of size and duration distributions for the surrogate in the large-N, slow-rate limit.
- Relaxation-time (critical slowing down) test across the SI–AI boundary (appendix); LFP-peak statistics in SI, AI and Poisson surrogate.

## Main results
- Brunel SI: τ (size) = 1.42, τ_t (duration) = 2.11, γ = 1.50; size fit KS 0.0097, p > 0.99; duration KS 0.031, p = 0.99; valid over about two octaves.
- OU-rate Poisson surrogate: τ = 1.47, τ_t = 1.9, γ = 1.4.
- Analytics (large N, slow rate): duration p_t ∝ 1/((t+1)(t+2)) → t^−2; size slope ≈ −3/2; <S>(T) ∝ T^(3/2). I.e. the mean-field branching exponents 3/2 and 2 arise from independent units with a shared slowly fluctuating rate.
- Crackling relation NOT satisfied: SI predicted (τ_t−1)/(τ−1) = 2.64 vs measured γ = 1.50; similar mismatch for the surrogate.
- Shape collapse works for both non-critical models.
- SI exists over a parameter region, not only at a transition; relaxation is a few ms inside SI, with slowing only near the SI–AI boundary.
- LFP-peak avalanche statistics give similar slopes (≈ −1.4) in SI, AI and Poisson surrogate: LFP peaks cannot distinguish regimes.

## Claims about criticality and the evidence
- Power-law size/duration and shape collapse are not sufficient for criticality (two non-critical counterexamples).
- Mechanism: "Boltzmann molecular chaos" / propagation of chaos – in large networks units become nearly independent but share a common fluctuating input; the population statistics then look scale-free.
- In these models the exponent of <S>(T) is not linked to size and duration exponents, so the scaling relation is a better discriminator for tails (this is the point Fontenele et al. 2019 later cited; see Destexhe & Touboul 2021 for why bulk fits still give false positives).
- Conclusion is cautionary: not "the brain is not critical", but that more discriminating methods are needed.

## Limitations and criticisms
- Common-input/latent-variable mechanism is similar to Priesemann & Shriki (cited by O'Byrne & Jerbi 2022 as a non-critical power-law mechanism) and Schwab et al. 2014 (critics agree), but proponents reply that a "shared slowly fluctuating rate" may itself be the signature of a near-critical (reverberating) population; the argument shifts the question to where the common fluctuation comes from.
- Bin width and threshold choices for avalanches not reported (per reader), which matters for reproduction.
- My reading is second-hand (sub-agent); verify numbers against the PDF before quoting in a paper.

## Relevance to this project
- Avalanches axis: the OU-rate Poisson surrogate is the simplest null model we should implement for EEG events: per-channel Poisson events with a common OU (or empirical envelope-derived) rate, matched mean rates, then the same `detect_avalanches` (max IEI 8 ms) and `power_law.py` fits. If surrogate exponents and shape collapse match the data, our avalanche indices reflect common drive (state/arousal, alpha envelope, photic drive at IPS frequencies) rather than criticality.
- IPS dataset: photic stimulation is precisely a strong shared time-varying input; PS vs NPS avalanche differences under IPS may be driven by the common rate. Ayahuasca changes alpha power (common slow modulation) – same caveat.
- Shape collapse (if we add it) must be compared with this surrogate, not interpreted alone.
- Synchrony axis: the SI vs AI distinction (Brunel) is a non-critical way to talk about synchrony changes; Kuramoto order parameter changes do not imply proximity to a critical point.

## Key equations / definitions
- Scaling relation (paper notation): γ = (α − 1)/(τ − 1), α = duration exponent, τ = size exponent, <S>(T) ∝ T^γ.
- Surrogate: neurons i = 1..N fire as Poisson with rate λ(t) = max(X_t, 0), dX = −αX dt + σ dW.

## Related papers cited that we should know
- Brunel 2000 – dynamics of sparsely connected E-I networks (SR, SI, AI states).
- Touboul & Destexhe 2010 – thresholded stochastic processes.
- Friedman et al. 2012 PRL – shape collapse in cultures (claim being tested).
- Sethna, Dahmen & Myers 2001 Nature – crackling noise and the scaling relation.
- Beggs & Plenz 2003 – neuronal avalanches.
