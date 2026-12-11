# Growing Critical: Self-Organized Criticality in a Developing Neural System
- Felipe Yaroslav Kalle Kossio, Sven Goedeke, Benjamin van den Akker, Borja Ibarz, Raoul-Martin Memmesheimer, 2018, Phys Rev Lett 121:058301. DOI: 10.1103/PhysRevLett.121.058301
- Source: PDF via Undermind (cite key Kos18)
- Type: model / theory
- Read: full main text + supplemental material via Undermind full-text reader
- Reading list: Wilting & Priesemann 2019, ref #41

## Question
Can homeostatic neurite growth in a developing network bring it to avalanche statistics of a (near-)critical branching process, and can these be derived analytically?

## Data and methods
- No data. N excitatory stochastic (Hawkes-type) neurons: rate f_i relaxes to spontaneous rate f_0 with τ; each spike adds input g·A_ij (overlap area of neurite disks). Radii grow at rate K and shrink at each own spike, so growth stops when the rate reaches f_sat.
- Standard: N = 100, τ = 10 ms, g = 500 Hz, f_0 = 0.01 Hz, f_sat = 2 Hz, K⁻¹ = 10⁶ s.
- Avalanches: spikes binned, contiguous non-empty bins = avalanche; t_bin = 45 ms (30 ms for subcritical example); bin chosen from analytical splitting/merging error estimates; robust for 35-90 ms, not for 10 ms. Fits with Clauset-type methods.

## Main results
- Stationary branching parameter σ = 1 − f_0/f_sat: standard parameters give σ = 0.995; f_sat = 0.04 Hz gives σ = 0.75.
- Sizes follow a Borel distribution; near criticality tail s^−3/2 with exponential cutoff s_c ≈ (σ − ln σ − 1)⁻¹; durations tail exponent 2. Pure power laws ruled out; power law with cutoff fits.
- Fluctuations of overlap and rate < 1%; results unchanged when growth is frozen; long refractoriness (4τ) destroys the statistics.

## Claims about criticality / dynamics and the evidence behind them
Homeostatic growth produces a slightly subcritical state, whose distance to criticality 1 − σ is set by the ratio of spontaneous drive to target rate. Analytical derivation plus simulations.

## Limitations and criticisms
- Authors: linear additive interactions, low spontaneous rate, excitatory only; strong nonlinearity or refractoriness break the result.
- Own: an explicit mechanistic derivation of the reverberating regime: m = 1 − h/rate (exactly the Wilting-Priesemann relation A_{t+1} = mA_t + h at stationarity, with h/rate = 1 − m). Bin choice matters even in the model (10 ms fails).

## Relevance to this project
- Key equation for interpreting our estimates: in a driven branching process at stationarity, 1 − m = external input / total activity. Any stronger external drive (e.g. photic stimulation) at fixed homeostatic target lowers m; fitting m on stimulated vs rest blocks must account for changed input h.
- Bin size must be chosen with a criterion (splitting vs merging), not to make σ = 1. Our EEG avalanche code should report results over a range of bins.
- Expected avalanche-size cutoff s_c gives a direct way to convert a measured cutoff into ε = 1 − m.

## Key equations / definitions
- σ = 1 − f_0/f_sat.
- Borel: P(s) = (sσ)^{s−1} e^{−sσ}/s!; tail P(s) ∝ s^{−3/2} e^{−(σ − ln σ − 1)s}.

## Related papers cited that we should know
- Hennig et al. 2009 — developmental emergence of criticality in models.
- Hawkes 1971; Hawkes & Oakes 1974 — self-exciting point processes as branching (cluster) processes.
- Tetzlaff et al. 2010 — SOC in developing cultures (reading list #85).
- Clauset et al. 2009 — power-law fitting.
