# Ch. 10 — One-Dimensional Maps (pp. 385–434)

Part III: Chaos. Discrete-time dynamics x_{n+1} = f(x_n): fixed points and cobwebs, the logistic map
(numerics and analysis), periodic windows and intermittency, the Liapunov exponent of a map, universality
(Feigenbaum) and experiments, renormalization. Notes in our own words.

## Sections covered
10.0 Introduction · 10.1 Fixed Points and Cobwebs · 10.2 Logistic Map: Numerics · 10.3 Logistic Map:
Analysis · 10.4 Periodic Windows · 10.5 Liapunov Exponent · 10.6 Universality and Experiments ·
10.7 Renormalization · Exercises.

## Key concepts
- **Why maps**: (i) tools to analyze flows — Poincaré maps (Ch. 8) and the Lorenz map (Ch. 9);
  (ii) models in their own right (discrete generations, sampled data, stroboscopic forcing);
  (iii) simple laboratories for chaos — a 1D map can be chaotic, whereas a 1D flow cannot.
- **Fixed points and linear stability**: x* = f(x*); a small perturbation multiplies by the
  **multiplier** λ = f'(x*) each step. |λ| < 1 means stable; |λ| > 1 means unstable; |λ| = 1 is
  marginal. λ = 0 is **superstable**: the error shrinks quadratically, not geometrically (Newton's
  method is the classic example).
- **Cobweb diagram**: a graphical iteration that bounces between the graph of f and the diagonal. It
  shows global behavior and the sign of f' (monotone vs. oscillating approach).
- **Logistic map** x_{n+1} = r x_n (1 − x_n), with 0 ≤ r ≤ 4 and x in [0, 1]:
  - For r < 1, extinction (x* = 0).
  - For 1 < r < 3, the nonzero fixed point x* = 1 − 1/r is stable.
  - At r = 3 the 2-cycle is born.
  - A period-doubling cascade follows, with r_n → r∞ ≈ 3.5699.
  - Beyond r∞ the **orbit diagram** shows chaos mixed with periodic windows. The period-3 window
    starts at r = 1 + √8 ≈ 3.8284.
  - At r = 4 the map is chaotic on all of [0, 1].
- **Flip (period-doubling) bifurcation**: occurs when the multiplier passes through −1. The fixed point
  loses stability and a 2-cycle appears; analytically, p, q are the roots of the quadratic from
  f²(x) = x after dividing out the fixed points. The 2-cycle is stable for 3 < r < 1 + √6 ≈ 3.449,
  with multiplier λ = f'(p)f'(q) = −r² + 2r + 4. Flips can be supercritical or subcritical
  (exercise 10.3.11). A flip has no counterpart in 1D flows: it needs overshoot.
- **Periodic windows and the tangent bifurcation**:
  - The period-3 window appears when f³ touches the diagonal: a **saddle-node (tangent) bifurcation**
    of f³ creates a stable and an unstable 3-cycle.
  - Inside the window, the 3-cycle then period-doubles itself (3·2^n), a miniature copy of the whole
    diagram.
- **Intermittency**:
  - Just before the tangent bifurcation (r slightly below 1 + √8), orbits show long nearly
    period-3 **laminar phases** interrupted by **chaotic bursts**. The laminar phases happen while the
    orbit passes through the narrow channel between f³ and the diagonal, the **ghost** of the
    saddle-node.
  - The mean laminar length scales like (r_c − r)^{−1/2}, the same square-root bottleneck law as
    Ch. 4. This is **type I intermittency** (Pomeau–Manneville); the chapter notes it also occurs in
    lasers, chemical reactions and Josephson arrays.
  - Exercise 10.4.8 shows intermittency in Lorenz near r ≈ 166.
- **Liapunov exponent of a map**: λ = lim (1/n) Σ_{i=0}^{n−1} ln|f'(x_i)|, averaged along the orbit.
  - λ < 0 for stable cycles and λ > 0 for chaos.
  - λ = 0 at each period-doubling point, where the multiplier is −1.
  - λ → −∞ at superstable points.
  - For the logistic map, λ(r) is negative with downward spikes in the periodic region and mostly
    positive beyond r∞, dipping negative in the windows.
  - The tent map has λ = ln r everywhere, so it is chaotic for r > 1 and has no windows.
- **Universality**:
  - Any unimodal map with a smooth quadratic maximum (logistic, sine map r sin πx, etc.) has the same
    period-doubling scaling:
    - **δ** = lim (r_n − r_{n−1})/(r_{n+1} − r_n) ≈ 4.669;
    - **α** ≈ −2.5029, the rescaling of the cycle's nearest-neighbour distance to the maximum,
      flipping sign each doubling.
  - The **U-sequence** (Metropolis–Stein–Stein) fixes the *order* in which periodic windows appear
    (1, 2, 2×2, 6, 5, 3, ...) for all such maps: qualitative universality. The numbers depend only on
    the order of the maximum (quartic maxima give different constants, exercise 10.7.7).
- **Experiments**:
  - Libchaber's convecting mercury in a magnetic field showed the cascade; the measured δ agreed to
    within error bars.
  - The chapter's table lists hydrodynamic, electronic, optical and acoustic experiments with δ
    measured roughly 4.3 ± 0.8.
  - The **Rössler system** (x' = −y − z, y' = x + ay, z' = b + z(x − c)) shows a period-doubling
    cascade as c increases. Its successive-maximum Lorenz map is nearly 1D and unimodal, which explains
    why a 3D flow obeys 1D-map universality.
- **Caution in the text**: universality is expected only for low-dimensional, strongly dissipative
  systems with an effectively 1D return map. It is **not** expected for spatially extended,
  many-degree-of-freedom turbulence (the text contrasts this with, e.g., fibrillating hearts).
- **Renormalization** (Feigenbaum):
  - Near the cascade, f² at the next superstable parameter, viewed in a window shrunk by α and
    inverted, looks like f itself.
  - Iterating this "zoom and double" operation converges to a universal function g that solves
    **g(x) = α g(g(x/α))**, with g(0) = 1 and g'(0) = 0, which fixes α.
  - δ is the unstable eigenvalue of the doubling operator at this fixed point.
  - A "pedestrian" one-step version (quadratic truncation) gives α ≈ −2.24 and δ ≈ 1 + √17 ≈ 5.12,
    compared with the true −2.50 and 4.67.
  - This is the same logic as the renormalization group at critical points.

## Key equations
- x_{n+1} = f(x_n); multiplier λ = f'(x*); n-cycle multiplier = Π f'(x_i) over the cycle.
- Logistic: x* = 1 − 1/r, f'(x*) = 2 − r → flip at r = 3; 2-cycle stable until r = 1 + √6.
- Period-3 onset: r = 1 + √8; laminar length ~ (r_c − r)^{−1/2}.
- λ = lim (1/n) Σ ln|f'(x_i)|; tent map λ = ln r.
- δ = 4.669201..., α = −2.502907...; r∞ = 3.569946...; g(x) = α g²(x/α).

## Key results
- Chaos needs only one dimension in discrete time.
- Period doubling, windows created by tangent bifurcations, and type I intermittency are generic in
  unimodal maps.
- The quantitative constants δ and α are universal for quadratic maxima.
- Renormalization explains the universality as a fixed point of a scaling operator.

## Worked examples (selection)
- Fixed points and stability of x_{n+1} = sin x_n, of cos x_n, and of the logistic map.
- Superstable cycles of the logistic map used to locate the cascade numerically.
- Liapunov exponent of the tent map computed in closed form.
- Iteration of the sine map vs. logistic map showing the same orbit diagram shape.
- Rössler cascade, with its Lorenz map as a 1D unimodal curve.

## Exercises relevant to us (brief)
- **10.1.12–13 Newton's method**: superstability and quadratic convergence.
- **10.3.7–10 decimal/binary shift maps**: chaos via loss of digits. These are exact solutions for
  r = 4 and illustrate symbolic dynamics.
- **10.4.5 band merging and crisis**: a sudden change of the chaotic attractor's extent, analogous
  to abrupt state changes.
- **10.4.8 intermittency in Lorenz**: bursts interrupting laminar periodic phases; a model for
  rhythms interrupted by irregular bursts.
- **10.4.9 period doubling in Lorenz**.
- **10.5.6–7 Liapunov exponent vs. parameter**: λ = 0 at period-doubling points.
- **10.6.2 "critical slowing down"**: convergence slows near bifurcation points, which is why
  superstable cycles are used to measure δ numerically. This is the same phenomenon as an early-warning
  signal, here as a numerical nuisance.
- **10.7.8–9 renormalization approach to intermittency**: the ghost-channel scaling derived by RG.

## Relevance to brain/EEG
- **Stroboscopic maps under IPS**: sampling EEG once per flash (or per stimulus cycle) turns a
  periodically forced cortex into a map. Period doubling (responses alternating every other flash,
  i.e. subharmonic responses), tangent bifurcations into locked states, and intermittent locking are
  all expected generic routes in such maps. A PPR could appear as a flip-like alternation, or as
  intermittent bursts near a locking/unlocking tangent bifurcation (link to Ch. 4 and Ch. 8
  entrainment).
- **Intermittency as a model for bursts**: type I intermittency gives laminar (regular) epochs
  interrupted by bursts, with a −1/2 power-law scaling of mean laminar length vs. distance to threshold.
  It is a deterministic alternative to noise-driven switching for interrupted rhythms, spike–wave
  bursts, or "on–off" dynamics. It also gives a way to test proximity to a tangent bifurcation:
  laminar-length statistics should change systematically with a control parameter (e.g. flash rate or
  photic intensity).
- **Chaos axis (Lyapunov)**:
  - The map formula λ = ⟨ln|f'|⟩ is the conceptual basis of Lyapunov estimators. In EEG the derivative
    is not known, so we estimate divergence of nearby reconstructed states (Rosenstein, Wolf, etc.).
  - λ ≈ 0 marks bifurcation points: a largest-exponent estimate near zero may indicate proximity to a
    period-doubling or other bifurcation, not "edge of chaos" per se.
  - λ dips sharply negative in periodic windows. A chaotic regime can therefore contain narrow
    parameter ranges of strong order, so non-monotone relations between a control parameter and λ are
    expected.
- **Universality ≠ brain universality**: the Feigenbaum constants belong to low-dimensional,
  strongly dissipative systems with effectively 1D return maps. Do not expect δ ≈ 4.669 or
  U-sequences in scalp EEG mixtures of many sources. The word "universality" here (renormalization
  of maps) is related to, but distinct from, the critical-exponent universality used in the
  avalanche/criticality axis. Renormalization in this chapter is a useful conceptual bridge to
  scaling arguments in that axis.
- **Critical slowing down appears again** (10.6.2): convergence slows as |multiplier| → 1. This is the
  discrete-time version of the early-warning signals discussed in Ch. 2–3 and in the epilepsy
  literature (whose empirical support is mixed).

## Cautions
- The beautiful cascade is for a single 1D parameter family. Real data seldom shows more than 2–3
  doublings, and noise smears the higher ones.
- Positive λ in a deterministic map is chaos; a positive estimate from noisy EEG is not proof of
  chaos (surrogates needed; see Ch. 12 notes).
- Intermittency can be mimicked by noise-induced switching between states, or by a slow parameter
  drift. Distinguishing these requires parameter-dependent scaling, not single recordings.
- Superstable points and λ → −∞ are idealizations; finite-precision and noise floor everything.
