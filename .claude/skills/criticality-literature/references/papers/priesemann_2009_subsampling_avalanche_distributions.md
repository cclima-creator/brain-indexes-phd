# Subsampling effects in neuronal avalanche distributions recorded in vivo
- Viola Priesemann, Matthias H. J. Munk, Michael Wibral, 2009, BMC Neuroscience 10:40. DOI 10.1186/1471-2202-10-40. Not on Drive (Undermind, cite key Pri09).
- Type: empirical + model
- Read: full (Supplementary Fig. S2 described in text only)
- Reading-list entry #66.

## Question
How does sampling only a few sites change avalanche-size distributions and the branching parameter of a critical system, and does this help interpret sparse in vivo LFP recordings?

## Data and methods
- LFP from 3 macaques (M1, M2 ventral PFC; M3 dorsolateral PFC), visual short-term memory task; up to 16 microelectrodes on a square grid, spacing 0.5 or 1.0 mm; 5–150 Hz, 1 kHz; 3 sessions, 3,418 trials (1,000 ms baseline, 500 ms sample, 3,000 ms delay, 2,000 ms test).
- Events: each channel z-scored on pre-stimulus baseline; for every deflection lobe between zero crossings, absolute area; event if area > 5 SD of baseline lobe areas (chosen to match spike rates).
- Avalanche: successive non-empty bins; size = total events; bins 2, 4, 8 ms (models: 2, 4, 8 steps).
- σ: mean ratio of events in next bin to events in current bin within avalanches.
- Models on 50×50 grids, infinite STS: Abelian sandpile (ASM, nearest neighbours), random-neighbour model (RNM, dissipation r = 0.010923), forest-fire model (FFM, growth p = 2.4%).
- Sampling geometries mimicking the arrays: s2 (4×4 centred, spacing 2, 14 sites), s5 (spacing 5, 15 sites), c2 (spacing 2 near a corner, 14 sites); coverage test 4×4, 10×10, 20×20, 25×25, 50×50.
- Peak/drop measure δ at s = N; dissimilarity factor DF = SD over 1 ≤ s ≤ 2N of log ratio data/model (bins 4, 8). Shuffling trials across sites as surrogate.

## Main results
- Fully sampled: power laws up to s ≈ 500, τ = 1.1 (ASM), 1.0 (FFM), 1.4 (RNM); σ ≈ 1 at small bins, decreasing at larger bins (finite size).
- Subsampled: no model kept a simple power law. ASM s2: power-law-like for s < 10 then peaks at N and multiples of N (stronger at larger bins); ASM s5: peaks vanish, steady decay; ASM c2: fewer large avalanches (boundary dissipation). RNM: "apparently subcritical" decay, depends on number of sites not geometry. FFM: bump near 0.8N for corner sampling.
- About 25% coverage needed for a robust power-law approximation (ASM, FFM), slope still different.
- LFP: M1 power-law-like for s < 10 then peaks at multiples of N with drops ≥ 1 order of magnitude; M2 between power law and exponential; M3 steep decay near s = N. σ < 1 at 2–8 ms; > 1 at larger bins (Suppl. S2).
- Best DF: M1–ASM s2 2.42; M2–ASM s5 0.82; M3–ASM s5 1.41 (fully sampled ASM: 3.99, 2.43, 3.07).
- Shuffling weakens peaks (p < 0.001): peaks reflect inter-site interactions.

## Claims about criticality / dynamics and the evidence
- Lack of a power law or σ ≠ 1 under subsampling does not rule out criticality; peaks can make a critical system look supercritical while σ < 1. Evidence: models with known criticality.
- Comparing data with subsampled models is more informative than with fully sampled models. The authors do not claim the brain is SOC; STS is hard to define in vivo.

## Limitations and criticisms
- Authors: 3 animals, ≤ 16 sites; thresholded LFP events are not spikes; specific grid models; 25% is a rough guide; models have infinite STS unlike cortex; ASM not physiological.
- Own: the paper predates the MR estimator; its message on σ was later made quantitative (Wilting & Priesemann 2018).

## Relevance to this project
- Axis: Avalanches. With 19 scalp channels we are in the extreme subsampling regime: expect peaks at s ≈ N_channels and multiples (we should check for a bump at s = 19 or at the number of ICA components), and an apparent subcritical decay. A bump at s = N in EEG is also expected from volume conduction (one source seen by all channels) — the shuffle-across-channels surrogate separates genuine co-activation from single-channel statistics.
- What to copy: lobe-area threshold as an event definition alternative; report σ and f(s) together over several bins; trial/channel shuffle surrogate; compare with subsampled models at matched geometry.

## Key equations / definitions
- f(s) ∝ s^(−τ), normalised by number of elementary events
- σ = ⟨n(t+1)/n(t)⟩ within avalanches
- δ: drop at s = N vs extrapolation with slope −1 from the next three sizes
- DF = SD_s[log(f_data/f_model)], 1 ≤ s ≤ 2N

## Related papers cited that we should know
- Beggs & Plenz 2003, 2004: avalanches in slices and their stability.
- Bak, Tang & Wiesenfeld 1987; Drossel & Schwabl 1992 (forest fire); Dhar 2006 (sandpile theory).
- Gireesh & Plenz 2008: avalanches nested in theta and beta/gamma during development.
- Stumpf, Wiuf & May 2005: subnets of scale-free networks are not scale-free.
- Jensen 1998: SOC book.
