# Strogatz — *Nonlinear Dynamics and Chaos*, 3rd ed. (CRC Press 2024) — Summary

The chapter notes are the chNN_*.md files in this folder, written in our own words for the
dynamical-systems and epilepsy-dynamics experts. This file gives a map of the book, the key
concepts with chapter pointers, and how the book grounds the four axes and the PPR.

## New in the 3rd edition
- **A new Chapter 13, Kuramoto Model.**
  - Covers the order parameter, mean-field coupling, the self-consistency argument and Kc = 2/(πg(0)).
  - Adds about 40 research-level exercises: networks, twisted states, finite N, Ott–Antonsen.
  - It is the most relevant chapter for the Synchrony axis.
- **Other changes:**
  - New climate/tipping exercises in Ch. 2–3.
  - An updated SIR treatment and amendments to the Selkov model.
  - About 50 new references.
  - Otherwise the text is largely the same as the 2nd edition (2015).

## Map of the book
| Part | Ch. | File | Core content |
|---|---|---|---|
| — | 1 | ch01_overview.md | Dynamics overview; 3rd-edition changes |
| I. 1D flows | 2 | ch02_flows_on_the_line.md | Fixed points, linear stability, potentials |
| | 3 | ch03_bifurcations.md | Saddle-node, transcritical, pitchfork; hysteresis; imperfect bifurcation and cusp |
| | 4 | ch04_flows_on_the_circle.md | Nonuniform oscillator, SNIC, ghosts, entrainment, excitability |
| II. 2D flows | 5 | ch05_linear_systems.md | Trace–determinant classification |
| | 6 | ch06_phase_plane.md | Nullclines, Hartman–Grobman, basins, separatrices, index theory |
| | 7 | ch07_limit_cycles.md | Poincaré–Bendixson, Liénard, van der Pol relaxation, averaging |
| | 8 | ch08_bifurcations_revisited.md | Hopf (super/sub), global cycle bifurcations and scaling laws, tori, Poincaré maps |
| III. Chaos | 9 | ch09_lorenz_equations.md | Lorenz system, strange attractor, Liapunov exponent, transient and synchronized chaos |
| | 10 | ch10_one_dimensional_maps.md | Logistic map, period doubling, intermittency, Feigenbaum universality, renormalization |
| | 11 | ch11_fractals.md | Cantor set; box and correlation dimension; multifractals |
| | 12 | ch12_strange_attractors.md | Stretch and fold; Hénon, Rössler; delay embedding; forced double-well; fractal basins |
| | 13 | ch13_kuramoto_model.md | **New:** Kuramoto model, order parameter, Kc, first- vs. second-order onset |

## Most important concepts
1. Phase space and the vector field (Ch. 1–2, 6).
2. Fixed points and linear stability; the trace–determinant plane (Ch. 2, 5, 6).
3. Critical slowing down (Ch. 2–3, 10.6).
4. Saddle-node bifurcation (Ch. 3, 8.1).
5. Transcritical and pitchfork bifurcations (Ch. 3).
6. Subcritical bifurcations and hysteresis (Ch. 3.4–3.5, 8.2).
7. Imperfect bifurcation and the cusp (Ch. 3.6).
8. Fast–slow separation (Ch. 3.7, 7.5).
9. Ghosts and bottlenecks, with passage time ~ (μ − μc)^{-1/2} (Ch. 4.3, 8.4, 10.4).
10. Excitability (Ch. 4.3–4.5, 7.5).
11. Entrainment and locking range (Ch. 4.5, 8.6).
12. Hartman–Grobman and structural stability (Ch. 6.3).
13. Basins, separatrices, and stable/unstable manifolds (Ch. 6.4, 12.2, 12.5).
14. Homoclinic and heteroclinic orbits (Ch. 6.5–6.6, 8.4).
15. Limit cycles (Ch. 7).
16. Poincaré–Bendixson: no chaos in 2D (Ch. 7.3).
17. Relaxation oscillations (Ch. 7.5).
18. Averaging and two-timing (Ch. 7.6, 13.1.7).
19. Super- vs. subcritical Hopf (Ch. 8.2–8.3).
20. Global cycle bifurcations and their scaling laws (Table 8.4.1, the basis of dynamotypes).
21. Quasiperiodicity and phase locking on a torus (Ch. 8.6).
22. Poincaré maps, Floquet multipliers, and stroboscopic sections (Ch. 8.7, 12.5).
23. Dissipation and volume contraction (Ch. 9.2, 12.1).
24. Definitions of chaos and of a strange attractor (Ch. 9.3).
25. Liapunov exponent and prediction horizon (Ch. 9.3, 10.5).
26. Transient chaos, and hysteresis between chaos and equilibrium (Ch. 9.5, 12.5).
27. Synchronized chaos (Ch. 9.6).
28. Flip bifurcation, period-doubling cascade, Feigenbaum δ and α (Ch. 10).
29. Type I intermittency (Ch. 10.4).
30. Universality and renormalization, and their limits (Ch. 10.6–10.7).
31. Box and correlation dimension, scaling regions, multifractal f(α) (Ch. 11).
32. Stretching and folding (Ch. 12.1–12.3).
33. Delay embedding (Ch. 12.4).
34. Fractal basin boundaries (Ch. 12.5).
35. The Kuramoto order parameter and its finite-N floor of about 1/√N (Ch. 13.2).
36. Mean-field coupling, Kc = 2/(πg(0)), and r ~ (K − Kc)^{1/2} near onset (Ch. 13.3–13.5).
37. Partial vs. complete locking; continuous vs. first-order onset (Ch. 13.5).

## How this book grounds our analyses

### Power
- Band power is the squared amplitude of a limit cycle, or of a noise-driven damped oscillation.
- The type of bifurcation shows in how power and frequency change at onset:
  - **Supercritical Hopf:** amplitude grows as √μ at a fixed frequency (Ch. 8.2).
  - **Subcritical Hopf or fold of cycles:** amplitude jumps.
  - **SNIC or homoclinic:** onset starts at low frequency with large amplitude (Table 8.4.1).
- Relaxation and spike–wave waveforms spread power into harmonics (Ch. 7.5).
- Below threshold, a sharpening spectral peak can signal critical slowing down (Ch. 2–3).
- Under IPS, subharmonics suggest period doubling (Ch. 10), and harmonics suggest p:q locking (Ch. 8.6).

### Avalanches / criticality
The book does not treat avalanches or self-organized criticality. It still provides:
- Bifurcation points as critical points, with critical slowing down (Ch. 2–3).
- The Kuramoto transition as a true phase transition, with finite-N fluctuations (Ch. 13).
- Renormalization and universality, which the book limits to low-dimensional dissipative systems (Ch. 10.7).
- The need for real scaling regions before calling something fractal (Ch. 11).
- Intermittency as a deterministic source of bursty statistics, an alternative to criticality (Ch. 10.4).

Combine these with the criticality expert's null models.

### Synchrony
- Ch. 13 is the foundation:
  - r e^{iΨ} is the centroid of the phases on the unit circle.
  - With random phases the floor is r ~ 1/√N.
  - Coupling acts through the mean field with effective strength K·r.
  - The threshold Kc scales with the spread of natural frequencies.
  - Onset can be continuous or first-order.
- Ch. 4 and 8.6 give the two-oscillator picture: φ̇ = Δω − a sin φ, Arnold tongues, and phase slips with a √ bottleneck. PLV is high inside a tongue.
- Synchronized chaos (Ch. 9.6) means high synchrony does not imply periodic dynamics.
- Cautions:
  - Finite-N bias.
  - Phase reduction is valid only for weakly perturbed limit cycles (13.1.7).
  - Network topology matters.
  - For us, the effective N is at most 5 (19 channels rebuilt from 5 ICA components), so the floor is about 0.45. Volume conduction and the common flash drive also inflate r.

### Chaos / edge of chaos
- Chaos means aperiodic, deterministic, with a positive largest Liapunov exponent (Ch. 9.3).
  - Estimate λ from the slope before saturation.
  - The prediction horizon grows only logarithmically with precision.
- For maps, λ = ⟨ln|f′|⟩ (Ch. 10.5).
  - λ = 0 at period-doubling points, so λ ≈ 0 may mean "at a bifurcation".
  - Periodic windows make λ non-monotone in the parameter.
- Delay embedding (Ch. 12.4):
  - Choose τ at 1/10 to 1/2 of the dominant period.
  - Choose the embedding dimension where the correlation dimension saturates.
  - Sparse data limits the dimensions that can be resolved.
- The correlation dimension is valid only within a scaling region (Ch. 11.5).
- The book warns that claims of chaos in brain waves are often dubious (Kaplan & Glass).
  - So treat these indices as comparative irregularity measures, checked against surrogates.
  - In the book, "edge of chaos" means the periodic–chaotic boundary, which is narrower than its use in the criticality literature.
  - Transient chaos can make short epochs show positive exponents.

### PPR as a transition
- **Bifurcation-induced:** a saddle-node, subcritical Hopf or fold gives abrupt onset with hysteresis; a PPR that outlasts the stimulus means a self-sustained paroxysm (Ch. 3, 8).
- **Multistability:**
  - The flash pushes the state across a separatrix (Ch. 6, 8).
  - Near threshold, transient chaos and fractal basin boundaries make triggering unpredictable from trial to trial (Ch. 12.5).
- **Periodic forcing:**
  - Arnold tongues and phase slips (Ch. 4, 8.6).
  - In a stroboscopic Poincaré map: a fixed point means 1:1 locking, a flip means a subharmonic response, a closed curve means quasiperiodicity, and scatter means chaos.
  - The frequency dependence of the PPR matches tongue/resonance structure.
- **Synchronization transition:**
  - Flash locking raises r, and mean-field feedback can carry the population past Kc into self-sustained synchrony (Ch. 13).
  - Photosensitive patients may have a lower Kc or show bistability with a first-order jump.
- **Onset/offset classification (Ch. 8.4):**
  - √ growth at fixed frequency means a supercritical Hopf.
  - A sudden jump at fixed frequency means a subcritical Hopf or fold.
  - Frequency rising from near zero at onset means a SNIC; logarithmic slowing at offset means a homoclinic bifurcation.
- **Early-warning signals:** rising variance, autocorrelation and r-fluctuations are expected only for a gradual, bifurcation-driven approach (Ch. 2–3, 10.6). Noise-induced or basin-crossing transitions need not show them.
- **Excitability:** a PPR may be repeated all-or-none threshold responses rather than a switch to a self-sustained attractor (Ch. 4.5, 7.5). Persistence after the stimulus stops tells the two apart.

## Cautions
- The book's examples are low-dimensional and deterministic. Use it to decide which signatures and mechanisms to look for, not to claim that the EEG "is" a particular bifurcation.
- Pair every dynamical interpretation with surrogates or model comparison.
- Remember the book's own limits:
  - universality holds only for low-dimensional dissipative systems (Ch. 10);
  - much chaos-in-brain-waves research is dubious (Ch. 12.4);
  - the Kuramoto results assume idealized populations: infinite, all-to-all and symmetric (Ch. 13).

Read: all 13 chapters (figures via captions; exercises by title plus those relevant to neural/seizure
dynamics; answers, references and index not read).
