# Ch. 4 — Flows on the Circle (pp. 107–137)

Phase oscillators, saddle-node on the circle, entrainment. Notes in our own words.

## Sections covered
4.0 Introduction · 4.1 Examples and Definitions · 4.2 Uniform Oscillator · 4.3 Nonuniform Oscillator (period,
ghosts and bottlenecks) · 4.4 Overdamped Pendulum · 4.5 Fireflies (entrainment model) · 4.6 Superconducting
Josephson Junctions · Exercises.

## Key concepts
- **Vector field on the circle**: θ' = f(θ) with f 2π-periodic (θ' = θ is *not* one). The circle is 1D but
  allows return to the start: **simplest model of an oscillator**; periodic solutions become possible.
  Fixed points and periodic solutions can exist on the circle, but not at the same time.
- **Uniform oscillator** θ' = ω, period T = 2π/ω. A phase variable has no amplitude (amplitude needs 2D).
- **Beats**: two uncoupled oscillators, phase difference φ = θ1 - θ2 grows at ω1 - ω2;
  T_lap = 2π/(ω1 - ω2).
- **Nonuniform oscillator** θ' = ω - a sin θ (phase-locked loops, oscillating neurons, fireflies, sleep–wake,
  Josephson junctions, overdamped driven pendulum). For a < ω: jerky oscillation, slow near θ = π/2; at a = ω a
  half-stable point is born by a **saddle-node bifurcation on the circle**; for a > ω a stable and unstable fixed
  point (oscillation stops). Period for a < ω: **T = 2π / √(ω² - a²)**, diverging as (ac - a)^(-1/2).
- **Ghosts and bottlenecks**: just past a saddle-node, the vanished fixed points leave a "ghost"; the
  trajectory spends almost all its time crossing the bottleneck. Universal **square-root scaling law**:
  from x' = r + x², T_bottleneck ≈ π/√r. (Non-generic higher-order minima give other exponents, Ex. 4.3.10.)
- **Overdamped pendulum with torque**: θ' = γ - sin θ (γ = torque ratio); rotation for γ > 1, rest for γ < 1.
- **Fireflies / entrainment (Ermentrout & Rinzel 1984)**: firefly phase θ' = ω + A sin(Θ - θ), stimulus
  Θ' = Ω. Phase difference φ = Θ - θ obeys φ' = Ω - ω - A sin φ; dimensionless φ' = μ - sin φ,
  μ = (Ω - ω)/A.
  - |μ| < 1: **phase locking** (constant lag, sin φ* = (Ω - ω)/A; φ* > 0 when the drive is faster: firefly lags).
  - |μ| = 1: saddle-node; |μ| > 1: **phase drift / phase walkthrough** with nonuniform slips (slow struggling,
    then fast 2π slip). Drift period T_drift = 2π / √((Ω - ω)² - A²).
  - **Range of entrainment**: ω - A <= Ω <= ω + A (symmetric about the natural frequency; width set by the
    resetting strength A). Hanson's experiments: fireflies entrain only near their natural period (~0.9 s);
    *Pteroptyx malaccae* also adapts ω toward Ω (Ermentrout 1991 model).
- **Josephson junction**: (ħC/2e)φ'' + (ħ/2eR)φ' + Ic sin φ = I, same as damped driven pendulum;
  dimensionless βφ'' + φ' + sin φ = I/Ic (β = McCumber parameter). Overdamped: zero voltage for I <= Ic, then
  ⟨V⟩ = Ic R √((I/Ic)² - 1). With inertia (β not small) the I–V curve is **hysteretic**: coexistence of a stable
  fixed point and a stable periodic orbit (anticipates 8.5).

## Key equations
- θ' = ω - a sin θ; T = 2π/√(ω² - a²); T ≈ (π√2/√ω)(ω - a)^(-1/2) near onset.
- Bottleneck: ∫ dx/(r + x²) = π/√r.
- Entrainment: φ' = Ω - ω - A sin φ; locking iff |Ω - ω| <= A; sin φ* = (Ω - ω)/A.

## Exercises worth noting
- **4.5.3 Excitable systems**: θ' = μ + sin θ with μ slightly < 1 is the simplest caricature of a neuron:
  unique globally attracting rest state + a threshold (the unstable fixed point); a supra-threshold kick
  produces a full 2π excursion (a "spike", V = cos θ) of stereotyped size, independent of stimulus size.
  This is essentially the **theta neuron** (Ermentrout–Kopell) / SNIC excitability.
- 4.5.1–4.5.2 firefly model with triangle-wave or general response function (phase response curve idea).
- 4.2.2 beats from linear superposition (sin 8t + sin 9t) — contrast with nonlinear locking.
- 4.3.9–4.3.10 scaling laws near saddle-node; 4.6.3 washboard potential; 4.6.4–4.6.6 arrays of junctions
  (collective phase dynamics; precursors of Kuramoto/Ch. 13).

## Relevance to brain/EEG
- **Entrainment by IPS**: the firefly model *is* the minimal model for photic driving. A cortical rhythm of
  natural frequency ω (e.g. alpha ~10 Hz) forced by flashes at Ω locks if |Ω - ω| <= A (A = coupling/
  resetting strength of the visual drive onto the oscillator). Predictions usable on our data:
  (i) photic driving / SSVEP phase locking (PLV to the flash train) should be strongest for flash
  frequencies near the subject's intrinsic frequency and fall off outside a range of width ~2A;
  (ii) within locking, the phase lag varies systematically with Ω - ω (sin φ* law);
  (iii) just outside the range, phase slips are nonuniform (long locked epochs interrupted by quick slips) —
  visible as intermittent PLV drops. A larger effective A in PS patients (stronger cortical response to light)
  would widen the entrainment range — a dynamical reading of photosensitivity. Harmonics/subharmonics need
  the n:m generalization (Arnold tongues, 8.6).
- **Saddle-node on invariant circle (SNIC) and excitability**: θ' = μ + sin θ is the canonical Type-I
  excitable neuron; at the population level, the same normal form describes a SNIC onset of oscillations with
  **arbitrarily low frequency at onset** (period ∝ (μc - μ)^(-1/2)) and finite amplitude. In the seizure
  dynamotype taxonomy, SNIC onsets/offsets show frequency slowing (offset: inter-spike intervals growing as
  a square-root law before seizure termination). This square-root slowing is a testable signature at PPR
  offset/onset.
- **Ghosts**: near-threshold PS cortex may linger in a bottleneck — long dwell near a "ghost" of a lost resting
  state. Long, variable latencies of PPR onset after flash-train start can be read as bottleneck passage
  (T ~ 1/√(distance to bifurcation)).
- **Phase description**: our Synchrony axis (Kuramoto order parameter, PLV) implicitly treats channels/
  components as phase oscillators θ_i; this chapter justifies the phase reduction for strongly attracting
  oscillations and shows that beats (uncoupled) vs locking (coupled) are distinguishable by the phase-difference
  dynamics, not by power.
- **Hysteresis in the junction (inertia)**: coexistence of rest and oscillation -> bistable onset/offset with
  different thresholds; relevant to PPR that persists below the provoking frequency.

## Careful about
- Phase models assume the amplitude is slaved (strongly attracting limit cycle). EEG alpha has large amplitude
  fluctuations; phase extracted by Hilbert transform from broadband or low-amplitude segments is unreliable.
- PLV to the stimulus can arise from evoked responses superimposed on ongoing activity (no true oscillator
  entrainment) — the firefly model distinguishes these: true entrainment requires an autonomous oscillator,
  frequency pulling and a finite locking range; a linear evoked response has no locking range and no slips.
