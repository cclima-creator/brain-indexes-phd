# Ch. 5 — Linear Systems (pp. 137–154)

Part II begins: two-dimensional flows. Notes in our own words.

## Sections covered
5.0 Introduction · 5.1 Definitions and Examples (harmonic oscillator; uncoupled system; stability language) ·
5.2 Classification of Linear Systems (eigen-solutions; trace–determinant diagram) · 5.3 Love Affairs · Exercises.

## Key concepts
- 2D linear system x' = Ax, A = [[a, b], [c, d]]; superposition holds; origin always a fixed point.
  **Phase plane** = (x, y) plane with the vector field.
- Harmonic oscillator x' = v, v' = -ω²x: closed elliptical orbits ω²x² + v² = C (energy conservation);
  origin is a **center**.
- Uncoupled example x' = ax, y' = -y shows: **stable node** (trajectories approach tangent to the *slow*
  eigendirection; in backward time parallel to the fast one), **star** (equal rates), **line of fixed points**
  (a = 0), **saddle** (a > 0) with **stable manifold** (initial conditions that reach x* as t -> +∞) and
  **unstable manifold** (reach x* as t -> -∞).
- **Stability language**: *attracting* (trajectories converge), *Liapunov stable* (start close, stay close for
  all time), *neutrally stable* (Liapunov stable but not attracting: centers, lines of fixed points),
  *asymptotically stable* = both. θ' = 1 - cos θ: attracting but not Liapunov stable (large excursion
  before return — note the excitable-like flavor).
- **Eigensolutions** x(t) = e^{λt} v with Av = λv; general solution x(t) = c1 e^{λ1 t} v1 + c2 e^{λ2 t} v2.
  Characteristic equation λ² - τλ + Δ = 0, **τ = trace = λ1 + λ2, Δ = det = λ1 λ2**,
  λ = (τ ± √(τ² - 4Δ))/2.
- Complex eigenvalues λ = α ± iω (α = τ/2, ω = ½√(4Δ - τ²)): **spirals** (decaying oscillation α < 0, growing
  α > 0) or **centers** (α = 0, period 2π/ω).
- Repeated eigenvalues: **star node** (two eigenvectors) or **degenerate node** (one; borderline between node
  and spiral).
- **Trace–determinant classification (Fig. 5.2.8)**: Δ < 0 saddle; Δ > 0 and τ² > 4Δ node; τ² < 4Δ spiral;
  τ < 0 stable, τ > 0 unstable; τ = 0 center; Δ = 0 non-isolated fixed points. Saddles, nodes, spirals are
  generic (open regions); centers, stars, degenerate nodes are borderline (curves).
- Love affairs (Romeo & Juliet): R' = aJ, J' = -bR gives a center (endless cycle). Identical cautious lovers
  (a < 0, b > 0): stable node if a² > b², saddle if a² < b² (explosive love or war, along R = J).

## Key equations
- λ² - τλ + Δ = 0; τ = λ1 + λ2; Δ = λ1λ2.
- Damped oscillator / LRC circuit: node vs spiral depends on damping (overdamped vs underdamped).

## Exercises worth noting
- 5.1.10–5.1.11 formal definitions of attracting / Liapunov stability.
- 5.2.12–5.2.13 LRC circuit and damped oscillator classification (over-, critically, under-damped).
- **5.2.14 Random linear systems**: probability that a random 2x2 system is a saddle/node/spiral — a
  reminder that "typical" behavior depends on the ensemble (relevant to random-matrix views of networks).
- 5.3.x romantic styles (playful exercises on sign structure of A).

## Relevance to brain/EEG
- **Linearized cortex / damped oscillator view of EEG rhythms**: many EEG models (e.g. linear stochastic
  neural-field / neural-mass models fitted to spectra) treat a rhythm as a **stable spiral driven by noise**:
  the spectral peak sits at ω = ½√(4Δ - τ²) and its width is set by the damping |α| = |τ|/2. Approaching a
  Hopf bifurcation (Ch. 8) means α -> 0: the peak sharpens and grows — critical slowing down in the
  oscillatory form. So Power (Axis 1) peak height/width and autocorrelation decay carry information about
  the distance to an oscillatory instability.
- **Noise-driven linear system as null model**: a stable spiral + noise produces quasi-periodic, alpha-like
  waxing-waning bursts without any limit cycle. This is the key null against claims of nonlinear oscillation
  or chaos (Axis 4) and against avalanche "criticality" (Axis 2): linear Gaussian surrogates (phase-randomized,
  AR models) instantiate exactly this chapter's systems.
- **Slow vs fast eigendirections**: after a perturbation (e.g. a flash), trajectories relax first along fast
  directions, then along the slow one; the slowest eigenvalue dominates recovery time. Stimulus-evoked
  relaxation (the "impulse response") of PS vs NPS could be compared via the decay rate of the slowest mode.
- **Saddles and their manifolds**: the stable manifold of a saddle is a **separatrix** — the threshold surface
  between basins. In bistable seizure models, whether a flash-induced kick crosses the separatrix decides
  whether a paroxysm starts; the direction of the kick matters, not only its size.
- θ' = 1 - cos θ (attracting but not Liapunov stable) is the boundary case of the SNIC excitable neuron (Ch. 4):
  small perturbations can trigger a full excursion — formal language for excitability.
- **ICA/linear mixing**: our 19 channels are linear combinations of 5 ICA components; linear transforms
  preserve eigenvalues of the underlying dynamics but rotate eigenvectors — fixed-point *type* is
  coordinate-invariant, the geometry seen in channel space is not.

## Careful about
- Linear stability classification of a *nonlinear* system is valid only for robust cases (Ch. 6: saddles,
  nodes, spirals); centers and degenerate cases can be changed by small nonlinear terms.
- A spectral peak alone cannot distinguish a noisy damped spiral from a noisy limit cycle; need amplitude
  distribution, bicoherence, or explicit nonlinear tests.
