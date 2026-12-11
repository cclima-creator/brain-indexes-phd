# Theory of orientation tuning in visual cortex
- Authors: R. Ben-Yishai, R. Lev Bar-Or, H. Sompolinsky. Year: 1995. Journal: PNAS 92: 3844-3848. DOI: 10.1073/pnas.92.9.3844. Drive: https://drive.google.com/file/d/1eoErktx0thKF48RP6Cdcai05YHPUJwxu/view
- Type: model (analytical mean-field + simulations)
- Read: full, but the OCR of the abstract, the Results ("Mechanisms for orientation selectivity") and figure 1 is badly scrambled (word order shuffled). Equations 1-6, Fig. 2-3 captions, Discussion and references are legible. Some parameter values below come from scrambled captions and are flagged.

## Question
How much of orientation tuning in V1 comes from (weakly tuned) LGN input and how much from cortical recurrent interactions, and what dynamic signatures (transients, cross-correlations) distinguish the mechanisms?

## Data and methods
- Rate model of one hypercolumn: neurons labelled by preferred orientation theta in [-pi/2, pi/2]; tau0 dm(theta,t)/dt = -m + g[h(theta,t)], tau0 a few ms.
- Input h(theta,t) = integral dtheta'/pi J(theta - theta') m(theta',t) + h_ext(theta - theta0).
- Interactions: J(theta) = -J0 + J2 cos(2 theta) (uniform inhibition J0, orientation-specific excitation J2 > 0).
- LGN input: h_ext = c [1 - epsilon + epsilon cos(2(theta - theta0))]: c = contrast, epsilon in [0, 0.5] = input anisotropy.
- Gain: semilinear threshold g(h) = beta (h - T) above T, 0 below, saturating at 1.
- Mean-field self-consistent solution M(theta - theta0) with zeroth and second Fourier coefficients m0, m2; tuning half-width theta_c.
- Stochastic version (binary/stochastic neurons, after Ginzburg & Sompolinsky 1994) for cross-correlations (CCs) to order 1/N.

## Main results (with numbers)
- Three regimes: (1) J2 = 0 "Hubel-Wiesel" with uniform inhibition: tuning set by input anisotropy and threshold; width depends on epsilon. (2) Strong cortical excitation (J2 large) with uniform inhibition: tuning width set by cortical interactions (J2), nearly independent of epsilon and of contrast c. (3) "Marginal phase": when J2 exceeds a critical value, the cortex forms a localized activity hill even for an isotropic input (epsilon = 0), whose position is arbitrary: a continuum of stable states (a ring/line attractor produced by the rotational symmetry). A small anisotropy pins the hill at theta0.
- Contrast invariance of tuning width in regime 2/3 (legible statement: width independent of c beyond threshold).
- "Virtual rotation": after an abrupt change of stimulus orientation (0 to 60 deg), in the marginal phase the hill moves continuously through intermediate columns instead of decaying and regrowing; angular velocity omega0 tau0 = epsilon c / (2 J2 m2) (eqn 5); with tau0 = 5 ms predicted rotation 200-400 deg/s; in the uniform-inhibition model intermediate columns (e.g. 30 deg) stay silent. Fig. 2 parameters (legible): marginal case c = 1.678; deformation case epsilon = 0.1, J0 = 73, J2 = 110, c = 1.45.
- Cross-correlations: in the marginal phase CCs have a slow component with time constant tau0/epsilon (slow "wandering" of the hill along the attractor), C ~ sin(2theta - 2theta0) sin(2theta' - 2theta0) exp(-epsilon |t|/tau0) (eqn 6): positive for pairs on the same side of the stimulus orientation, negative for pairs on opposite sides; averaged over stimuli, positive for similar and negative for dissimilar preferred orientations. CCs are not a direct read-out of synaptic connections; they reflect collective fluctuations.
- Analogy: marginal phase = spontaneous breaking of a continuous symmetry; slow CCs analogous to "critical transverse correlations" (Goldstone-like modes).

## Claims about criticality / dynamics and the evidence behind them
- A continuous (ring) attractor arises from symmetric recurrent connectivity; evidence: analytical mean-field solution and simulation. The signature in data is (i) slow, stimulus-dependent pairwise CC components with time constant ~ tau0/epsilon, (ii) continuous rotation of the population profile after a stimulus jump, (iii) tuning width insensitive to input anisotropy and contrast.
- The marginal phase is a near-critical (soft) direction: perturbations along the attractor decay only slowly (rate proportional to epsilon), i.e. critical slowing down along one direction.

## Limitations and criticisms
- Stated: cortical circuitry role still debated; needs systematic CC measurements across orientation columns.
- Own: idealized ring coordinates, all-to-all interactions with long-range inhibition in angle (not anatomical; see McLaughlin et al. 2000 for a cortical-coordinate alternative); rate model without spikes; finite-size noise only to 1/N. Ring attractors are fragile to heterogeneity (drift) - not discussed.

## Relevance to this project
- Axis: Chaos/edge of chaos and Synchrony (attractor concept), and the dynamical-systems skill's "attractors: what counts as evidence". Gives a clean operational test for continuous attractors: slow mode along the manifold + fast decay orthogonal to it + continuous transitions between states. In our pipeline, `avalanches_dynamics/state_space.py` (`fit_drift_polynomial`, `fixed_points`, `_jacobian`) could look for a near-zero eigenvalue (slow direction) of the fitted drift - but on 19 scalp channels / 5 ICA components orientation columns are invisible; only population-level analogues are possible.
- For photosensitivity: pattern-induced (grating) PPR is linked to orientation-tuned recurrent excitation; in this model strong J2 (recurrent excitation) produces self-sustained localized activity independent of input - a conceptual bridge to runaway excitation in V1 (check with photosensitivity-ppr skill).
- Pitfall to remember: correlations between signals do not equal connectivity; slow shared fluctuations can come from motion along an attractor.

## Key equations / definitions
- tau0 dm/dt = -m + g[h]; h(theta) = int dtheta'/pi (-J0 + J2 cos 2(theta - theta')) m(theta') + c[1 - epsilon + epsilon cos 2(theta - theta0)].
- Virtual rotation: d psi/dt = -omega0 sin[2(psi - theta2)], omega0 tau0 = epsilon c/(2 J2 m2).
- Slow CC (marginal phase): C(theta, theta'; tau) proportional to sin(2theta - 2theta0) sin(2theta' - 2theta0) exp(-epsilon|tau|/tau0).

## Related papers cited that we should know
- Hubel & Wiesel 1962: feed-forward model of orientation selectivity.
- Ferster 1986; Douglas, Martin & Whitteridge 1991: intracellular evidence for cortical excitation/inhibition.
- Ginzburg & Sompolinsky 1994 (Phys Rev E): theory of correlations in stochastic neural networks.
- Georgopoulos, Taira & Lukashin 1993 (Science): population vector rotation in motor cortex (mental rotation analogue).
- Lukashin & Georgopoulos 1993: network model of rotating population vector.
- Shepard & Metzler 1971: mental rotation psychophysics.
