# Ch. 6 — Phase Plane (pp. 161–215)

2D nonlinear systems: fixed points, linearization, basins, conservative/reversible systems, index theory.
Notes in our own words.

## Sections covered
6.0 Introduction · 6.1 Phase Portraits (nullclines, numerical portraits) · 6.2 Existence, Uniqueness, and
Topological Consequences · 6.3 Fixed Points and Linearization (Jacobian; hyperbolicity; Hartman–Grobman;
structural stability) · 6.4 Rabbits versus Sheep (competition; basins; separatrices) · 6.5 Conservative
Systems (energy; nonlinear centers; homoclinic orbits) · 6.6 Reversible Systems (heteroclinic trajectories) ·
6.7 Pendulum (cylindrical phase space; damping) · 6.8 Index Theory · Exercises.

## Key concepts
- Phase portrait features: **fixed points**, **closed orbits** (periodic solutions), local flow structure,
  their stability. Numerics: vector RK4, direction fields.
- **Nullclines**: curves where x' = 0 (flow vertical) or y' = 0 (flow horizontal); intersections = fixed
  points; they partition the plane into regions of sign. (Ex. 6.1.7: a nullcline is not a stable manifold.)
- **Existence/uniqueness in n-D** if f is C¹. Corollary: **trajectories never cross**. In 2D this is a strong
  topological constraint: a closed orbit traps whatever starts inside; Poincaré–Bendixson (7.3) follows.
  (In 3D trajectories can weave around each other — room for chaos.)
- **Linearization**: Jacobian A = [∂f/∂x ∂f/∂y; ∂g/∂x ∂g/∂y] at x*. Saddles, nodes, spirals predicted by
  the linearization are correct for the nonlinear system; **borderline cases (centers, stars, degenerate nodes,
  non-isolated points) are fragile**. Example: x' = -y + ax(x²+y²), y' = x + ay(x²+y²) -> r' = ar³, θ' = 1:
  linear center but nonlinear stable spiral (a<0, very slow algebraic decay) or unstable spiral (a>0).
- **Hyperbolic fixed point**: all Re(λ) ≠ 0. **Hartman–Grobman theorem**: near a hyperbolic fixed point
  the flow is **topologically equivalent** (homeomorphic, orientation of time preserved) to its linearization.
  **Structural stability**: topology unchanged by arbitrarily small perturbations of the vector field (saddle:
  yes; center: no).
- Robust classes for stability: repellers/sources (both Re λ > 0), attractors/sinks (both < 0), saddles;
  marginal: centers (Re λ = 0), higher-order/non-isolated (a zero eigenvalue).
- **Competition (Lotka–Volterra)**: x' = x(3 - x - 2y), y' = y(2 - x - y): two stable nodes, one saddle;
  **competitive exclusion**. **Basin of attraction** = initial conditions converging to an attractor; the
  saddle's stable manifold is the **basin boundary**; its branches are **separatrices**.
- **Conservative systems**: E(x) constant on trajectories (and non-constant on open sets). No attracting fixed
  points possible. **Theorem 6.5.1**: an isolated local min (or max) of E is a **nonlinear center**.
  Double-well particle x'' = x - x³: saddle at 0, centers at ±1, **homoclinic orbits** (start and end at the
  same saddle; not periodic since they take infinite time). Energy surface picture.
- **Reversible systems**: invariant under t -> -t, y -> -y (more generally an involution R). Theorem 6.6.1:
  linear centers of reversible systems are nonlinear centers. **Heteroclinic trajectories / saddle
  connections** join different saddles; homoclinic/heteroclinic orbits are common in conservative/reversible
  systems and **rare (non-generic) otherwise**. Reversible need not be conservative (can have attracting
  nodes; Ex. 6.6.3, coupled Josephson junctions).
- **Pendulum** θ'' + sin θ = 0: center at 0 (librations), saddle at π (inverted), heteroclinic separatrices at
  E = 1, rotations for E > 1. Natural phase space is a **cylinder** (θ is an angle); heteroclinic orbits become
  homoclinic. **Damped**: θ'' + bθ' + sin θ = 0, dE/dt = -bθ'² <= 0: centers -> stable spirals; energy acts as a
  **Liapunov-like function**.
- **Index theory** (global, topological): index I_C = net rotations of the vector field around a closed curve C.
  Properties: invariant under deformation not crossing fixed points; 0 if no fixed points enclosed; unchanged by
  time reversal; **+1 for a closed orbit**. Index of a point: +1 for nodes, spirals, centers, stars, degenerate
  nodes; **-1 for saddles**. Theorem 6.8.1: I_C = sum of enclosed indices. **Theorem 6.8.2: any closed orbit
  encloses fixed points with total index +1** (so at least one fixed point; if only one, not a saddle). Used
  to rule out closed orbits (no fixed points -> no cycles).

## Key equations
- Jacobian linearization u' = A u.
- E = ½ m x'² + V(x); pendulum E = ½ v² - cos θ; damped dE/dτ = -b θ'².
- Index: I_C = [φ]_C / 2π, φ = atan(y'/x').

## Exercises worth noting
- **6.1.8 van der Pol oscillator** (first appearance; full treatment in Ch. 7).
- 6.1.14 series approximation of a saddle's stable manifold; 6.3.16 saddle switching & structural stability.
- 6.4.7 two-mode laser (competition of modes), 6.4.8 evolutionary dynamics, 6.4.11 opinion dynamics.
- **6.5.11 basins of the damped double-well oscillator** (intertwined spiral basins: sensitivity of final state
  to initial condition); 6.5.19 rabbits vs foxes; 6.5.20 rock–paper–scissors (heteroclinic cycle).
- 6.6.9 Josephson junction array; 6.7.2 pendulum with torque (anticipates 8.5).

## Relevance to brain/EEG
- **Basins and separatrices = the geometry of seizure susceptibility.** In bistable models of epilepsy
  (e.g. Lopes da Silva / Suffczynski; Kalitzin), interictal and ictal states are attractors whose basins are
  separated by a saddle's stable manifold. A flash (IPS) is a perturbation in state space: whether it starts a
  PPR depends on the distance to the separatrix *in the direction of the kick*. "Excitability" or "seizure
  susceptibility" can be operationalized as basin geometry — e.g. stimulation-based measures of recovery
  (Kalitzin's relative phase clustering index) assess how close the resting state is to the basin boundary.
  PS patients: resting attractor with a shallower/narrower basin.
- **Hyperbolicity and robustness**: generic resting states are hyperbolic and robust; transitions happen when
  an eigenvalue crosses Re λ = 0 (non-hyperbolic point = bifurcation, Ch. 8). Measures of "distance to
  instability" (largest real part of the Jacobian eigenvalues, estimated e.g. by fitted linear/AR models of
  EEG) are a direct application; our Avalanche/criticality axis is related (branching ratio ~ 1 is the
  discrete-time analog of Re λ -> 0).
- **Homoclinic orbits and seizure dynamics**: homoclinic connections to a saddle are non-generic but appear at
  global bifurcations (Ch. 8.4) — the **saddle-homoclinic offset** in seizure dynamotypes (inter-spike
  intervals grow logarithmically as the cycle approaches the saddle). This chapter introduces the object.
- **Energy/Liapunov functions**: damped systems with a decreasing energy cannot oscillate forever; sustained
  rhythms (alpha, spike–wave) need energy input (driven/dissipative balance) -> limit cycles (Ch. 7), not
  conservative centers. Conservative-like "families of orbits" are structurally unstable and not plausible
  as EEG models.
- **Phase space topology**: a phase difference lives on a circle, so the natural space of a phase oscillator
  with amplitude is a cylinder/torus; PLV and Kuramoto measures should use circular statistics.
- **Index theory**: any oscillation in a planar neural-mass model encloses a non-saddle fixed point — useful
  for sanity-checking reduced 2D models of the ictal oscillation.

## Careful about
- Linearization of reconstructed dynamics (e.g. from EEG via AR/VAR fits) gives correct stability only for
  hyperbolic states; near transitions (where we care most) the linear picture is least reliable.
- Basin boundaries can be fractal/intertwined (Ex. 6.5.11, Ch. 12 forced double well): small differences in
  initial state can decide whether a PPR is triggered — apparent randomness of PPR on a given train may be
  deterministic sensitivity, not only noise.
