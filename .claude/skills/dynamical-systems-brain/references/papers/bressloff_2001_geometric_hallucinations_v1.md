# Geometric visual hallucinations, Euclidean symmetry and the functional architecture of striate cortex
- Authors: P. C. Bressloff, J. D. Cowan, M. Golubitsky, P. J. Thomas, M. C. Wiener. Year: 2001. Journal: Phil. Trans. R. Soc. Lond. B 356: 299-330. DOI: 10.1098/rstb.2000.0769. Drive: https://drive.google.com/file/d/1HzzCflpDrhetSBNFX726KpLWw0a-GjBp/view
- Type: model (theory: neural field + equivariant bifurcation theory)
- Read: full. Greek letters and many symbols were lost in the text extraction, so equations are reconstructed from context; sections 4 (planform tables) and Appendix A were read more quickly. Figures known only from captions.

## Question
Why do geometric hallucinations (Kluver's form constants: I lattices/honeycombs/chequer-boards, II cobwebs, III tunnels/funnels, IV spirals) seen after flickering light, LSD, marijuana, anaesthetics, eyeball pressure, and at sleep onset look the same in everyone, and can they be explained as spontaneous pattern-forming instabilities of V1 given its retinocortical map and its orientation-specific, anisotropic lateral connectivity?

## Data and methods
- Retinocortical map: ganglion-cell density falls as 1/(w0 + eps r)^2 (w0 = 0.087, eps = 0.051 from Drasdo 1977), giving near-identity near the fovea and the complex logarithm (Schwartz 1977) away from it: circles -> vertical stripes, rays -> horizontal stripes, log spirals -> oblique stripes in V1. Human hypercolumn about 1.33-2 mm; V1 about 3500 mm2 per hemisphere, about 1300 hypercolumns.
- Neural field: generalized Wilson-Cowan equation for activity a(r, phi, t) at cortical position r and orientation preference phi: da/dt = -alpha a + mu int w(r,phi | r',phi') sigma(a(r',phi')) + h, sigmoid sigma shifted so that a = 0 is a homogeneous state.
- Connectivity: w = w_loc(phi - phi') delta(r - r') + beta w_lat(r - r', phi) delta(phi - phi'); lateral connections join only iso-orientation patches lying along the axis of their common preferred orientation (data of Gilbert, Bosking et al. 1997, Blasdel & Sincich); distance profile g(s) = Mexican hat (difference of Gaussians, short-range excitation, longer-range inhibition); optional angular spread theta0 of lateral connections. beta (lateral/local strength) assumed small.
- Symmetry: w is invariant under a new "shift-twist" action of the Euclidean group E(2) (translation of r; rotation of r by theta together with phi -> phi + theta; reflection). Equivariant bifurcation theory (Golubitsky et al.) on square, rhombic and hexagonal lattices; axial subgroups + equivariant branching lemma give the candidate planforms.
- Linear stability: dispersion relation via Rayleigh-Schrodinger degenerate perturbation theory in beta; Bessel-function expressions for the lateral kernel's Fourier coefficients. Nonlinear selection: cubic amplitude equations by Liapunov-Schmidt reduction / Poincare-Lindstedt multiple scales.
- Inverse "double" retinocortical map (position + local orientation, phi = phi_R - theta_R) to draw the planforms in the visual field.

## Main results (with numbers)
- Limiting cases: without lateral coupling each hypercolumn is a ring model; when mu exceeds mu_c = alpha/(sigma1 W_p) a tuned (p = 1) or untuned (p = 0, "Hubel-Wiesel mode") response appears; marginally stable, so its orientation is arbitrary. Without orientation, the Ermentrout-Cowan (1979) Turing instability gives stripes, squares, hexagons (non-contoured form constants: funnels, tunnels, spirals, chequer-boards).
- With anisotropic lateral connections the degenerate eigenvalue splits into even and odd (in phi) eigenmodes; a Turing instability at nonzero critical wavenumber q_c. With Mexican-hat lateral kernel (sigma_lat = 1, sigma_lat_hat = 3, A_lat = 1, beta = 0.4 W1) odd modes go unstable first; with lateral angular spread theta0 > pi/4 (e.g. pi/3) even modes go unstable first. Taking the length unit as 400 um, q_c = 1 gives a pattern wavelength about 2.66 mm (about two hypercolumns). Too weak lateral inhibition gives a bulk (q = 0) instability.
- Bifurcation parameter: equivalently the coupling mu or the slope of the sigmoid (network excitability, e.g. drug-induced change of threshold or of inhibition).
- Selection: even patterns on a hexagonal lattice: stable hexagons appear first, subcritically (hysteresis), then exchange stability with rolls via a secondary bifurcation (rectangles) - same structure as Benard convection without midplane symmetry. Odd patterns: supercritical pitchfork to hexagons, triangles, patchwork quilts, rolls; either hexagons or triangles are stable (depends on higher-order terms).
- Contoured planforms (strong local inhibition between iso-orientation patches, tuned hypercolumns) reproduce honeycombs, chequer-boards, cobwebs, lattices; non-contoured ones (Hubel-Wiesel mode) reproduce tunnels, funnels, spirals. Thus all Kluver form constants arise as planforms of axial subgroups. All but square planforms are stable.
- Further remarks: secondary bifurcations with complex eigenvalues (Hopf) could give oscillations/travelling waves; LSD reports of a central light "exploding" into a pattern in about 3 s correspond to about 2.4 cm/s propagation in V1, "suggestive of slowly moving epileptiform activity".

## Claims about criticality / dynamics and the evidence behind them
- Hallucinations = spontaneous symmetry-breaking (Turing) instability of the homogeneous state of V1 when excitability is raised (by drugs or flicker); the geometry is fixed by connectivity symmetry plus retinocortical map, not by the trigger. Evidence: mathematics + qualitative match of planforms to drawings of reported hallucinations; no quantitative data fit.
- Bistability/hysteresis expected for even hexagonal patterns (subcritical branch) - a testable dynamical signature.
- Prediction: if the "double map" holds, connections should link cells with the same relative angle phi along lines at that angle; differences should be visible near the horizontal meridian with optical imaging.

## Limitations and criticisms
- Stated: weak-lateral-coupling assumption; cortex idealized as having all orientations at every point (no real pinwheel map), lattice is disordered in reality; continuity across the midline and stability with eye movements need V2/other areas; some images (reversed magnification tunnels, lattice-tunnels, complex LSD images) not explained; higher-order amplitude terms left for future work.
- Own: no comparison with EEG/MEG or imaging during hallucinations; the bifurcation parameter is abstract; noise and time-varying input (flicker) not modelled here (flicker-driven patterns were treated in later work by Rule, Stoffregen & Ermentrout 2011 - not checked in this session). Steady-state analysis does not address the temporal dynamics of IPS.

## Relevance to this project
- Both datasets. Ayahuasca: provides the classic dynamical explanation of geometric visual imagery under psychedelics (raised V1 excitability -> Turing instability), complementary to REBUS/entropic-brain accounts (cross-check with ayahuasca-states skill). Photosensitivity: flicker phosphenes and PPR share the "flicker drives V1 across an instability" logic; a subcritical (hysteretic) transition would predict that once a pattern/paroxysm is triggered it persists after the trigger is reduced - testable on IPS trains (onset vs. offset flash frequency).
- What we can and cannot measure: the patterns have wavelength about 2-3 mm on V1, invisible to 19 scalp electrodes (volume conduction smears cm scales; 5-ICA reconstruction). Detectable on EEG would be generic proximity-to-instability markers in occipital sources: growth of evoked/steady-state amplitude with drive, critical slowing down (longer autocorrelation, slower decay after each flash), increased variance, hysteresis between ascending and descending flash-frequency series. Our `edge_of_chaos/chaos_indexes.py` (DFA, spectral slope, covariance width/lambda) and `avalanches_dynamics/state_space.py` (`fit_drift_polynomial`, `fixed_points`, `_jacobian`, eigenvalues near zero) are the right places; a dedicated "distance to bifurcation" index would sit in `avalanches_dynamics/transitions.py` or `edge_of_chaos/`.
- Pitfall: a pattern-forming instability is not "criticality" in the avalanche sense; do not conflate Turing/Hopf proximity with power-law avalanches (defer to criticality-literature skill).

## Key equations / definitions
- da(r,phi,t)/dt = -alpha a + mu int_0^pi int_R2 w(r,phi|r',phi') sigma(a(r',phi',t)) dr' dphi' + h(r,phi,t)
- w = w_loc(phi - phi') delta(r - r') + beta w_hat(R_{-phi}(r - r')) delta(phi - phi'), w_hat(r) = int g(s)[delta(r - s r0) + delta(r + s r0)] ds, g = DoG Mexican hat.
- Shift-twist action: s.(r,phi) = (r + s, phi); theta.(r,phi) = (R_theta r, phi + theta); kappa.(r,phi) = (kappa r, -phi).
- Retinocortical map (far from fovea): z = log(z_R) -> x = ln r_R, y = theta_R; double map phi = phi_R - theta_R.
- Ring-model instability: lambda = -alpha + mu sigma1 W_m; critical mu_c = alpha/(sigma1 W_p).

## Related papers cited that we should know
- Ermentrout & Cowan 1979 (Biol Cybern): Turing-type mechanism for hallucination patterns in a Wilson-Cowan sheet.
- Wilson & Cowan 1972, 1973: population rate equations.
- Kluver 1966: form constants.
- Schwartz 1977: complex-log retinocortical map.
- Golubitsky, Stewart & Schaeffer 1988: equivariant bifurcation theory.
- Bosking et al. 1997; Gilbert & Wiesel 1989: anisotropic iso-orientation lateral connections (notes in this folder).
- Hansel & Sompolinsky 1997; Ben-Yishai et al. 1995: ring model of orientation tuning.
- Mitchison & Crick 1982: axial-modular connectivity rule.
- Ermentrout & Cowan 1980: secondary Hopf bifurcations, travelling waves.
- Bressloff et al. 2000b (stability and selection, "elsewhere"); Zweck & Williams 2001 (shift-twist basis for contour completion).
- Milton et al. 1995; Senseman 1999: slow epileptiform waves in visual cortex.
