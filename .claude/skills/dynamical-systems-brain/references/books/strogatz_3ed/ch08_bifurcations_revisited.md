# Ch. 8 — Bifurcations Revisited (pp. 267–332)

Bifurcations in 2D: zero-eigenvalue bifurcations, Hopf (super/sub/degenerate), global bifurcations of cycles
(fold of cycles, SNIC/infinite-period, homoclinic) with scaling laws, hysteresis, coupled oscillators on the
torus, Poincaré maps and Floquet multipliers. **The most important chapter for seizure/PPR onset and offset
classification.** Notes in our own words.

## Sections covered
8.0 Introduction · 8.1 Saddle-Node, Transcritical, and Pitchfork Bifurcations · 8.2 Hopf Bifurcations ·
8.3 Oscillating Chemical Reactions (BZ history; ClO2–I2–MA model) · 8.4 Global Bifurcations of Cycles ·
8.5 Hysteresis in the Driven Pendulum and Josephson Junction · 8.6 Coupled Oscillators and Quasiperiodicity ·
8.7 Poincaré Maps · Exercises.

## Key concepts
- **Bifurcation (general definition)**: change in the topology of the phase portrait (number/stability of fixed
  points, closed orbits, saddle connections).
- **Zero-eigenvalue bifurcations in 2D** (saddle-node, transcritical, pitchfork): essentially 1D events along a
  line (center manifold) with simple attraction/repulsion transverse to it; fixed points slide along the
  saddle's unstable manifold "like beads on a string". Happen when Δ = 0. Saddle-node in 2D: nullclines become
  tangent; after annihilation a **ghost/bottleneck** delays trajectories, dwell time ∝ (μ - μc)^(-1/2).
  Example: Griffith genetic toggle x' = -ax + y, y' = x²/(1+x²) - by: bistable switch for a < ac = 1/(2b);
  the saddle's stable manifold is the **threshold**. Example 8.1.3: pitchfork at μc = -2 found from τ, Δ and
  series expansion; super vs subcritical decided by where the new fixed points exist.
- **Hopf bifurcation**: a complex pair λ = μ ± iω crosses the imaginary axis (no collision of fixed points;
  new to 2D). Prototype r' = μr - r³, θ' = ω + br² (b gives amplitude-dependent frequency).
  - **Supercritical**: stable spiral -> unstable spiral + small stable limit cycle. Rules of thumb:
    **amplitude ∝ √(μ - μc)**, **frequency ≈ Im λ at μc** (period 2π/Im λ + O(μ - μc)). At μ = 0 decay is
    algebraic (linearization falsely predicts a center). Precursor: "ringing" — damped oscillations that decay
    ever more slowly.
  - **Subcritical**: r' = μr + r³ - r⁵. For μ < 0, stable fixed point + **unstable cycle** (the "noose") +
    large stable cycle (bistability). At μ = 0 the unstable cycle shrinks onto the fixed point; trajectories
    **jump to a distant attractor** (large cycle, infinity, or in ≥3D a chaotic attractor). **Hysteresis**:
    oscillation persists back to μ = -1/4 where the stable and unstable cycles annihilate (fold of cycles).
    Occurs in nerve cells (Rinzel & Ermentrout), flutter, fluid instabilities.
  - Telling them apart: numerically — does a small cycle appear and shrink back continuously when the
    parameter is reversed? Analytical criterion in Ex. 8.2.12.
  - **Degenerate Hopf**: system becomes conservative at the crossing (e.g. x'' + μx' + sin x = 0): a band of
    closed orbits, no limit cycles.
- **Chemical oscillators**: Belousov–Zhabotinsky story (rejected "supposedly discovered discovery"); waves in
  excitable media (rings, spirals, annihilation on collision, like neural/cardiac excitation; scroll waves and
  arrhythmias). Lengyel ClO2–I2–MA model x' = a - x - 4xy/(1+x²), y' = bx(1 - y/(1+x²)): fixed point
  (a/5, 1 + a²/25); trapping region + repeller -> limit cycle; **supercritical Hopf at bc = 3a/5 - 25/a**;
  period at onset T = 2π/√Δ.
- **Global bifurcations of cycles** (involve large regions of phase space, not detectable from a single
  fixed point's linearization):
  1. **Saddle-node (fold) of cycles**: a stable and an unstable cycle collide and vanish; cycle born with O(1)
     amplitude "out of the blue sky".
  2. **Infinite-period bifurcation = SNIC / SNIPER** (saddle-node on invariant circle): r' = r(1 - r²),
     θ' = μ - sin θ. A saddle-node of fixed points occurs *on* the limit cycle: amplitude stays O(1), **period
     diverges as (μ - μc)^(-1/2)**. The invariant loop persists (cycle, or saddle's unstable manifold joining
     node).
  3. **Homoclinic (saddle-loop) bifurcation**: the cycle grows and touches a saddle, becoming a homoclinic
     orbit; amplitude O(1), **period diverges logarithmically ~ ln(1/(μ - μc))**. Example x' = y,
     y' = μy + x - x² + xy at μc ≈ -0.8645. Controlled by the saddle's unstable manifold. In ≥3D it often leaves
     chaos behind (Shilnikov).
- **Table 8.4.1 (scaling laws near bifurcations of cycles, μ = distance)**:

  | bifurcation | amplitude of stable cycle | period |
  |---|---|---|
  | supercritical Hopf | O(μ^½) | O(1) |
  | saddle-node of cycles | O(1) | O(1) |
  | infinite-period (SNIC) | O(1) | O(μ^-½) |
  | homoclinic | O(1) | O(ln μ) |

  Use: measure how amplitude and period scale as an oscillation starts/stops to infer the bifurcation and
  eliminate candidate models. Exceptions only with symmetry/degeneracy (van der Pol at ε = 0 is a degenerate
  Hopf: rescaling u = √ε x restores √ scaling).
- **Driven pendulum / Josephson junction with inertia**: φ'' + αφ' + sin φ = I on the cylinder. I > 1: unique
  stable rotation (proved with a **Poincaré map** P(y) on a strip + intermediate value theorem + energy
  argument ∫y dφ = 2πI/α for uniqueness). For small damping, **bistability** between rest (sink) and rotation
  for Ic < I < 1; rotation dies in a **homoclinic bifurcation** at I = Ic (≈ 4α/π for small α, Melnikov);
  for large damping, it dies by an infinite-period bifurcation; fixed points born at I = 1 by saddle-node.
  **Hysteretic I–V curve**: jump up at I = 1 (saddle-node), return to zero at Ic with frequency ~ 1/ln(I - Ic)
  (looks like a jump because of infinite derivatives).
- **Flows on the torus**: θ1' = ω1 + K1 sin(θ2 - θ1), θ2' = ω2 + K2 sin(θ1 - θ2) (circadian vs sleep–wake).
  Uncoupled: rational ω1/ω2 = p/q -> closed orbits (p:q **torus knots**); irrational -> **quasiperiodic**,
  dense orbits never closing (a new long-term behavior). Coupled: φ' = ω1 - ω2 - (K1 + K2) sin φ ->
  **phase locking iff |ω1 - ω2| <= K1 + K2**, locked at the **compromise frequency ω* = (K1ω2 + K2ω1)/(K1+K2)**,
  frequency shifts Δω1/Δω2 = K1/K2. Locking is lost through a **saddle-node bifurcation of cycles** ->
  drift/quasiperiodicity.
- **Poincaré maps**: surface of section S (transverse, (n-1)-D); x_{k+1} = P(x_k). Fixed point of P = closed
  orbit. Cobweb diagrams. Forced RC circuit (strobing once per drive period): P linear with slope e^{-2π/ω} ->
  unique globally stable forced response. **Floquet (characteristic) multipliers** = eigenvalues of DP(x*):
  orbit linearly stable iff all |λj| < 1; |λ| = 1 marks bifurcations of periodic orbits. Josephson array /
  globally coupled identical oscillators (φi' = Ω + a sin φi + (1/N)Σ sin φj): **in-phase state is neutrally
  stable (all multipliers = 1)** — a surprising degeneracy of mean-field coupled identical oscillators
  (Watanabe–Strogatz; Ex. 8.7.12).

## Key equations
- Super Hopf normal form: r' = μr - r³, θ' = ω + br²; sub: r' = μr + r³ - r⁵.
- SNIC prototype: r' = r(1 - r²), θ' = μ - sin θ; T ∝ (μ - 1)^(-1/2).
- Locking on torus: |ω1 - ω2| <= K1 + K2; ω* = (K1ω2 + K2ω1)/(K1 + K2).
- Floquet: v_{k} = Σ v_j λ_j^k e_j; stable iff |λ_j| < 1.

## Exercises worth noting (neuro-relevant)
- **8.1.14 Binocular rivalry** (Ermentrout): two mutually inhibiting rate populations
  x1' = -x1 + F(I - b x2), x2' = -x2 + F(I - b x1), F sigmoid; symmetric state loses stability by a pitchfork
  at large b (winner-take-all).
- **8.2.17 Binocular rivalry revisited**: adding slow adaptation y (time scale T, strength g) gives a 4D system
  whose symmetric state undergoes a Hopf bifurcation -> rhythmic alternation (slow–fast competition +
  adaptation; generic template for switching between cortical states).
- **8.6.1 Oscillator death** (Ermentrout & Kopell 1990, neural oscillators): coupling can stop oscillations.
- **8.6.9 Japanese tree frogs**: antiphase locking of 2 callers; 3 frogs show frustrated patterns (2+1 or
  splay) — phase-difference dynamics with general coupling function H.
- 8.4.9 resonance curves of a driven Duffing oscillator: **cusp catastrophe and hysteresis in the amplitude
  response to forcing frequency**; 8.4.4 second-order phase-locked loop; 8.4.12 homoclinic period scaling;
  8.4.13 global bifurcation in Selkov model (3rd-ed. amendment).
- 8.5.3–8.5.5 periodically forced logistic/harvesting/pendulum; 8.6.5–8.6.7 Lissajous figures and
  quasiperiodicity; 8.7.3–8.7.5 overdamped systems forced by square waves (Poincaré maps of periodically driven
  systems — the natural tool for flash trains); 8.7.12 globally coupled oscillators.
- 8.1.15 power of true believers (opinion tipping), 8.2.8 predator–prey Hopf, 8.3.1 Brusselator.

## Relevance to brain/EEG
- **Onset/offset bifurcations of paroxysms (dynamotypes; Jirsa et al. 2014, Saggio et al. 2020)**. Table 8.4.1
  is the operational tool. Classify PPR/seizure onset and offset from EEG by how amplitude and inter-spike
  interval (ISI) scale near the transition:
  - **Onset**: supercritical Hopf -> amplitude grows as √, frequency constant (small-amplitude sinusoid
    emerging); subcritical Hopf -> sudden large-amplitude onset with a preceding "noose" (bistable, hysteresis);
    SNIC -> full amplitude at once, frequency starting near zero (long ISI shortening); saddle-node of fixed
    point (DC shift) -> abrupt onset with baseline shift.
  - **Offset**: SNIC -> ISI increasing as square-root law (frequency slowing to zero, constant amplitude);
    homoclinic -> ISI increasing logarithmically (frequency slowing, constant amplitude); supercritical Hopf ->
    amplitude decreasing to zero at constant frequency; fold of cycles -> abrupt stop at finite amplitude and
    frequency. Empirically, generalized seizures often end with frequency slowing (SNIC or homoclinic).
  - Practical caveat: on scalp EEG with ~19 channels rebuilt from 5 ICA components, ISI series are short and
    noisy; distinguishing √ from log scaling requires many cycles near the transition and careful spike
    detection; filters can distort amplitude scaling.
- **PPR as a transition under periodic forcing**: IPS converts the cortical oscillator into a forced system on
  a torus/cylinder. Within the flash-frequency range where |Ω - ω| <= K the response phase-locks (photic
  driving); outside, quasiperiodic beating. A PPR may correspond to (a) a subcritical Hopf or fold-of-cycles
  jump of the driven system to a large-amplitude cycle (abrupt, hysteretic, may outlast stimulation),
  (b) a resonance-curve fold (Ex. 8.4.9): driven nonlinear oscillators show **multivalued amplitude response
  vs drive frequency with jumps and hysteresis** — exactly a frequency-specific "photoparoxysmal range" with
  different upper/lower thresholds depending on whether flash frequency is increased or decreased
  (testable with ascending vs descending IPS protocols).
- **Hysteresis and bistability (8.2, 8.5)**: coexisting rest and oscillation explain self-sustained PPR and
  why a brief perturbation can start or stop a seizure (pulse termination in bistable models). The unstable
  cycle (noose) is the threshold; its size shrinks as the system approaches the subcritical Hopf — a basis for
  "excitability" probes via stimulation.
- **Critical slowing down near Hopf**: decay of perturbations becomes algebraic at μc (ringing persists);
  in EEG this predicts narrowing and growth of the spectral peak, increasing autocorrelation at the peak
  frequency, and longer-lasting evoked oscillations ("ringing" of the flash response, SSVEP afterglow) as the
  PPR threshold approaches. Absent for saddle-node/SNIC onsets in the oscillation band (there the precursor is
  slowing of the slow variable / bottleneck dwell).
- **Synchrony axis**: the two-oscillator torus model gives the logic of PLV between channels: locking requires
  coupling >= detuning; locked frequency is a compromise weighted by coupling; loss of locking is a saddle-node
  of cycles with intermittent phase slips. Neutral stability of the in-phase state for identical mean-field
  oscillators (8.7) warns that global synchrony in simple Kuramoto-like models can be fragile/degenerate.
- **Quasiperiodicity vs chaos (Axis 4)**: a quasiperiodic EEG (two incommensurate rhythms, e.g. alpha + flash
  frequency) is not chaotic (zero largest Lyapunov exponent, two zero exponents) but has a broad-looking
  spectrum with combination tones; Lyapunov and complexity measures must not mistake it for chaos.
- **Poincaré/strobe maps for IPS**: sampling EEG once per flash (stroboscopic section) gives a discrete map
  whose fixed point = locked response, whose Floquet multipliers quantify how fast the response re-locks after
  a perturbation; |multiplier| approaching 1 would be a flash-locked early-warning sign of PPR.
- **Binocular rivalry exercises**: canonical mutual-inhibition + adaptation model; same structure is used for
  bistable perception and for switching between brain states (relevant for ayahuasca-induced perceptual
  alternations).

## Careful about
- Distinguishing sub- from supercritical requires reversing the parameter; in data, use ascending/descending
  stimulation sequences and look for different on/off thresholds.
- Scaling laws are asymptotic (μ small) and generic for 2D; noise smears them (e.g. noise-induced early
  transitions before a subcritical Hopf; stochastic switching in bistable regions) and higher dimensions add
  other bifurcations (period doubling, torus, Shilnikov chaos).
- Amplitude in EEG is affected by volume conduction and referencing; frequency/ISI scaling is more robust
  than amplitude scaling for classification.
