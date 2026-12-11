# Ch. 9 — Lorenz Equations (pp. 337–383)

Part III: Chaos. The waterwheel, Lorenz system properties, strange attractor, Liapunov exponent,
definitions of chaos and attractor, Lorenz map, parameter space (transient chaos, hysteresis), synchronized
chaos. Notes in our own words.

## Sections covered
9.0 Introduction · 9.1 A Chaotic Waterwheel (Malkus–Howard; derivation by P. Matthews) · 9.2 Simple
Properties of the Lorenz Equations · 9.3 Chaos on a Strange Attractor · 9.4 Lorenz Map · 9.5 Exploring
Parameter Space · 9.6 Using Chaos to Send Secret Messages · Exercises.

## Key concepts
- **Lorenz equations**: x' = σ(y - x), y' = rx - y - xz, z' = xy - bz (σ Prandtl, r Rayleigh, b geometry).
  Classic values σ = 10, b = 8/3, r = 28. Only two quadratic nonlinearities.
- **Waterwheel**: continuity PDE ∂m/∂t = Q - Km - ω∂m/∂θ plus torque balance Iω' = -νω + gr∫m sin θ dθ.
  Fourier expansion: only the first harmonic (a1, b1) couples to ω -> closed 3D system equivalent to Lorenz.
  A **mode reduction** from infinite dimensions to 3 — an example of how a spatially extended system can have
  low-dimensional dynamics. Rayleigh number πgrq1/(K²ν) > 1 needed for steady rotation (drive vs dissipation).
- **Properties**: symmetry (x, y) -> (-x, -y); **dissipative**: ∇·f = -(σ + 1 + b) < 0, volumes shrink as
  V(0)e^{-(σ+1+b)t} -> attractor has zero volume; no quasiperiodic tori and no repelling fixed points/cycles.
  General formula V' = ∫ ∇·f dV.
- **Fixed points**: origin (globally stable for r < 1 via Liapunov function V = x²/σ + y² + z²); pitchfork at
  r = 1 creating C± = (±√(b(r-1)), ±√(b(r-1)), r - 1); C± stable for 1 < r < rH = σ(σ + b + 3)/(σ - b - 1)
  (≈ 24.74), lost by a **subcritical Hopf**: an unstable **saddle cycle** (possible only in ≥3D) shrinks onto C±.
  After rH there are no nearby attractors, yet trajectories stay in a bounded ellipsoid (trapping region).
- **Strange attractor**: aperiodic motion on a zero-volume "infinite complex of surfaces" (Lorenz) — a fractal of
  dimension ≈ 2.05. Apparent merging of sheets is an illusion of projection/resolution.
- **Sensitive dependence**: ||δ(t)|| ≈ ||δ0|| e^{λt}, λ ≈ 0.9 for the Lorenz attractor; ln||δ|| vs t is roughly
  linear with wiggles and **saturates** at the attractor size. n-dimensional system has n **Liapunov exponents**
  (growth rates of principal axes of an evolving infinitesimal ellipsoid); "the" Liapunov exponent is the
  largest.
- **Prediction horizon** t_h ≈ (1/λ) ln(a/||δ0||): logarithmic in initial precision — a millionfold better
  measurement only multiplies the horizon by 2.5 in the worked example.
- **Working definition of chaos**: aperiodic long-term behavior (not rare: open set or positive probability)
  in a deterministic system (no noise) with sensitive dependence (positive Liapunov exponent). Exponential
  instability alone (x' = x) is not chaos.
- **Attractor** = closed set that is invariant, attracts an open set (its **basin**), and is **minimal**.
  **Strange attractor** = attractor with sensitive dependence (often fractal; "chaotic attractor" vs "fractal
  attractor" emphasize dynamics vs geometry).
- **Lorenz map**: successive maxima z_{n+1} = f(z_n) lie on an almost 1D curve with |f'| > 1 everywhere ->
  every closed orbit is unstable (product of slopes > 1). Different from a Poincaré map (1 number instead of 2;
  works because attractor is nearly 2D). **Tucker (1999)** proved rigorously that the Lorenz attractor exists.
- **Parameter space (σ = 10, b = 8/3)**: r < 1 origin globally stable; r = 1 pitchfork; r ≈ 13.926 homoclinic
  explosion creating a non-attracting chaotic invariant set -> **transient chaos** (metastable chaos /
  pre-turbulence; e.g. r = 21: erratic wandering before settling on C±); r ≈ 24.06 the set becomes a strange
  attractor; **24.06 < r < 24.74 coexistence of strange attractor and stable fixed points -> hysteresis between
  chaos and equilibrium; a large perturbation can switch states**; 28 < r < 313 mostly chaos with periodic
  windows (99.5–100.8, 145–166, >214.4); r > 313 globally attracting limit cycle (pendulum-like rocking).
- **Synchronized chaos (Pecora & Carroll 1990; Cuomo & Oppenheim)**: a receiver copy of the Lorenz circuit
  driven by the transmitter signal u(t) synchronizes to it (error e -> 0) from any initial condition — proven with
  a Liapunov function in which the chaotic coefficient cancels: E = ½(e1²/σ + e2² + 4e3²). Masking a message
  with chaos; not every drive variable works (Ex. 9.6.4).

## Key equations
- Lorenz: (σ(y-x), rx - y - xz, xy - bz); ∇·f = -(σ+1+b).
- rH = σ(σ + b + 3)/(σ - b - 1).
- t_horizon ≈ (1/λ) ln(a/||δ0||).

## Exercises worth noting
- 9.1.4 Maxwell–Bloch laser model -> Lorenz; 9.2.6 Rikitake dynamo (geomagnetic reversals: irregular switching).
- **9.3.1 Quasiperiodicity ≠ chaos**; 9.3.8 definition of attractor; **9.3.9 exponential divergence numerically**,
  9.3.10 time horizon.
- 9.4.2 tent map as model of Lorenz map.
- **9.5.4 Hysteresis between a fixed point and a strange attractor**; **9.5.6 transient chaos**.
- 9.6.1–9.6.5 synchronized chaos, Pecora–Carroll drive–response, which drives work, masking.

## Relevance to brain/EEG
- **Chaos axis (Axis 4) — definitions and pitfalls**: the operational test of chaos is a positive largest
  Liapunov exponent *and* aperiodicity *and* determinism. EEG is noisy and non-stationary: a positive
  "Lyapunov" estimate (Rosenstein/Wolf/Kantz) from short EEG segments mostly reflects noise and filtering, not
  deterministic chaos. Strogatz's caveats matter for estimation: the ln-divergence curve is linear only in an
  intermediate range (wiggles from nonuniform stretching; saturation at attractor size); the slope must be
  read in the scaling region, which in noisy data may not exist. Report λ as a complexity/instability index,
  not as proof of chaos, unless surrogate tests reject linear-stochastic nulls.
- **Prediction horizon**: the logarithmic horizon motivates prediction-error-based measures (nonlinear
  prediction, permutation-based forecasting): if EEG were low-dimensional chaos, predictability would decay
  exponentially at rate λ; noise-driven linear systems lose predictability differently. Seizure-prediction
  literature using λmax (Iasemidis) relied on such ideas — and later failed rigorous validation.
- **"Edge of chaos" and Lorenz's parameter sweep**: the r-sweep shows ordered regimes (fixed points, cycles),
  transient chaos, coexistence/hysteresis between order and chaos, and chaotic regimes with periodic windows.
  "Edge of chaos" claims for the brain (ayahuasca, PPR) should specify which transition is meant (e.g. onset of
  transient chaos at a homoclinic explosion vs crisis creating a strange attractor vs the λ = 0 boundary in
  random networks) — they are dynamically different.
- **Seizures as low-dimensional order**: Lorenz at large r becomes a simple limit cycle — analogous to the
  hypothesis that ictal EEG is *less* complex (lower dimension, lower λ, higher regularity) than interictal EEG,
  consistent with many studies showing decreased complexity/entropy during seizures and PPR. Expect Axis 4 to
  drop and Axis 3 (synchrony) to rise during a PPR.
- **Transient chaos and metastability**: long irregular epochs that eventually settle (or switch) — a model for
  irregular pre-ictal or post-stimulus activity that ends in a stereotyped state; also a warning that short
  recordings of a non-chaotic system can look chaotic.
- **Coexistence of chaos and equilibrium with hysteresis (24.06 < r < 24.74)**: large perturbations can move the
  system between qualitatively different attractors — the same logic as a flash train switching cortex from
  irregular background activity to a paroxysmal attractor.
- **Synchronization of chaotic systems**: two chaotic units driven by a shared signal can synchronize without
  having periodic dynamics; PLV/coherence between EEG channels can arise from common drive (e.g. thalamic or
  photic input) rather than direct coupling — and identical synchronization is possible even for chaotic
  units. Interpreting the Synchrony axis requires considering common input (IPS is literally a common drive to
  all occipital channels).
- **Dissipation and dimension**: the brain is a driven dissipative system; attractors have zero phase-space
  volume and fractional dimension (Ch. 11) — the basis of correlation-dimension estimates of EEG.

## Careful about
- Liapunov exponents from data require: stationarity, sufficient length (the attractor must be revisited many
  times), adequate embedding, noise level well below attractor size, and comparison with surrogates.
  With 5 ICA components underlying 19 channels and band-pass filtering, the effective dynamics are strongly
  shaped by preprocessing.
- Absence of stable periodic behavior in a finite simulation/recording does not prove a strange attractor
  (Lorenz's skeptic); conversely transient chaos can mimic chaos.
