# Ch. 12 — Strange Attractors (pp. 461–496)

Part III: Chaos. The geometric intuition behind chaos (stretching and folding), the baker's and pastry
maps, the Hénon map, the Rössler system, chemical chaos and **attractor reconstruction (delay
embedding)**, and the forced double-well oscillator (Poincaré sections, transient chaos, fractal basin
boundaries). Notes in our own words.

## Sections covered
12.0 Introduction · 12.1 The Simplest Examples (pastry map, baker's map, importance of dissipation) ·
12.2 Hénon Map · 12.3 Rössler System · 12.4 Chemical Chaos and Attractor Reconstruction ·
12.5 Forced Double-Well Oscillator (transient chaos, fractal basin boundaries) · Exercises.

## Key concepts
- **Stretch–fold–reinject**: this mechanism reconciles boundedness with exponential divergence.
  - Volumes contract in some directions (dissipation) and stretch in others (sensitive dependence).
  - The stretched blob must fold back to stay bounded.
  - Repetition produces layers within layers. The attractor is locally (smooth curve or sheet) ×
    (Cantor set).
  - The book's analogy is filo or croissant dough.
- **Pastry map vs. Smale horseshoe**: the book reserves "horseshoe" for Smale's map. Smale's map has
  a chaotic invariant set that is a **strange saddle**, not an attractor. It is the basis of rigorous
  chaos theory (exercise 12.1.7).
- **Baker's map**: (x, y) → (2x, ay) for x ≤ ½, and (2x − 1, ay + ½) otherwise.
  - Stretch ×2 in x, compress ×a in y, cut and stack.
  - For a < ½ it is dissipative (area factor 2a < 1). Its attractor is a Cantor set of line segments
    that attracts all orbits, with box dimension d = 1 + ln2 / ln(1/a), which tends to 2 as a → ½.
  - For a = ½ it is area-preserving: no attractor, orbits shuffle forever ("conservative chaos").
- **Dissipative vs. conservative**: area- or volume-contracting systems can have attractors.
  Area-preserving (Hamiltonian) systems cannot, because an attractor must attract an open set.
  A dissipative map or flow also cannot have repelling fixed points.
- **Hénon map**: x_{n+1} = y_n + 1 − a x_n², y_{n+1} = b x_n.
  - Built as stretch/fold (T′), contraction (T″) and reflection (T‴), to mimic Lorenz with
    adjustable dissipation. Lorenz squashes volume ~14,000-fold per circuit, which hides its fine
    structure.
  - Properties: invertible for b ≠ 0 (unlike the logistic map), with a unique past. Area contracts
    by |det J| = |b| everywhere. There is a trapping region for suitable parameters. Some orbits
    escape to infinity.
  - Standard values a = 1.4, b = 0.3. As a increases: fixed point → 2-cycle → period-doubling → chaos
    with windows.
  - Zooming shows self-similar bundles of curves (1, 2, 3 grouping). The attractor is the closure of
    a branch of the **unstable manifold of a saddle** (Benedicks–Carleson): smooth along, Cantor-like
    across.
- **Rössler system**: x' = −y − z, y' = x + ay, z' = b + z(x − c). It has a single quadratic term xz.
  - Strange attractor at a = b = 0.2, c = 5.7.
  - Stretching by spiraling out, folding through the third dimension, and reinjection. This shows
    why a flow needs **three dimensions** for chaos (link to Poincaré–Bendixson, Ch. 7).
  - Its Poincaré section is a topological Cantor set of curves: the attractor is locally a ribbon ×
    Cantor set.
- **Chemical chaos (Belousov–Zhabotinsky, Roux, Simoyi, Wolf, Swinney)**:
  - Only bromide concentration B(t) is measured, in a stirred flow reactor with flow rate as the
    control parameter.
  - The case for determinism, not uncontrolled noise, rests on four steps:
    1. a delay-reconstructed attractor that looks like Rössler's;
    2. a Poincaré section lying on a curve, so the attractor is approximately a 2D sheet;
    3. successive section crossings X_{n+1} vs. X_n falling on a smooth **unimodal 1D map**;
    4. experimental period-doubling and the U-sequence order of periodic windows as flow rate
       varies.
  - Low dimensionality here comes from **stirring** (spatial homogeneity) plus strong dissipation.
    The book is explicit that chemical turbulence is beyond this theory.
- **Attractor reconstruction (Packard et al. 1980; Takens 1981)**:
  - From one observable, form delay vectors (B(t), B(t + τ), B(t + 2τ), ...). For a system on an
    attractor this gives a topologically faithful copy of the dynamics.
  - **Embedding dimension**: increase it and track the correlation dimension. For a deterministic
    attractor the estimate levels off at the true value; for noise it keeps rising. The method
    breaks down when the embedding dimension is large, because points become sparse.
  - **Delay τ**: for noisy data, optimum about 1/10 to 1/2 of the mean orbital period (Fraser &
    Swinney 1986). Example: for x = sin t, τ = π/2 (quarter period) gives a circle, the "most open"
    reconstruction. Small τ gives a cigar along the diagonal, which is easily blurred by noise.
  - The **warning is explicit**: claims of chaos in stock prices, **brain waves**, heart rhythms or
    sunspots are often dubious. The book points to Kaplan & Glass (1993) for distinguishing chaos
    from noise.
- **Forced double-well (Duffing-type) oscillator**: ẍ + δẋ − x + x³ = F cos ωt, potential
  V = x⁴/4 − x²/2, from the Moon–Holmes magneto-elastic beam. With δ = 0.25 and ω = 1:
  - F = 0.18: several coexisting stable limit cycles confined to one well.
  - F = 0.40: chaotic cross-well motion. The phase-plane projection is a tangle because the state
    is (x, y, t). A **stroboscopic Poincaré section** (sample once per drive period) reveals a
    fractal strange-attractor cross-section. Simulations agree qualitatively with the experiment.
  - F = 0.25: **transient chaos** — erratic hopping across the hump before settling into one well.
    The final well depends sensitively on the initial condition (x0 = 0.2 vs. 0.195).
  - **Fractal basin boundaries** (Moon & Li 1985): the boundaries between basins of coexisting
    periodic attractors are fractal. Near them the *final state* is unpredictable even though both
    final states are simple.
  - Exercise 12.5.2: coexistence of a strange attractor and a limit cycle.

## Key equations
- Baker: d_box = 1 + ln2/ln(1/a); area factor 2a.
- Hénon: x' = y + 1 − ax², y' = bx; det J = −b; a = 1.4, b = 0.3.
- Rössler: x' = −y − z, y' = x + ay, z' = b + z(x − c); a = b = 0.2, c = 5.7.
- Delay vector: x(t) = (s(t), s(t + τ), ..., s(t + (m−1)τ)).
- Double-well: ẍ + δẋ − x + x³ = F cos ωt.

## Key results
- Chaos in flows requires ≥ 3 dimensions; in invertible maps ≥ 2; in non-invertible maps 1.
- Strange attractors are generated by stretching and folding. Their transverse structure is
  Cantor-like and they are often the closure of an unstable manifold.
- A single observable can reconstruct the attractor (Takens). Correlation-dimension saturation with
  embedding dimension is the classic, but fragile, determinism test.
- Periodically forced bistable systems readily show chaos, transient chaos and fractal basin
  boundaries.

## Worked examples (selection)
- Baker's map acting on a face; existence of its attractor via nested compact sets; its box dimension.
- Hénon map: inverse and constant area contraction.
- Delay embedding of sin t for various τ.
- Double-well oscillator at F = 0.18, 0.40 and 0.25.

## Exercises relevant to us (brief)
- **12.1.7 Smale horseshoe**: the chaotic saddle, i.e. transient chaos and the geometry of escape.
- **12.1.9 standard map**: area-preserving chaos.
- **12.4.2 quasiperiodic data**: the delay embedding of a two-frequency signal should look like a
  torus. A useful sanity test for EEG with two rhythms, e.g. alpha plus the IPS drive frequency.
- **12.4.3–4**: reconstruct Rössler and Lorenz from one variable and compare τ with the orbital
  period. These are validation tests for our embedding code.
- **12.5.1 basins of the unforced double-well**: interleaved spiral basins as damping → 0.
- **12.5.2 coexisting chaos and limit cycle**: multistability between irregular and regular regimes.
- **12.5.3 Ueda attractor**: a forced Duffing-type oscillator.
- **12.5.4–5 driven pendulum**: chaos and fractal basin boundaries. The pendulum is the second-order
  cousin of the phase models of Ch. 4 and 8.

## Relevance to brain/EEG
- **Delay embedding is the foundation of the Chaos axis.** Lyapunov and correlation-dimension
  estimates from EEG all start from a reconstruction such as this one. The chapter fixes the two
  practical choices and their failure modes:
  - Choose τ around 1/10–1/2 of the dominant cycle. For alpha (~10 Hz, period ~100 ms) that is
    roughly 10–50 ms. Mutual-information first-minimum (Fraser–Swinney) is the referenced method.
  - Choose embedding dimension by saturation; false nearest neighbours is the modern equivalent.
  - Data sparsity caps the dimension that can be resolved. Short EEG epochs, as in IPS trains of a
    few seconds, allow only very low embedding dimensions.
  - **Do not** use the 19 rebuilt channels as "coordinates" of state space without accounting for
    the rank-5 constraint from the ICA reconstruction: the effective dimension is capped by the
    preprocessing. Embedding single ICA components, or the 5 component time series, is cleaner.
- **The book's explicit caution about "chaos in brain waves"** should be cited when framing the Chaos
  axis. Measures such as Lyapunov exponents or permutation entropy are better described as
  *complexity/irregularity indices* compared across conditions (PS vs. NPS, ayahuasca vs. placebo),
  backed by surrogate data (phase-randomized, IAAFT), than as evidence of deterministic chaos.
  Stirring and strong dissipation are what made BZ low-dimensional; cortex is spatially extended
  and noisy, so low-dimensional chaos is not the default assumption.
- **Stroboscopic Poincaré sections under IPS**: periodic photic stimulation is a forced system. The
  state includes the drive phase, so raw phase portraits look tangled. Sampling EEG at a fixed phase
  of each flash (a stroboscopic section) is the natural tool:
  - a fixed point in the section means 1:1 entrainment;
  - k points mean a period-k or subharmonic response;
  - a closed curve means quasiperiodicity (no locking);
  - a fractal scatter means chaos, and noise also gives scatter.
  This gives a principled way to study the PPR as a change in the forced response, and it ties to
  the circle-map/Arnold-tongue picture of Ch. 4 and 8.
- **Forced bistable systems as a PPR template**: the double-well oscillator is a minimal model of a
  bistable system (normal vs. paroxysmal state) under periodic drive. It shows four things:
  1. weak forcing keeps the system in its well (no PPR);
  2. stronger forcing causes cross-well switching, regular or chaotic;
  3. at intermediate forcing, the final state depends sensitively on the initial state.
     **Fractal basin boundaries and transient chaos** then make *whether* a given train triggers a
     paroxysm intrinsically hard to predict near threshold, even in a deterministic model. This
     matches the probabilistic, trial-to-trial variability of PPR and its dependence on the
     ongoing state at stimulus onset.
  4. coexisting attractors (12.5.2) are the multistability picture of epilepsy, as in the
     Lopes da Silva or Kalitzin models.
- **Transient chaos**: irregular activity before settling (e.g. after stimulus onset, or before a
  paroxysm) can come from a chaotic saddle, not a chaotic attractor. Positive finite-time Lyapunov
  estimates on short epochs may reflect transients.
- **Unstable manifolds of saddles** organize attractors and transitions (Hénon). In seizure models
  the saddle separating rest and seizure, together with its manifolds, sets thresholds. This is the
  same geometry as the separatrix in Ch. 6–8.

## Cautions
- Attractor reconstruction assumes stationarity, low noise, enough data and a deterministic
  generator. EEG violates all of these to some degree.
- A saturating correlation dimension is necessary but not sufficient evidence for chaos: filtered
  or coloured noise and nonstationarity can mimic it. Use surrogates and prediction-based tests
  (Kaplan & Glass 1993; Theiler et al. surrogates).
- A Poincaré-section scatter in noisy data cannot by itself discriminate chaos from noise. Look for
  structure: a 1D return map, or a fractal pattern that persists across noise levels.
- The double-well example uses specific parameter values. Its phenomena are generic in kind, but
  their thresholds are not transferable to cortex.
