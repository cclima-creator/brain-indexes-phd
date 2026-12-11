# Dynamics and bifurcations in multistable 3-cell neural networks

- **Authors:** J. Collens, K. Pusuluri, A. Kelly, D. Knapper, T. Xing, S. Basodi, D. Alacam, A. Shilnikov
- **Year / journal:** 2020, *Chaos* (the Drive file is the accepted manuscript, dated 3 July 2020)
- **DOI:** 10.1063/5.0011374
- **Drive:** https://drive.google.com/file/d/1v7qFIlzOFJGprL1VM4nSx4O-iNdTlmSQ/view
- **Type:** model (computational, bifurcation analysis)
- **Read:** full (text extracted from the PDF; figures seen only through their captions; some symbols lost in extraction)

## Question
How do multistable rhythms (several coexisting phase-locked bursting patterns) arise, gain or lose stability and disappear in small, reciprocally inhibitory 3-cell circuits (central pattern generator motifs)? Are the mechanisms general, i.e. do low-dimensional "spike-less" burster models reproduce what is known from detailed Hodgkin-Huxley-type models?

## Data and methods
- No experimental data. Each cell is a generalized FitzHugh-Nagumo (gFN) relaxation oscillator: dV/dt = V - V^3 - h + Iapp + sum of synaptic currents; dh/dt = eps [1/(1 + e^{-k(V - V0)}) - h], with k = 10, eps = 0.3 (0.05 also used), synaptic threshold Vth = 0.
- Synapses: fast threshold modulation (FTM) inhibition, G_ji = g_ji (Vrev - V_i) / (1 + e^{-100(V_j - Vth)}), Vrev = -1.5, default weak g = 0.001.
- Reduction: phase lags A12 and A13 measured from burst-onset times (normalized by the period of cell 1, mod 1). Their successive values form a 2D Poincare return map on a torus. Fixed points (FPs) of the map are phase-locked rhythms; invariant circles (ICs) are phase-slipping rhythms.
- 50 x 50 grid of initial phase lags, integrated in parallel on a GPU (RK4, CUDA), toolbox "Motiftoolbox". Forward and backward iterates reveal stable and unstable FPs and ICs. Biparametric sweeps (e.g. Iapp vs g) give bifurcation diagrams.
- Two burst-generating mechanisms are compared: "release" (low Iapp) and "escape" (high Iapp), following Wang and Rinzel.
- Motifs: symmetric; mono-biased (g31 varied); double-biased (g31 = g13 varied); driver-biased (g31 = g32 varied); clockwise-biased; one fixed asymmetric network with Iapp swept. Also a "2theta-burster" toy model and an outlook on 4- and 6-cell networks.

## Main results
- **Symmetric motif, weak coupling: penta-stability.** Five stable rhythms coexist: 3 pacemakers (PM; one cell leads, the other two burst together, FPs near (0.5,0.5), (0.5,0), (0,0.5)) and 2 traveling waves (TW, clockwise and counter-clockwise, FPs near (1/3,2/3), (2/3,1/3)). Saddles and their separatrices bound the basins. A repeller sits at the origin (synchrony is unstable with fast FTM inhibition).
- **(g, Iapp) diagram:** regions with PM only, TW only and PM/TW coexistence. Escape (Iapp = 0.5886, g from 0.0015 to 0.0225): TWs gain stability through a secondary Andronov-Hopf (torus) bifurcation and PMs lose it through pitchfork bifurcations with saddles. Release (Iapp = 0.4155, g from 0.0005 to 0.018): stronger inhibition favours PMs, TWs lose stability through a torus bifurcation; at strong g the rhythm becomes "hard-locked". So symmetry alone does not predict which rhythms exist; the cell mechanism and coupling strength do.
- **Asymmetric motifs:** rhythms appear and vanish mainly through saddle-node bifurcations (also pitchfork, torus, heteroclinic saddle-node). Phase slipping (PS) appears as a stable invariant circle: two cells stay nearly locked while the third runs at another frequency, which the authors also call a chimera state. Example: in the mono-biased motif at Iapp = 0.5875 a TW fixed point and a saddle merge (saddle-node) and leave a stable PS circle. Double-biased: PMs dominate at weak coupling, PS at strong coupling; with g31 = g13 = 0.0015 the PMs disappear through a heteroclinic saddle-node bifurcation that creates a stable IC. Driver-biased: a strongly driving cell 3 makes its own PM the single dominant rhythm.
- **Saddle-node bottleneck:** close to (after) a saddle-node, trajectories dwell long near the "ghost" of the vanished FP (dwell time scaling ~ 1/sqrt of the distance to the bifurcation).
- **Transient (transitive) torus:** in a fixed asymmetric network (g13 = g31 = 0.0003, g23 = g32 = 0.0005, g12 = 0.001, g21 = 0.0051), raising Iapp through 0.4, 0.46, 0.5, 0.572982, 0.594, 0.61 removes all FPs and ICs via a sequence of homoclinic saddle-node bifurcations and IC mergers; one trajectory then densely fills the torus, with phase lags that vary "in a weakly chaotic manner".
- **"Invisible" heteroclinic bifurcations:** with g31 going from 0.0071 to 0.0072 a saddle's unstable separatrix switches target (via a one-way heteroclinic connection), so the larger basin jumps from one PM to the other with no change in the set of FPs. Basin sizes can change abruptly without any local bifurcation.
- **Stable synchronous state:** an additional stable fully synchronous rhythm is reported, not seen before in 3-cell FTM-inhibitory circuits; the paper links this to earlier reports of stable synchrony in 4-cell gFN circuits and in inhibitory HH-like bursters.
- The gFN results match the rhythms and bifurcations of the earlier HH-type 3-cell studies at much lower computational cost.

## Claims about criticality / dynamics and the evidence behind them
- Claim: multistability of polyrhythms is generic for inhibitory 3-cell motifs, independent of neuron model detail. Evidence: same repertoire for gFN, earlier HH-type models and 2theta-bursters (simulation only).
- Claim: the regions of existence of each FP are synchronization zones (Arnold tongues) whose borders are homoclinic/heteroclinic saddle-node bifurcations; crossing them in one parameter gives a cascade of rhythm appearances/disappearances. Evidence: biparametric sweeps and return maps.
- Claim: the phase-lag return-map method does not depend on the underlying equations and can be applied to any multi-unit rhythmic system using only voltage traces. Evidence: argued, not tested on recorded data.
- Nothing about criticality in the statistical-physics sense; the relevant concepts are multistability, basins, saddles, slow passage near saddle-nodes and quasi-periodicity.

## Limitations and criticisms
- Purely deterministic and noise-free; basins and dwell times with noise were not studied. In real data noise will cause switching between coexisting rhythms, and the "ghost" bottleneck is hard to separate from noise-induced dwelling.
- Tiny circuits (3 cells, plus a sketch of 4 and 6). The authors admit the 2D visualization does not scale: for 4 cells the 3D torus is cluttered, and they point to unsupervised clustering for larger networks.
- Phase lags need well-defined burst onsets (relaxation oscillators with clear events); continuous, broadband signals lack this.
- Parameters tuned for dynamic-clamp CPG experiments, not cortex.
- "Weakly chaotic" phase lags on the transitive torus are stated, not quantified (no Lyapunov exponent reported in what I read).

## Relevance to this project
- **Axis:** Synchrony (phase-locking patterns and their multistability); secondarily Chaos (quasi-periodic / transitive torus) and the transitions work.
- **Template for data analysis:** compute phase lags between a few sources at event times (e.g. peaks of a narrow-band oscillation or burst onsets), then (1) plot the 2D distribution of lag pairs on the torus to find clusters (candidate attracting FPs), (2) plot lag(n) vs lag(n+1) return maps to check convergence vs drift (phase slipping), (3) measure dwell times near clusters. This is a natural extension of `synchrony_criticality/plv.py` / `kuramoto.py` (which only give mean locking) and of `avalanches_dynamics/state_space.py` (`fit_drift_polynomial`, `fixed_points`, `_jacobian`), which could be applied to a phase-difference variable on the circle instead of a scalar amplitude. `avalanches_dynamics/transitions.py` could treat switches between lag clusters as state transitions.
- **EEG constraints:** with ~19 scalp channels, volume conduction creates spurious zero-lag coupling, so a lag cluster at 0 (or pi) is not evidence of a synchronous attractor. Use lag-insensitive measures (`synchrony_criticality/lag_insensitive.py`, e.g. imaginary coherence / wPLI) or source-level signals. With the 5-ICA-component reconstruction, a 3-source analysis (3 components, 2 lags) maps directly onto this paper's 2D torus; but ICA components are not neurons and EEG rhythms are not relaxation bursts, so only the method (lag return maps, cluster/basin and dwell analysis) transfers, not the model. Epoch length limits how many cycles (iterates) are available per state; IPS-driven trials are forced oscillations, where Arnold-tongue/entrainment language applies more directly than autonomous multistability.

## Key equations / definitions
- gFN cell: dV/dt = V - V^3 - h + Iapp + sum_j G_ji; dh/dt = eps [1/(1 + exp(-k(V - V0))) - h].
- FTM inhibitory synapse: G_ji = g_ji (Vrev - V_i) / (1 + exp(-100 (V_j - Vth))).
- Phase lag: A_1i = (t_i^(n) - t_1^(n)) / (t_1^(n+1) - t_1^(n)) mod 1, from burst-onset times t.
- Return map: (A12^(n), A13^(n)) -> (A12^(n+1), A13^(n+1)) on the unit torus. Stable FP = phase-locked rhythm; saddle = basin boundary organizer; stable IC = phase slipping (chimera-like); transitive torus = no FP or IC, lags fill the torus.
- Pacemaker (PM): one cell leads, other two in phase (lags 0.5/0 combinations). Traveling wave (TW): lags (1/3, 2/3) or (2/3, 1/3).

## Related papers cited that we should know
- Wojcik, Schwabedal, Clewley, Shilnikov (2014), key bifurcations of bursting polyrhythms in 3-cell CPGs (the HH-type reference model; ref. 1 in the paper).
- Wang and Rinzel (1992), Neural Computation 4:84-97, alternating and synchronous rhythms in reciprocally inhibitory model neurons (release vs escape).
- Pusuluri, Basodi, Shilnikov (2020), Commun Nonlinear Sci Numer Simul 83:105139, multistable rhythms in 4-cell circuits (ref. 44).
- Shilnikov, Shilnikov, Turaev (2005), Int J Bifurcation Chaos 17:2143, tutorial on classical synchronization (Arnold tongues, SNIC on a torus).
- Ermentrout and Kopell (1986), SIAM J Appl Math 46, parabolic bursting (theta-neuron origin).
- Boyland (1986), Commun Math Phys 106:353, bifurcations of circle maps: Arnold tongues and bistability.
- Kopell and Ermentrout, PNAS (year not checked), chemical and electrical synapses in interneuron synchronization (ref. 24).
