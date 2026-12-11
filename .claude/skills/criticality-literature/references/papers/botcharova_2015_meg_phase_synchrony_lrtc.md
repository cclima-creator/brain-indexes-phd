# Resting state MEG oscillations show long-range temporal correlations of phase synchrony that break down during finger movement
- Maria Botcharova, Luc Berthouze, Matthew J. Brookes, Gareth R. Barnes, Simon F. Farmer, 2015, Frontiers in Physiology 6:183. DOI: 10.3389/fphys.2015.00183. PMID 26136690, PMC4469817
- Drive: not on Drive (full text via Undermind, cite key Bot15)
- Type: empirical (MEG) + method (DFA of phase-difference derivative, ML-DFA)
- Read: full (via Undermind; exact per-band means only in figures, values below marked as plot-read)

## Question
Do moment-to-moment fluctuations of phase synchrony between left and right motor cortex show LRTC at rest, and does sustained bilateral finger tapping disrupt them?

## Data and methods
- 7 right-handed healthy participants; 275-channel CTF MEG, 600 Hz. Beamformer → one source per motor cortex (sources chosen on beta-band motor responses).
- 10 trials × (30 s rest + 30 s bilateral index tapping ~1 Hz); same-condition trials stitched.
- Narrow bands of **2 Hz** from ~4.5 to 39.5 Hz; spectral peaks 10.5 and 21.5 Hz at rest.
- Synchrony: Hilbert phase difference Δφ(t) between the two sources, then its **first time derivative** (rate of phase change) — not PLV/coherence.
- DFA on dΔφ/dt: 20 log-spaced windows **1–30 s** (max = 1/10 of record), linear detrending, H from log-log regression. **ML-DFA**: compare linear, polynomial, root, log, exponential, spline fits of the fluctuation function by AIC; keep H only if linear wins.
- Controls: synthetic signals with Gaussian white-noise phase difference, empty-room recordings, phase-shuffled phase-difference-rate (H ≈ 0.5). Permutation statistics with correction.

## Main results
- Rest: H > 0.5 in alpha/mu and beta (plot-read ≈ 0.56–0.63 alpha/mu; 0.55–0.58 beta); gamma ≈ 0.50–0.55. Example H = 0.62 rest vs 0.54 tapping.
- Movement lowers H towards 0.5; significant at 12.5–14.5 Hz (p < 0.05) and 23.5–25.5 Hz (p < 0.01), mean differences ≈ 0.055 and 0.065. During movement only alpha/mu differs from shuffled.
- Against noise controls: beta 23.5–25.5 Hz; alpha/mu 10.5–12.5 Hz (vs Gaussian) and 12.5–14.5 Hz (vs empty-room).

## Claims and evidence
Resting inter-hemispheric motor synchrony has LRTC (H > 0.5), resembling a pre-critical, not fully synchronised Kuramoto regime (their 2012/2014 models); movement makes it more random. Authors state power-law scaling alone does not establish criticality.

## Limitations and criticisms
- Stated: n = 7; one pair of sources; beta-based source selection; stitched 30-s segments; sustained, not transient, movement.
- Own: effect sizes small (ΔH ≈ 0.06); H values near 0.5–0.6; stitching creates discontinuities at 30-s joins which affect windows up to 30 s.

## Relevance to this project
- Axis Synchrony (`synchrony_criticality/`): a concrete LRTC-of-synchrony index — DFA of the derivative of the Hilbert phase difference — with ML-DFA as a validity check (only report H if the fluctuation function is linear in log-log). Directly applicable to PS vs NPS during IPS (rest vs stimulation like rest vs movement) and to ayahuasca. With scalp EEG, use source/ICA or Laplacian signals and a zero-lag-insensitive check, because volume conduction locks phases.

## Key equations
Δφ(t) = atan{(H[s1]s2 − s1H[s2]) / (s1s2 + H[s1]H[s2])}; α_autocorr = 2 − 2H; H > 0.5 → LRTC.

## Related papers cited that we should know
Botcharova et al. 2012 PRE (PLI not critical); Botcharova et al. 2014 (ML-DFA, "Markers of criticality in phase synchronization", Front Syst Neurosci); Linkenkaer-Hansen 2001; Kitzbichler 2009.
