# Ch. 7 — Limit Cycles (pp. 219–270)

Self-sustained oscillations: existence, non-existence, relaxation and weakly nonlinear oscillators.
Notes in our own words.

## Sections covered
7.0 Introduction · 7.1 Examples (circular limit cycle; van der Pol) · 7.2 Ruling Out Closed Orbits (gradient
systems, Liapunov functions, Dulac) · 7.3 Poincaré–Bendixson Theorem (trapping regions; glycolysis; no chaos in
the plane) · 7.4 Liénard Systems · 7.5 Relaxation Oscillations · 7.6 Weakly Nonlinear Oscillators (regular
perturbation failure, two-timing, averaged equations, Duffing) · Exercises.

## Key concepts
- **Limit cycle** = *isolated* closed trajectory; stable (attracting), unstable, or half-stable. Models
  **self-sustained oscillations** with a preferred period, waveform and amplitude set by the system, not by
  initial conditions (heartbeat, pacemaker neuron, circadian rhythms, chemical oscillators). Inherently
  nonlinear: linear closed orbits come in continuous families (amplitude set by initial condition).
- Example r' = r(1 - r²), θ' = 1: stable circular limit cycle, sinusoidal waveform.
- **van der Pol** x'' + μ(x² - 1)x' + x = 0: negative damping for |x| < 1, positive for |x| > 1 -> unique stable
  limit cycle for every μ > 0; non-sinusoidal for larger μ.
- **Ruling out closed orbits**:
  - **Gradient systems** x' = -∇V: no closed orbits (V would decrease around a loop). All 1D flows are gradient.
  - Energy arguments (e.g. x'' + x'³ + x = 0).
  - **Liapunov function** V: positive definite, V' < 0 off x* -> x* globally asymptotically stable, no closed
    orbits. No algorithm to find V; sums of squares sometimes work.
  - **Dulac's criterion**: if ∇·(g f) has one sign on a simply connected region R, no closed orbit lies in R
    (Green's theorem). Candidates g = 1, 1/(x^a y^b), e^{ax}.
  - Plus index theory (6.8).
- **Poincaré–Bendixson theorem**: if R is closed and bounded, contains no fixed points, and a trajectory stays
  in R forever, then R contains a closed orbit (the trajectory is or approaches one). Practical tool:
  **trapping region** (vector field points inward on the boundary); if the enclosed fixed point is a repeller,
  puncture it out. Example: **Selkov glycolysis** x' = -x + ay + x²y, y' = b - ay - x²y; fixed point
  (b, b/(a+b²)); unstable when τ > 0, boundary b² = ½(1 - 2a ± √(1 - 8a)); then a stable limit cycle (3rd ed.
  amends discussion of this model).
- **No chaos in the phase plane**: in 2D, bounded trajectories without fixed points must approach closed orbits;
  aperiodic, sensitive dynamics (strange attractors) require n >= 3 (autonomous) — or a 2D system plus
  periodic forcing.
- **Liénard's equation** x'' + f(x)x' + g(x) = 0; **Liénard's theorem** gives a unique stable limit cycle when g
  is odd and restoring, f even, and F(x) = ∫f has a single positive zero a, negative before, increasing to ∞ after
  (van der Pol: F = μ(x³/3 - x), a = √3).
- **Relaxation oscillations** (μ >> 1): Liénard variables x' = μ[y - F(x)], y' = -x/μ. Trajectories **jump
  quickly** (time O(1/μ)) horizontally to the cubic nullcline y = F(x), **crawl slowly** (time O(μ)) along a
  stable branch to its **knee**, then jump to the other branch. Period T ≈ μ(3 - 2 ln 2) (+ Cartwright's
  2αμ^{-1/3} correction, α ≈ 2.338, Airy root). Slow build-up of stress then sudden discharge: stick–slip,
  periodic nerve firing under constant current.
- **Weakly nonlinear oscillators** x'' + x + εh(x, x') = 0: regular perturbation produces **secular terms**
  (t sin t) and fails for t ~ 1/ε. **Two-timing**: fast time τ = t, slow time T = εt; remove resonant forcing
  at O(ε) to get slow equations for amplitude r(T) and phase φ(T).
- **Averaged (slow-time) equations**: r' = ⟨h sin θ⟩, rφ' = ⟨h cos θ⟩ (average over one cycle, h evaluated
  at x = r cos θ, x' = -r sin θ). Table of averages (⟨cos²⟩ = ½, ⟨cos⁴⟩ = 3/8, ⟨cos² sin²⟩ = 1/8).
  - van der Pol (small ε): r' = r/2 - r³/8 -> stable limit cycle of radius 2, ω = 1 + O(ε²);
    transient r(T) = 2(1 + 3e^{-T})^{-1/2}.
  - Duffing x'' + x + εx³ = 0: r' = 0, φ' = 3a²/8, **ω = 1 + (3/8)εa²**: amplitude-dependent frequency
    (hardening ε > 0, softening ε < 0 e.g. pendulum) — intrinsically nonlinear.
  - Validity: within O(ε) up to t ~ O(1/ε); for periodic solutions, for all t. Equivalent to the method of
    averaging.

## Key equations
- van der Pol: x'' + μ(x² - 1)x' + x = 0. Liénard form: x' = μ[y - F(x)], y' = -x/μ, F = x³/3 - x.
- Relaxation period: T ≈ μ(3 - 2 ln 2).
- Averaging: r' = ⟨h sin θ⟩, rφ' = ⟨h cos θ⟩.
- Duffing: ω ≈ 1 + 3εa²/8.

## Exercises worth noting
- 7.1.6 van der Pol tetrode circuit; 7.1.8 circular limit cycle.
- 7.3.9 series approximation for a closed orbit; 7.3.11 cycle graphs; **7.3.12 heteroclinic cycle in
  rock–paper–scissors** (winnerless competition — a model class used for sequential neural dynamics).
- **7.5.6 Biased van der Pol** x'' + μ(x² - 1)x' + x = a: stable limit cycle iff |a| < a_c; just beyond a_c the
  system is **excitable** (globally attracting fixed point, but a kick triggers a long excursion). Strogatz
  notes the link to the **FitzHugh–Nagumo** neuron model.
- 7.5.4 piecewise-linear nullclines; 7.5.7 Tyson cell-cycle model (relaxation oscillator).
- 7.6.17 child on a swing / 7.6.18 **Mathieu equation** (parametric resonance); 7.6.19 Poincaré–Lindstedt;
  7.6.25–7.6.26 method of averaging, periodically forced oscillator.

## Relevance to brain/EEG
- **Rhythms as limit cycles vs noisy damped spirals**: a stable limit cycle (self-sustained) vs a noise-driven
  stable spiral (Ch. 5) is a central modeling choice for alpha and for ictal rhythms. Ictal spike–wave
  discharges are commonly modeled as limit cycles (or relaxation-type cycles) of neural-mass models;
  interictal alpha is often better described as a noisy spiral near a Hopf point. Discriminating features:
  bimodal/plateau amplitude distribution, sustained high PLV with the oscillation's own past, amplitude
  independent of perturbation size.
- **Relaxation oscillations and spike–wave**: the jump–crawl structure (fast discharge, slow recovery along a
  slow manifold) is the template of the spike (fast) and wave (slow) of generalized spike–wave and of
  Epileptor-like fast–slow seizure models. Two time scales also imply strongly non-sinusoidal EEG waveforms:
  spectral power at harmonics (Axis 1) and phase–amplitude coupling are expected, not artifacts.
- **Excitability (biased vdP / FitzHugh–Nagumo)**: just outside the oscillatory regime, a strong enough
  perturbation produces one large stereotyped excursion — a single spike–wave complex or a "photoparoxysmal
  burst" elicited by a flash without sustained oscillation. As the bias approaches a_c the response becomes
  easier to elicit — a dynamical definition of hyperexcitability usable for the PS group. Repeated flashes on an
  excitable system can produce 1:1 or n:m locked spiking (links to Ch. 8.6 Arnold tongues).
- **Amplitude-dependent frequency (Duffing)**: in nonlinear oscillators frequency shifts with amplitude; EEG
  peak frequency changes with power (e.g. during PPR build-up, or under ayahuasca alpha suppression) may reflect
  this rather than independent mechanisms — a caveat when treating Power (Axis 1) and peak frequency as
  independent features.
- **Averaging/two-timing ≈ envelope dynamics**: Hilbert amplitude and phase of a narrow-band EEG signal are the
  empirical analogs of r(T) and φ(T). The averaged equation r' = r/2 - r³/8 is the Hopf normal form's radial
  part — the basis for "Stuart–Landau" whole-brain models and for analyzing amplitude envelopes (Synchrony and
  Power axes).
- **No chaos in 2D**: a 2D neural-mass model cannot produce chaos; a reported positive Lyapunov exponent (Axis 4)
  implies an effective dimension >= 3 or external forcing (IPS!) — a periodically forced 2D oscillator (3D
  autonomous) can be chaotic (Ch. 12 forced double well; quasi-periodic routes in 8.6).
- **Heteroclinic cycles** (rock–paper–scissors): metastable sequences of states (winnerless competition) —
  a dynamical model for switching between EEG microstates or between brain states under psychedelics.

## Careful about
- Waveform shape (sharp spikes) inflates power at harmonics and can bias phase-based synchrony estimators that
  assume narrow-band sinusoids.
- Perturbative (two-timing) results hold for weak nonlinearity; ictal discharges are strongly nonlinear
  (relaxation regime), where amplitude–phase decomposition is less meaningful.
