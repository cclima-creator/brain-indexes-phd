# Can a time varying external drive give rise to apparent criticality in neural systems?
- Viola Priesemann, Oren Shriki, 2018, PLoS Computational Biology 14(5):e1006081. DOI 10.1371/journal.pcbi.1006081. Not on Drive (Undermind, cite key Pri18).
- Type: model / method (null model)
- Read: full
- Reading-list entry #67.

## Question
Can non-critical, uncoupled Poisson units produce power-law-like avalanche distributions if their common rate varies slowly in time? If so, which additional measures distinguish such apparent criticality from a near-critical branching process?

## Data and methods
- Inhomogeneous Poisson process (IPP): independent Poisson units sharing a common rate envelope r(t); no coupling. Population treated as one Poisson process with summed rate.
- Drives: piecewise-constant rates held much longer than avalanches (e.g. four levels {1,2,5,10}/18; 300 rates drawn over r ∈ [0.01, 5] with a weighting function); sinusoidal envelope (mean 1, amplitude 1, period ≈ 250 s).
- Weighting for a target duration exponent −β: w(r|β) = [−log(1 − e^(−r))]^(β−1) / [(1 − e^(−r)) e^(−r)]; for β = 2 ≈ 1/r at low r, ≈ constant at high r.
- Comparator: near-critical branching process σ = 0.999, mean rate 1, drive h = 0.001 per step. Shuffled IPP → homogeneous Poisson (HPP).
- Avalanche: consecutive non-empty bins of width Δt; size = events; duration = non-empty bins. For Poisson, Δt and r enter only via rΔt.
- Additional measures: mean size vs duration s̄(d), IEI distribution, event-count distribution, Q(Δt) (spike-count ratio), Fano factor, population power spectrum, bin-size dependence.
- Real data example: 12 macaque sessions, individually and pooled.

## Main results
- HPP: exponential durations; sizes with approximately exponential tail.
- IPP: approximate size exponent ≈ −1.5 and duration ≈ −2 (Fig. 1 reference slopes −1.6 and −2.0), with cutoffs (e.g. s ≈ 80, nearly two decades); sinusoidal drive gives about three decades of apparent power law. A perfect power law is impossible with a normalizable mixture of exponentials.
- Pooling 12 macaque sessions, none individually power-law, gives a pooled power law over > 2 decades (slope ≈ −1.6).
- Discriminating measures: IPP s̄(d) ∼ d (slope ≈ 1, violating the crackling-noise relation implied by its exponents); IPP IEIs look power-law (mixture of exponentials); event counts not power law; Q(Δt) ≈ 1 for IPP vs maximum ≈ 500 for BP; Fano factor much higher for BP; IPP spectrum flat vs BP power law over > 2 decades; IPP distributions change markedly with bin, BP nearly invariant.
- No shape-collapse test reported for the IPP.

## Claims about criticality / dynamics and the evidence
- Slow, broad-range rate modulation can create apparent criticality in avalanche distributions (analytical + simulation).
- Passive statistics cannot rule out a drive that perfectly mimics criticality; perturbations or control-parameter manipulations are ultimately needed.

## Limitations and criticisms
- Authors: phenomenological, uncoupled model; requires specific rate weighting to produce −1.5/−2.
- Own: real EEG modulation (alpha bursts, sleep spindles, stimulus trains) is not slow relative to avalanches in all cases; still the core lesson (common drive creates heavy tails) applies.

## Relevance to this project
- Axis: Avalanches. Our IPS protocol is a textbook time-varying external drive (flash trains at changing frequencies), and ayahuasca sessions have slow drifts of state. Before any criticality claim:
  1. Compute avalanche statistics within stimulation-frequency blocks, not pooled across blocks, and never pool across subjects with different event rates (Fig. 6 pitfall).
  2. Check s̄(d) slope against (τ_t − 1)/(τ − 1): an IPP gives slope ≈ 1.
  3. Check bin-size invariance; compute Fano factor and spectrum of event counts.
  4. Surrogate: rate-matched inhomogeneous Poisson events with the empirical slow rate envelope (e.g. rate smoothed over seconds), per channel, then repeat the full pipeline (`binarization.py` → `power_law.py`).
- Our `power_law.py` exponent fits alone cannot separate drive from criticality.

## Key equations / definitions
- HPP duration: P_D(d|r) = e^(−rd)(e^r − 1)^(d−1); P_{A≥1}(a) = r^a / ((e^r − 1) a!)
- IPP distributions = rate mixture of HPP distributions, weighted by time at each rate × avalanche rate
- Shape scaling F(t,d) = F_u(t/d) d^ν

## Related papers cited that we should know
- Beggs & Plenz 2003: avalanches.
- Sethna, Dahmen & Myers 2001: crackling noise scaling relations.
- Friedman et al. 2012: universal critical dynamics, shape collapse.
- Priesemann et al. 2014: driven slightly subcritical.
- Shriki et al. 2013: MEG avalanches.
- Touboul & Destexhe 2015/2017: power laws without criticality from time-varying fields.
- Newman 2005: mechanisms generating power laws.
