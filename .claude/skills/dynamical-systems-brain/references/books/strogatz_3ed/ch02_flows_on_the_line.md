# Ch. 2 — Flows on the Line (pp. 15–49)

Part I: One-dimensional flows. Notes in our own words.

## Sections covered
2.0 Introduction · 2.1 A Geometric Way of Thinking · 2.2 Fixed Points and Stability · 2.3 Population Growth ·
2.4 Linear Stability Analysis · 2.5 Existence and Uniqueness · 2.6 Impossibility of Oscillations ·
2.7 Potentials · 2.8 Solving Equations on the Computer · Exercises.

## Key concepts
- **1D autonomous system** x' = f(x); f does not depend on t (a nonautonomous x' = f(x,t) is really 2D).
- **Vector field on the line**: read x' = f(x) as a velocity at each x. Plot f(x) vs x, draw arrows: right where
  f>0, left where f<0. "Phase fluid", "phase point", "trajectory", **phase portrait**.
- **Fixed point** x*: f(x*) = 0 (equilibrium / steady / rest state). Stable fixed point = attractor/sink;
  unstable = repeller/source. Stability defined by small perturbations — **local** vs **global** stability
  (x' = x^2 - 1: x*=-1 locally but not globally stable).
- Qualitative shapes of x(t) (sigmoid, concavity) can be read off the graph of f without solving.
- **Logistic equation** N' = rN(1 - N/K): N*=0 unstable, N*=K stable; sigmoid growth if N0 < K/2. Strogatz
  stresses the model is a *metaphor*, not a law (fails for organisms with age structure/time delays).
- **Linear stability analysis**: u = x - x*, u' ≈ f'(x*) u. Sign of f'(x*) gives stability; |f'(x*)| is the
  decay/growth rate and **1/|f'(x*)| is the characteristic time scale** near the fixed point.
- If f'(x*) = 0 linearization is inconclusive: x' = -x^3 (stable), x^3 (unstable), x^2 (**half-stable**),
  0 (line of fixed points). These degenerate cases are exactly what appear at bifurcations.
- **Existence & uniqueness**: if f and f' are continuous, a unique solution exists for a short time.
  Non-uniqueness example x' = x^(1/3) from 0 (infinite slope). **Blow-up**: x' = 1 + x^2 reaches infinity in
  finite time (x = tan t).
- **No oscillations in 1D**: trajectories are monotonic; no overshoot, no damped or sustained oscillations,
  no periodic solutions. Topological reason: flow on a line never returns. (On a circle it can: Ch. 4.)
  Mechanical analog: overdamped limit b x' = F(x) (inertia negligible after a fast transient; see 3.5).
- **Potential**: f(x) = -dV/dx, dV/dt = -(dV/dx)^2 <= 0; particle slides downhill in heavy goo. Minima of V
  = stable fixed points, maxima = unstable. **Double-well potential** x' = x - x^3, V = -x^2/2 + x^4/4:
  **bistable** system (stable states at ±1, barrier at 0).
- **Numerics**: Euler (error ∝ Δt, first order), improved Euler/Heun (∝ Δt^2), 4th-order Runge–Kutta
  (k1..k4; standard workhorse); adaptive stepsize; round-off error if Δt is too small. XPPAUT recommended.

## Key equations
- Linearization: u' = f'(x*) u, solution u(t) = u0 exp(f'(x*) t); τ = 1/|f'(x*)|.
- Logistic: N' = rN(1 - N/K); f'(0) = r, f'(K) = -r.
- Double well: x' = x - x^3, V(x) = -x^2/2 + x^4/4.
- RK4: x_{n+1} = x_n + (k1 + 2k2 + 2k3 + k4)/6.

## Exercises worth noting
- **2.4.9 Critical slowing down**: x' = -x^3 decays algebraically (∝ t^(-1/2)), far slower than x' = -x.
  This is the mathematical core of critical slowing down at a degenerate (bifurcation) point.
- 2.2.14 Energy-balance climate model (3rd-ed. addition; continued in 3.1.6 as a tipping/saddle-node model).
- 2.3.3 tumor growth (Gompertz), 2.3.4 Allee effect (threshold), 2.3.6 language death, 2.5.1 finite-time
  approach, 2.5.2 blow-up, 2.6.2 & 2.7.7 proofs of no oscillations, 2.8.x numerical error orders.

## Relevance to brain/EEG
- **Bistability and the double well** are the simplest picture of an "interictal vs ictal" (or "no-PPR vs PPR")
  coexistence: two attractors separated by a barrier. In a purely gradient 1D picture, a seizure onset is a
  jump across the barrier, triggered either by a parameter change that removes the barrier (bifurcation, Ch. 3)
  or by a perturbation/noise large enough to cross it (local vs global stability). For PPR, a flash train is a
  repeated perturbation; whether it crosses the barrier depends on the "depth" of the resting well (PS vs NPS).
- **Characteristic time 1/|f'(x*)|** is the formal basis of critical slowing down: as a stable state loses
  stability, f'(x*) -> 0 and recovery from perturbations slows down. In EEG this motivates lag-1
  autocorrelation, variance and spectral reddening as early-warning indicators before a PPR or seizure — and
  links to our Avalanches axis (longer relaxation, larger/longer events near a critical point). Ex. 2.4.9
  shows that *at* the degenerate point decay is algebraic, not exponential: power-law-like relaxation can
  come from a single degenerate fixed point, not only from collective criticality (useful caution when
  interpreting long-range temporal correlations).
- **No oscillations in 1D**: an alpha rhythm or a 3-Hz spike–wave cannot be produced by a single
  first-order variable; at least a 2D system (or a phase variable on a circle, Ch. 4) or a delay is needed.
  Neural-mass models therefore always have >= 2 variables per population.
- Euler vs RK4: relevant when we simulate neural-mass or Kuramoto models for null comparisons; stochastic
  versions (Euler–Maruyama) inherit Euler's low order — use small steps and check convergence.

## Careful about
- Local stability says nothing about how large a perturbation (e.g. a strong flash train) the state tolerates;
  the basin size matters for PPR susceptibility.
- Models such as the logistic equation are metaphors: fitting a 1D gradient model to EEG features gives
  intuition, not mechanism.
