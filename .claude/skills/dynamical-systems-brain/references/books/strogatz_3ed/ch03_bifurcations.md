# Ch. 3 — Bifurcations (pp. 51–107)

Bifurcations of fixed points in 1D. Notes in our own words.

## Sections covered
3.0 Introduction · 3.1 Saddle-Node Bifurcation · 3.2 Transcritical Bifurcation · 3.3 Laser Threshold ·
3.4 Pitchfork Bifurcation (super- and subcritical) · 3.5 Overdamped Bead on a Rotating Hoop (dimensional analysis,
singular limit) · 3.6 Imperfect Bifurcations and Catastrophes · 3.7 Insect Outbreak (spruce budworm) · Exercises.

## Key concepts
- **Bifurcation**: a qualitative change in the flow (fixed points created/destroyed or change stability) as a
  control parameter crosses a **bifurcation point**. In 1D, all interesting behavior is parameter dependence.
- **Saddle-node (fold, turning-point, "blue-sky")**: two fixed points (one stable, one unstable) approach,
  merge into a half-stable point, and annihilate. Basic mechanism for creating/destroying equilibria.
  Generic local form near (x*, rc): x' = a(r - rc) + b(x - x*)^2 with a = ∂f/∂r, b = ½∂²f/∂x² (nonzero).
  Conditions: f = 0 and ∂f/∂x = 0 (tangency). Trick: find fixed points as intersections of two simple graphs
  and impose equal values + equal slopes.
- **Transcritical**: a fixed point that exists for all r exchanges stability with another one passing through it
  ("exchange of stabilities"). Normal form x' = rx - x^2. Example: **laser threshold** (Haken): n' = (GN0 - k)n
  - αG n^2; above pump threshold N0 = k/G, incoherent "lamp" -> coherent laser, a self-organized onset of
  coherence through cooperation of many emitters.
- **Supercritical pitchfork** (symmetric systems, x -> -x): x' = rx - x^3. Origin stable for r<0; at r=0 decay is
  algebraic — **critical slowing down** is named explicitly here; for r>0 two symmetric stable branches
  ±√r (symmetry breaking). Potential V = -rx²/2 + x⁴/4 flattens (quartic) at r=0. Example 3.4.1:
  x' = -x + β tanh x (mean-field magnets and **neural networks**) pitchforks at β = 1.
- **Subcritical pitchfork**: x' = rx + x^3 (cubic destabilizing; blow-up), regularized as x' = rx + x^3 - x^5.
  Unstable branches bend back and become stable at a saddle-node at r_s < 0. Consequences:
  (1) **bistability** for r_s < r < 0 (origin locally, not globally stable);
  (2) **jumps and hysteresis**: increase r past 0 -> jump to large amplitude; decrease r -> stays on large
  branch until r_s;
  (3) the turning point r_s is a saddle-node.
- Terminology: supercritical = forward, soft, safe ~ **second-order (continuous) phase transition**;
  subcritical = backward, hard, dangerous ~ **first-order (discontinuous) transition**.
- **Dimensional analysis / scaling**: nondimensionalize to reduce parameters to dimensionless groups and give
  meaning to "small". Bead on hoop: εφ'' = -φ' - sin φ + γ sin φ cos φ, γ = rω²/g (pitchfork at γ=1),
  ε = m²g/(b²r).
- **Singular limit / fast-slow**: as ε -> 0 the highest derivative drops out; trajectories first jump rapidly
  (O(ε) time) onto the slow curve φ' = f(φ) and then drift slowly along it (boundary layer in time). First
  appearance of **time-scale separation**, developed in 7.5 (relaxation oscillations).
- **Imperfect bifurcation**: x' = h + rx - x^3; imperfection h breaks symmetry. Saddle-nodes at
  h = ±hc(r), hc = (2r/3)√(r/3); curves meet at a **cusp point** (codimension-2). **Stability diagram** in the
  (r, h) plane; bifurcation diagrams x* vs r (pitchfork splits into a smoothly varying branch + disconnected
  branch) and x* vs h (S-shaped, hysteresis loop). **Cusp catastrophe** surface: the state can fall off the edge
  of the fold and jump discontinuously.
- **Insect outbreak** (Ludwig et al. 1978): dimensionless x' = rx(1 - x/k) - x²/(1+x²). Fast budworm dynamics,
  slow forest parameters (time-scale separation). Three positive fixed points a (refuge, stable), b (threshold,
  unstable), c (outbreak, stable). Outbreak occurs either if x0 > b (perturbation across threshold) or when the
  slow drift of r makes a vanish in a saddle-node. **Hysteresis**: restoring parameters does not restore the
  refuge level. Bifurcation curves parametrically r = 2x³/(1+x²)², k = 2x³/(x²-1), x>1; cusp-shaped bistable
  region.

## Key equations (normal forms)
- Saddle-node: x' = r ± x²
- Transcritical: x' = rx - x²
- Supercritical pitchfork: x' = rx - x³
- Subcritical pitchfork: x' = rx + x³ (- x⁵)
- Imperfect pitchfork / cusp: x' = h + rx - x³, hc(r) = (2r/3)√(r/3)

## Exercises worth noting
- **3.1.6 Climate model with ice-albedo feedback** (3rd ed.): bistability, saddle-node tipping, hysteresis —
  a template for "tipping point" reasoning.
- 3.4.14–3.4.15 subcritical pitchfork x' = rx + x³ - x⁵ in detail; 3.5.8 nondimensionalizing it.
- 3.6.7 mean-field Ising magnet (m' ∝ -m + tanh(βm + h)): analogous to Hopfield-type rate neurons.
- **3.7.7 Hysteretic activation** (positive feedback + basal rate: a slow pulse leaves the system switched on)
  and **3.7.8 Irreversible response to a transient stimulus** — the 1D logic of a stimulus that flips a bistable
  system and the state that persists after the stimulus ends (cf. self-sustained PPR outlasting the flash train).
- 3.7.3–3.7.4 fishery (harvesting saddle-node), 3.7.5 biochemical switch, 3.7.6 Kermack–McKendrick epidemic.

## Relevance to brain/EEG
- **Seizure/PPR onset taxonomy starts here.** In the Jirsa et al. "dynamotype" view, onsets and offsets are
  classified by bifurcation type: a **saddle-node onset** (resting fixed point collides with an unstable one and
  vanishes, the system jumps to an oscillatory/ictal attractor) gives an abrupt onset with a DC shift and no
  amplitude build-up; a **supercritical** transition gives gradual amplitude growth (√r scaling); a
  **subcritical** one gives an abrupt jump with **hysteresis** (the paroxysm persists after the drive is
  reduced). Ch. 3 supplies the fixed-point versions; Ch. 8 gives the oscillation versions (Hopf, SNIC,
  homoclinic).
- **PPR as a transition under drive**: IPS can push the system (a) across a threshold within a bistable
  region (like x0 > b: noise/perturbation-induced, no parameter change) or (b) through a bifurcation by
  changing an effective parameter (excitability, gain). These two routes predict different precursors: route (b)
  shows critical slowing down (rising variance/autocorrelation) before onset; route (a) need not. This is the
  core of the debate on early-warning signals in epilepsy.
- **Hysteresis / irreversibility**: a PPR that outlasts the flash train (self-sustained PPR, Waltz type 4,
  generalized) is the signature of bistability with hysteresis (subcritical or saddle-node structure); a PPR
  that stops when the flashes stop suggests a driven response near (but not across) a bifurcation.
- **Cusp/imperfection**: real cortex never has perfect symmetry; with an imperfection the "sharp" transition
  becomes smooth on one branch and catastrophic on another. Two control parameters (e.g. flash frequency and
  intrinsic excitability) define a stability diagram; PS vs NPS can be pictured as different positions in such
  a diagram (PS closer to the fold curve).
- **Critical slowing down and phase transitions**: supercritical pitchfork ~ continuous phase transition, the
  setting in which avalanche power laws and diverging relaxation times appear (Axis 2, Avalanches). The
  laser threshold is the prototype of noise-driven independent units becoming coherent — the same logic as
  the Kuramoto transition (Ch. 13) and our Synchrony axis.
- **Fast–slow separation** (3.5, 3.7): seizure models (Epileptor) use a slow permittivity variable drifting
  the fast subsystem through saddle-node/homoclinic bifurcations — exactly the budworm logic (slow forest
  growth triggers an outbreak). Slow drift of excitability across the IPS session could play the same role.
- **Mean-field tanh model** (Ex. 3.4.1, 3.6.7): the Wilson–Cowan/Hopfield-type sigmoid gain; increasing gain
  β past 1 yields a pitchfork to self-sustained activity — a minimal "gain-control" account of hyperexcitability.

## Careful about
- Normal forms are local: they describe behavior only near the bifurcation point; far from it, global
  structure (other attractors) matters.
- Bifurcation diagrams assume quasi-static parameter changes. With fast ramps or noise the observed jump point
  is shifted (delayed bifurcation, noise-induced early jumps) — relevant when interpreting PPR thresholds vs
  flash frequency step order (ascending vs descending IPS protocols can reveal hysteresis).
- Absence of critical slowing down does not rule out a transition (noise-induced jump in a bistable regime).
