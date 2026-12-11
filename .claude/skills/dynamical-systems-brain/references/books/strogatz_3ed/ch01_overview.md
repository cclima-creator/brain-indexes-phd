# Ch. 1 — Overview (pp. 1–12)

Strogatz, *Nonlinear Dynamics and Chaos*, 3rd ed. (CRC 2024). Notes in our own words.

## Sections covered
- 1.0 Chaos, Fractals, and Dynamics
- 1.1 Capsule History of Dynamics (Table 1.1.1)
- 1.2 The Importance of Being Nonlinear (ODE vs maps; phase space; nonautonomous systems)
- 1.3 A Dynamical View of the World (Fig. 1.3.1: dimension x linearity framework)
- No exercises in this chapter.

## Prefaces (what is new in the 3rd edition)
- **Main 3rd-edition addition: a brand-new Chapter 13 on the Kuramoto model** (governing equations, order
  parameter, mean-field coupling, steady state, self-consistency, open questions). The preface explicitly says
  the model was inspired by biological rhythms "like brain waves" and presents it as the bridge from
  low-dimensional dynamics to high-dimensional, networked, collective behavior.
- Other 3rd-ed. touches: new substantial exercises on conceptual **climate-change models** (tipping), an
  updated **SIR epidemic** treatment, amendments on the **Selkov glycolysis** model (8.3), every word re-checked,
  ~50 new references.
- 2nd edition (2014) had added ~20 exercises, including **neuroscience: binocular rivalry (Ex. 8.1.14, 8.2.17,
  by Ermentrout)**, Japanese tree-frog calling rhythms (8.6.9), opinion dynamics, systems biology (3.7.7–8).
- Pedagogical order: 1D flows -> bifurcations -> flows on the circle -> 2D linear -> phase plane -> limit cycles
  -> 2D bifurcations -> Lorenz/chaos -> 1D maps -> fractals -> strange attractors -> Kuramoto.

## Key concepts
- **Dynamics**: the study of systems that evolve in time (settle to equilibrium, repeat in cycles, or do
  something more complicated).
- Two classes of dynamical systems: **differential equations** (continuous time) and **iterated maps /
  difference equations** (discrete time). Maps are also tools for analyzing flows (Poincaré maps, Ch. 8, 9).
- General ODE system: x_i' = f_i(x_1..x_n), i=1..n. **Phase space** = space with coordinates x_1..x_n;
  n = **dimension** (order) of the system. A solution is a **trajectory** in phase space; phase space is filled
  with trajectories.
- Higher-order ODEs are turned into first-order systems by introducing derivatives as new variables
  (x1 = x, x2 = x').
- **Nonautonomous systems**: explicit time dependence (e.g. forcing F cos(Omega t)) is removed by adding a
  variable x3 = Omega t; an n-th order forced system is an (n+1)-dimensional autonomous one. Hence a forced
  linear oscillator counts as a 3D *nonlinear* system in Strogatz's language.
- **Linear vs nonlinear**: linear systems obey superposition — they can be decomposed into modes (Fourier,
  Laplace, normal modes) and recombined. Nonlinear ones cannot: parts interact, cooperate, compete.
- Framework (Fig. 1.3.1): columns n=1, n=2, n>=3, n>>1, continuum; rows linear/nonlinear. New phenomena appear
  as n increases in the nonlinear row: fixed points and bifurcations (n=1), nonlinear oscillations (n=2),
  chaos and fractals (n=3). Large + nonlinear = "the frontier" (turbulence, fibrillating heart, collective
  phenomena — and by extension the brain).
- History: Newton -> Poincaré (qualitative/geometric approach, first glimpse of chaos) -> nonlinear oscillators
  (van der Pol, Andronov...) -> KAM -> computer -> Lorenz 1963 (strange attractor) -> 1970s: Ruelle–Takens
  (turbulence via strange attractors), May (chaos in the logistic map), Feigenbaum (universality,
  renormalization), Mandelbrot (fractals), **Winfree (geometric dynamics of biological oscillators)** ->
  1990s–now: complex systems, networks, collective behavior.

## Key equations
- Damped oscillator m x'' + b x' + k x = 0 -> x1' = x2, x2' = -(b/m) x2 - (k/m) x1 (linear).
- Pendulum x'' + (g/L) sin x = 0 -> nonlinear 2D system.
- Forced oscillator rewritten as 3D autonomous system with x3' = Omega.

## Relevance to brain/EEG
- **Framing for the whole project**: the EEG is the observable of a large (n >> 1), nonlinear, noisy,
  spatially extended system — exactly the "frontier" corner. Our 4 axes are low-dimensional summaries of it;
  the book gives the vocabulary (fixed point, limit cycle, bifurcation, chaos, attractor dimension, Lyapunov
  exponent, synchronization order parameter) to interpret them.
- **IPS as a nonautonomous drive**: intermittent photic stimulation at flash frequency f adds a periodic
  forcing term; in Strogatz's convention the stimulated cortex is a forced system with one extra phase
  dimension (theta = 2 pi f t). This is why entrainment, phase locking and Arnold tongues (Ch. 4, 8.6) are the
  natural language for IPS responses, and why the PPR can be thought of as a transition of a *forced* system.
- **Linear vs nonlinear analyses**: spectral power (Axis 1) is a linear, superposition-based decomposition;
  it cannot by itself distinguish a noisy linear system from a nonlinear oscillator or chaos. Axes 3–4
  (phase synchrony, Lyapunov/complexity) and avalanche statistics probe nonlinear structure — but need
  surrogate tests (linear Gaussian nulls) to show it.
- Our signals are rebuilt from 5 ICA components: the effective observed dimension is at most 5 in the
  linear-mixing sense; the book's emphasis on "dimension of phase space" is a reminder that the measured
  embedding dimension is constrained by preprocessing, not only by brain dynamics.

## Careful about
- "Dimension" in Ch. 1 means number of state variables; later (Ch. 11) it means fractal dimension of an
  attractor. Keep the two meanings separate when discussing EEG dimensionality.
