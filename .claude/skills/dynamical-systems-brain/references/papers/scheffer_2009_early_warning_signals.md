# Early-warning signals for critical transitions
- Scheffer M, Bascompte J, Brock WA, Brovkin V, Carpenter SR, Dakos V, Held H, van Nes EH, Rietkerk M, Sugihara G. 2009. Nature 461:53-59 (Review). DOI: 10.1038/nature08227. Drive: https://drive.google.com/file/d/1SoCqQGXlYLcKIzxmvqRq1uUFeuEZsbXM/view
- Type: review (theory + cross-disciplinary examples)
- Read: full (text extraction partly scrambled in two-column parts and Box 2/3 equations; content reconstructed, figure panels only via captions)

## Question
Are there generic, system-independent statistical signatures that a complex system (ecosystem, climate, market, brain) is approaching a tipping point / critical transition, so that the transition can be anticipated without a detailed model?

## Data and methods
- Review; illustrations from models:
  - Box 1: fold (catastrophe) model with hysteresis; bifurcation points F1, F2; unstable middle branch is the basin boundary.
  - Fig. 1: stochastically forced harvested-population model dX/dt = X(1 - X/K) - c X^2/(X^2 + 1), K = 10, c = 1 (high resilience) vs c = 2.6 (low resilience). Reported: s.d. 0.016, lag-1 correlation 0.76 far from the bifurcation vs s.d. 0.091, correlation 0.90 close to it.
  - Box 2: dx/dt = c(x - a)(x - b), transcritical bifurcation at a = b; eigenvalues lambda1 = -c(b - a), lambda2 = c(b - a); recovery rate scales linearly with basin size (b - a) in this toy model.
  - Box 3: AR(1) derivation: y_{n+1} = e^{lambda dt} y_n + s e_n, so autocorrelation alpha = e^{lambda dt} -> 1 and Var = s^2/(1 - alpha^2) -> infinity as lambda -> 0.
  - Fig. 2: harvested population slowly driven across the fold; indicators (s.d., lag-1 AR coefficient) computed in a moving window on detrended (filtered) series (method of Dakos et al. 2008).
- Empirical examples: climate (8 abrupt climate shifts, Dakos 2008; greenhouse-icehouse 34 Myr ago), Younger Dryas flickering, desert vegetation patterns, fish stocks, finance (VIX), asthma, epileptic seizures (Fig. 5: EEG variance rising minutes before seizure onset, from McSharry et al. 2003 Nat Med).

## Main results
- Critical slowing down (CSD): near a local bifurcation the dominant eigenvalue -> 0, so (1) slower recovery from perturbations, (2) higher lag-1 autocorrelation, (3) higher variance. CSD starts far from the bifurcation and grows smoothly.
- Non-CSD indicators: rising skewness (unstable point approaching attractor from one side) and flickering (noise pushes the system back and forth between two basins inside the bistable region; seen as bimodality, variance, skewness).
- Hopf bifurcation also shows CSD (long damped transient oscillations). Non-local bifurcations (basin-boundary collisions) have no analytically defined indicator; oscillations may "stretch". Phase-locking bifurcations among coupled oscillators are associated with CSD.
- Spatial indicators: increased spatial coherence (cross-correlation) among coupled units, changes in patch-size distributions (power laws can appear or disappear depending on system class), self-organised regular patterns.
- Epilepsy: variance of EEG increases minutes before seizures; reduced dimensionality up to 25 min before (Elger & Lehnertz 1998); bursts and subclinical seizures hours before (Litt 2001) interpreted as flickering.

## Claims about criticality / dynamics and the evidence behind them
- Claim: generic EWS signal proximity to a wide class of thresholds (fold, transcritical, Hopf, and even non-catastrophic steep thresholds). Evidence: analytic (linearisation, AR(1)), simulations, lab experiments (lasers, squid axons), retrospective climate data. The epilepsy examples are anecdotal citations, not analysed here.
- Note: "critical" here means a bifurcation (tipping point), not the second-order phase-transition criticality of avalanches; the two overlap only in CSD-like signatures (long correlation times, large variance).

## Limitations and criticisms
- Stated: false negatives when the shift is not preceded by a slow approach to a threshold (rare large shock, i.e. noise-induced jump at constant distance from the bifurcation; or fast external forcing); need for long time series; changes in the noise regime distort indicators. False positives from trends in system or forcing. Results depend on detrending/filtering choices. Measurement noise lowers autocorrelation. Indicators are relative, not absolute.
- Own: no formal significance testing proposed here (later work: Dakos 2012, Kendall tau + surrogates). Variance can rise for trivial reasons (increased input amplitude). In EEG, autocorrelation at lag 1 sample is dominated by filtering and sampling rate; must define lag relative to dynamics.

## Relevance to this project
- Axis: Chaos / edge of chaos and Avalanches (criticality), plus Power (variance) and Synchrony (spatial coherence).
- PPR framing: the photoparoxysmal response under IPS can be either (a) a bifurcation crossing driven by the stimulation (slow control parameter: flash frequency / time in train), which predicts CSD (rising variance, AR(1), spectral reddening, rising spatial coherence) in the seconds before PPR onset and across increasing flash frequencies in PS but not NPS; or (b) a noise-induced jump in a bistable system with no parameter change (Lopes da Silva 2003 scenario), which predicts no CSD. PS vs NPS comparison of EWS trends is a direct test of these alternatives.
- What to compute: per-epoch/channel variance, lag-tau autocorrelation of band envelopes (alpha/beta/gamma), DFA exponent (`edge_of_chaos/chaos_indexes.py::compute_dfa`), spectral exponent, and Kuramoto R / metastability (`synchrony_criticality/kuramoto.py`) as functions of flash frequency and time within train; Kendall tau of the trend. A new module `avalanches_dynamics/transitions.py` (or a new `ews.py`) could host rolling-window EWS; Python: `ewstools` (Bury), or hand-coded pandas rolling + detrending.
- Cautions for our data: only ~19 scalp channels reconstructed from 5 ICA components, so "spatial coherence" is strongly inflated by volume conduction and the rank-5 reconstruction; IPS itself raises variance and autocorrelation at the stimulation frequency (SSVEP), a confound for EWS: must compare to NPS under identical stimulation and use non-stimulus bands or residuals after removing the driven response. Epochs are short; detrending window choice matters.

## Key equations / definitions
- Linearised recovery: de/dt = lambda1 e, lambda1 = df/dx at equilibrium.
- AR(1): y_{n+1} = alpha y_n + s e_n, alpha = exp(lambda dt); Var(y) = s^2 / (1 - alpha^2).
- Indicators: recovery rate, lag-1 autocorrelation, variance, skewness, flickering (bimodality), spatial cross-correlation.

## Related papers cited that we should know
- Wissel 1984 Oecologia: universal law of characteristic return time near thresholds.
- Van Nes & Scheffer 2007 Am Nat: slow recovery as indicator of nearby catastrophic shift.
- Dakos et al. 2008 PNAS: AR(1) increase before 8 abrupt climate shifts; detrending methodology.
- Carpenter & Brock 2006 Ecol Lett: rising variance as leading indicator.
- Guttal & Jayaprakash 2008 Ecol Lett: changing skewness.
- Berglund & Gentz 2006: noise-induced phenomena in slow-fast systems.
- Horsthemke & Lefever 1984: noise-induced transitions.
- McSharry, Smith & Tarassenko 2003 Nat Med: seizure prediction, variance as predictor ("are nonlinear methods relevant?").
- Litt et al. 2001 Neuron: seizures may begin hours before clinical onset.
- Elger & Lehnertz 1998 Eur J Neurosci: nonlinear prediction (dimension drop) before seizures.
- Kuznetsov 1995: Elements of Applied Bifurcation Theory.
- Scheffer 2009 book: Critical Transitions in Nature and Society.
