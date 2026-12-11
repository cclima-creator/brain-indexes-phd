# Ch. 13 — Kuramoto Model (pp. 497–538) — NEW in the 3rd edition

The book's new capstone chapter. A large population of phase oscillators with random natural frequencies
and all-to-all sine coupling; the order parameter; mean-field form; rotating frame; locked vs. drifting
oscillators; Kuramoto's self-consistency argument giving Kc = 2/(πg(0)); the Lorentzian closed form;
locking threshold; open questions; long, research-flavoured exercise set (networks, twisted states,
finite-N, Ott–Antonsen). Notes in our own words.

## Sections covered
13.0 Introduction · 13.1 Governing Equations · 13.2 Visualization and the Order Parameter · 13.3 Mean-Field
Coupling and Rotating Frame · 13.4 Steady State · 13.5 Self-Consistency (incl. Locking Threshold) ·
13.6 Remaining Questions (+ Parting Thoughts) · Exercises (13.1–13.6, about 40 problems).

## Key concepts
- **Motivation**: the book moves from 1D, 2D and 3D systems to a system with very many, even
  infinitely many, variables: collective behavior. Kuramoto (1975) proposed the model explicitly as an
  idealization of, among other things, "the billions of neurons underlying brain waves", fireflies
  and Josephson arrays. Frequency diversity (desynchronizing) competes with attractive coupling
  (synchronizing).
- **Model**: Θ̇_i = Ω_i + (K/N) Σ_j sin(Θ_j − Θ_i), for i = 1..N.
  - Ω_i is drawn from a density G that is unimodal, symmetric about µ, and has infinite tails.
  - K > 0 makes the coupling attractive: the leader is slowed and the laggard sped up (the "Speedy
    and Pokey joggers").
  - The 1/N factor keeps the coupling finite as N → ∞.
  - **All-to-all (complete graph, global) coupling** is chosen for simplicity. It is physically
    exact for some Josephson series arrays; chains, rings, grids and general networks come later
    (exercises).
- **Complex order parameter**: r e^{iΨ} = (1/N) Σ_j e^{iΘ_j}, the centroid of the phases on the unit
  circle.
  - r ∈ [0, 1] measures phase coherence and Ψ is the mean phase.
  - All in phase gives r = 1. Evenly spaced phases give r = 0. A uniform half-circle gives
    r = 2/π.
  - **Finite-N fluctuations**: in the incoherent regime r(t) fluctuates with typical size ~1/√N.
    It is the value expected for N random phases (exercise 13.2.5).
- **Simulations** (N = 1000, Gaussian frequencies with mean 5 and SD 1):
  - K = 1: coherence decays to r ≈ 0, plus finite-N noise.
  - K = 2.5: r grows and saturates at r∞.
  - Kuramoto boldly *assumed* that r tends to a constant (no chaos), and this proved right for the
    infinite-N model with symmetric unimodal G.
  - r∞(K) is zero up to **Kc**, then rises: a **phase transition** to synchrony, analogous to
    freezing.
- **Mean-field form**: Θ̇_i = Ω_i + K r sin(Ψ − Θ_i). Each oscillator couples only to the collective
  (r, Ψ), like clapping with the sound of the whole hall. The coupling is **effectively K·r**: the
  more coherent the population, the stronger the pull. This positive feedback underlies the
  transition.
- **Rotating frame**: θ_i = Θ_i − µt, ω_i = Ω_i − µ (the detuning). The model is invariant in form,
  and g(ω) = G(µ + ω) is even.
- **Steady state**: assume r constant and ψ ≡ 0. Then each oscillator obeys θ̇ = ω − Kr sin θ, which
  is exactly the nonuniform oscillator of Ch. 4.
  - **Locked**: |ω| ≤ Kr. The oscillator sits at a stable fixed point with sin θ* = ω/Kr. In the lab
    frame these oscillators move together at µ. They span the half-circle [−π/2, π/2]: faster ones
    lead, slower ones trail.
  - **Drifting**: |ω| > Kr. These oscillators whirl nonuniformly, slow near θ = π/2. They form a
    stationary density ρ(θ, ω) = C/|ω − Kr sin θ|, with C = √(ω² − K²r²)/(2π): dense where they are
    slow (the "traffic" picture).
  - Partial locking means the two types coexist.
- **Self-consistency**:
  - Require r = ⟨e^{iθ}⟩ = ⟨·⟩_lock + ⟨·⟩_drift.
  - By the symmetry of g and ρ, **drifters contribute zero**. Locked oscillators give
    r = Kr ∫_{−π/2}^{π/2} cos²θ g(Kr sin θ) dθ.
  - r = 0 (the **incoherent state**, uniform density 1/2π) always exists for any K. Its stability is
    a separate question.
  - The **coherent branch** satisfies 1 = K ∫ cos²θ g(Kr sin θ) dθ. Letting r → 0 gives
    **Kc = 2/(π g(0))**.
  - 1/g(0) is a width of the frequency distribution, so Kc is proportional to frequency diversity.
    It remains meaningful for heavy tails where the SD is infinite.
- **Lorentzian g** = γ/(π(ω² + γ²)): Kc = 2γ and **r∞ = √(1 − 2γ/K)**. Near Kc, r ~ (K − Kc)^{1/2}
  in general, for g with a quadratic maximum (exercise 13.5.3). This is a supercritical-pitchfork-like
  (continuous, second-order) onset.
- **Locking threshold** K_L: with infinite tails complete locking is impossible, because there are
  always drifters. With compact support there is a K_L at which every oscillator locks. Partial
  locking begins at Kc and becomes complete at K_L.
- **Uniform g** (exercise 13.5.8): r jumps discontinuously from 0 to π/4 at K = 4/π, and Kc = K_L. This
  is a **first-order (explosive) transition**, straight from incoherence to full locking. The shape
  of the frequency distribution decides whether onset is continuous or abrupt.
- **Remaining questions**:
  - Stability of these states: settled only decades later (Strogatz 2000; Mirollo–Strogatz 2007;
    Ott–Antonsen 2008/09; Chiba 2015; Engelbrecht–Mirollo 2020).
  - Finite-N and small-N behavior; other networks; amplitude variation; stochastic and quantum
    versions.
  - Real-world fits: Josephson arrays, metronomes, electrochemical oscillators, power grids.
  - Biological prompts: brain waves, fireflies, yeast glycolysis, applause.
  - A medical application is **deep brain stimulation for Parkinson's (Tass 1999, 2003)**.

## Key equations
- Θ̇_i = Ω_i + (K/N) Σ sin(Θ_j − Θ_i); r e^{iΨ} = (1/N) Σ e^{iΘ_j}.
- Mean-field: Θ̇_i = Ω_i + K r sin(Ψ − Θ_i). Steady state: θ̇ = ω − Kr sin θ.
- Drifter density ρ = √(ω² − K²r²) / (2π |ω − Kr sin θ|).
- Self-consistency: 1 = K ∫_{−π/2}^{π/2} cos²θ g(Kr sin θ) dθ; Kc = 2/(π g(0)).
- Lorentzian: Kc = 2γ, r∞ = √(1 − 2γ/K). Uniform on [−1, 1]: jump to r = π/4 at K = 4/π.
- Incoherent fluctuations r ~ 1/√N.

## Worked examples (selection)
- Why K > 0 is attractive; why 1/N; the all-to-all graph.
- r for in-phase, splay (N-gon) and half-circle configurations.
- Simulations at K = 1 vs. 2.5.
- Kc derivation and its interpretation; Lorentzian closed form.

## Exercises relevant to us (brief; the set is rich and research-oriented)
- **13.1.3–5 chain, ring and star networks**: coupling topology; star networks connect to hub-driven
  synchrony.
- **13.1.6 small N**.
- **13.1.7 deriving Kuramoto from van der Pol**: weakly nonlinear limit-cycle oscillators with weak
  coupling reduce, by averaging (Ch. 7), to phase models. This is the justification for using phase
  models of neural oscillators.
- **13.2.3 estimating Kc numerically for a Gaussian**; **13.2.4 finite-N fluctuations about r∞**;
  **13.2.5 E[r²] = 1/N for random phases**. This gives the **bias floor** for any order-parameter or
  PLV-type estimate.
- **13.3.3 homogeneous model**: identical oscillators always synchronize (gradient-like dynamics).
- **13.4.1–2 twisted states on rings**: phase-wave states Θ_i = Ωt + 2πiq/N, i.e. traveling-wave
  patterns. Several twists can coexist as stable states (multistability of spatial patterns).
- **13.4.3 chain of oscillators**: frequency-gradient chains, e.g. intestinal or CPG models. The
  locking condition depends on N².
- **13.4.4 / 13.5.10 random pinning**.
- **13.5.3 square-root growth of r**; **13.5.4 locked fraction**; **13.5.5–6 parametric equations
  for the coherent branch (Gaussian)**.
- **13.5.7–8 locking thresholds**, including the uniform-g first-order jump.
- **13.5.9 splay states**.
- **13.6.1–2 Kuramoto on networks**: adjacency matrix, gradient system with
  V = Σ[1 − cos(θ_i − θ_j)]; global synchronization on Erdős–Rényi graphs (Ling et al. 2019).
- **13.6.3–5 continuity equation, amplitude (Fourier) equations, and the Ott–Antonsen ansatz**
  ρ_n = α^n. These give an exact low-dimensional reduction to an ODE for the order parameter: the
  basis of modern next-generation neural-mass models (e.g. Montbrió–Pazó–Roxin derivations use the
  same ansatz).

## Relevance to brain/EEG
- **Synchrony axis — direct grounding.**
  - Our Kuramoto-type order parameter across channels or components is exactly r. The chapter makes
    its meaning precise: it is the centroid of phases on the circle, and r = 1 is perfect phase
    alignment.
  - PLV is the same construction applied across *time* for one pair: |⟨e^{iΔφ(t)}⟩_t|.
  - **Finite-sample bias**: with N random phases E[r²] = 1/N, so r ≈ 1/√N even with no coupling.
    With ~19 channels, which are moreover not independent because they were rebuilt from 5 ICA
    components, the floor is high. The effective N is at most about 5, so the floor is r ≈ 0.45,
    not 0.23. Use surrogates (phase-shuffled or time-shifted) and compare conditions with matched N.
  - **Volume conduction and common reference** inflate r at zero lag. The model's r has no notion of
    this; use lag-insensitive measures (wPLI, imaginary coherency) alongside.
- **Transitions in synchrony.** The model's core message is a **threshold phenomenon**: coherence
  stays ~0 until effective coupling exceeds Kc ∝ frequency spread, then rises.
  - The onset can be **continuous** (r ~ (K − Kc)^{1/2}, critical-like, with large fluctuations near
    Kc) or **abrupt/first-order** (uniform g; also "explosive synchronization" in modern work).
  - Bistability between incoherent and coherent states is possible with hysteresis. This is a
    candidate mechanism for sudden paroxysmal synchrony.
- **PPR as a synchronization transition under forcing**:
  - IPS adds a common periodic drive. In the forced Kuramoto model (a standard extension, not
    treated here), the drive locks oscillators whose detuning from the flash frequency is small
    (cf. Ch. 4 and 8: locking range ~ forcing strength).
  - A photosensitive brain could be modeled as having (i) a higher effective coupling K, (ii) a
    narrower frequency spread, i.e. larger g(0) and so lower Kc, or (iii) a resonance between the
    flash frequency and the intrinsic distribution. Each of these makes it easier for a drive to
    push the population past threshold into a self-sustaining coherent state.
  - The positive feedback of mean-field coupling (effective coupling = K·r) means stimulus-induced
    coherence can recruit further coherence. This is the core of the PPR as an "escape" from
    stimulus-locked to self-sustained synchrony.
  - Testable signatures in our data: r around Kc should fluctuate more (larger variance of r over
    time). Approach to a continuous transition should show a growing r variance in PS vs. NPS
    before the PPR; an abrupt first-order transition should show jumps and hysteresis instead.
- **Criticality link**: the Kuramoto transition is a genuine nonequilibrium phase transition with
  scaling near Kc. "Critical synchronization", i.e. operating near Kc, is one formal meaning of
  "edge of synchrony" in the avalanche/criticality literature. Fluctuations of r near Kc scale
  with N, so finite-size effects matter for any claim of criticality.
- **Ayahuasca**: psychedelic-induced desynchronization of alpha and broadband changes in coherence
  can be framed as reduced effective coupling or increased frequency dispersion, i.e. a shift of the
  population relative to Kc. This is a model-based interpretation, not a direct test.
- **Phase reduction justification** (13.1.7): using phases of EEG rhythms as state variables is
  justified only for weakly perturbed limit-cycle oscillators. Scalp EEG phases are phases of
  population-level band-limited signals, not of individual neurons. The Kuramoto r is then an index
  of *macroscopic phase alignment of sources*, not neuron-level synchrony.
- **Clinical precedent**: the chapter itself cites Kuramoto-based modeling of DBS (Tass). Desynchronizing
  stimulation, such as coordinated reset, is conceptually related to "anti-PPR" interventions in
  photosensitive epilepsy.
- **Networks**: real cortex is not all-to-all. The network exercises (13.6.1–2) and twisted states
  (traveling waves) show that topology changes which synchronized states exist and are stable.
  Scalp EEG traveling-wave patterns relate to twisted states.

## Cautions
- The classic results are for N → ∞, all-to-all coupling, sinusoidal coupling, and symmetric
  unimodal g with infinite tails. Changing any of these (finite N, networks, delays, noise,
  asymmetric or bimodal g, amplitude dynamics) changes the picture, sometimes qualitatively.
- The chapter proves only the *existence* of steady states; stability needs later theory (the book
  points to Ott–Antonsen and Strogatz–Mirollo).
- Mapping K, g(0) and Kc onto EEG quantities is metaphorical unless a model is fitted. Use the model
  to generate hypotheses about the *form* of transitions (continuous vs. abrupt, fluctuation
  scaling), not to quantify coupling from scalp r.
- High r in scalp EEG can arise from volume conduction, a common reference or common input (e.g. a
  flash-evoked response) rather than coupling between oscillators. A driven population and a
  coupled population can both show high r. Separating them needs evoked-response subtraction and
  analysis after the drive stops, e.g. self-sustained activity after flash cessation, which is
  clinically central to PPR grading.
