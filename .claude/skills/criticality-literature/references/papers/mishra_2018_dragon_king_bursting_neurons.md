# Dragon-king-like extreme events in coupled bursting neurons
- Arindam Mishra, Suman Saha, M. Vigneshwaran, Pinaki Pal, Tomasz Kapitaniak, Syamal K. Dana, 2018, Physical Review E 97: 062311 (received 15 Dec 2017, published 19 Jun 2018). DOI: 10.1103/PhysRevE.97.062311. Drive file name: PhysRevE.97.062311.pdf. Drive: https://drive.google.com/file/d/1084I3oRuGrSNsQuW6Q_dwfdUGXR3Aqu3/view
- Type: model (numerical + analog electronic circuit experiment)
- Read: full (7 pages incl. Appendices A, B and references). Belongs more to dynamical systems (extreme events, routes to chaos, synchronization) than to criticality; filed here because it addresses power-law-plus-outlier ("dragon-king") event distributions and cites the neuronal avalanche literature.

## Question
What dynamical mechanism produces rare, very large events that are outliers to a power-law distribution of event sizes ("dragon kings") in a minimal neural system of two coupled bursting neurons?

## Data and methods
- Two identical Hindmarsh-Rose (HR) neurons in periodic bursting regime: dx/dt = y + b x² − a x³ − z + I − k_i (x_i − v_s) Γ(x_j); dy/dt = c − d x² − y; dz/dt = r[s(x − x_R) − z]. Parameters a = 1, b = 3, c = 1, d = 5, x_R = −1.6, r = 0.01, s = 5, I = 4, v_s = 2, sigmoid synapse Γ(x) = 1/(1 + exp(−λ(x − Θ))) with λ = 10, Θ = −0.25.
- Coupling: chemical synapses, inhibitory (k1, k2 < 0), excitatory (k1, k2 > 0) or mixed; also linear diffusive but repulsive coupling k_i(x_j − x_i) with negative k (Appendix B).
- Observable: x = x1 + x2; events = peak values of x. Extreme event threshold H_S = μ + 6σ of all peak values (definition from rogue-wave literature, Dysthe et al. 2008).
- Event-size PDFs on log-log axes; power-law range chosen by eye, fitted line; "KS test performed" on the 1.2-2.5 range (details not given). Phase diagram in the (k1, k2) plane coloured by count of events above H_S.
- Experiment: two analog op-amp/multiplier circuits of HR neurons, repulsive resistive coupling with inverting amplifiers and 10-turn potentiometers; oscilloscope (Yokogawa DL9140) recordings, peaks extracted.

## Main results
- Inhibitory k1 = k2 = −0.17: H_S = 2.44; event sizes 1.2-2.5 follow a power law with exponent −3.0; events > 2.5 are outliers forming a hump (dragon-king-like tail).
- Routes to complex dynamics with increasing |k|: excitatory coupling, intermittency route to chaos (periodic bursting at 0.04, intermittency at 0.0532, chaos at 0.07); inhibitory coupling, quasiperiodic route (periodic −0.04, quasiperiodic −0.06, chaos −0.07); mixed coupling, intermittency only, with extreme events at weaker coupling.
- Mechanism (common to all): the neurons settle into antiphase synchronization (APS; antiphase burst synchrony for inhibition, antiphase spike synchrony for excitation); occasionally two spikes coincide in phase, the trajectory leaves the APS manifold along the transverse direction, and x shows a large event; event size grows with the excursion distance. A saddle point is suggested as responsible for the APS instability (not analysed).
- Extreme events exist only in an intermediate coupling window: for strong inhibition dynamics returns to periodic; for strong excitation (k = 0.18, 0.35) large events become frequent, H_S rises and no event is "extreme"; PDF becomes bimodal.
- Repulsive diffusive coupling (k = −0.018): H_S = 2.53, same phenomenology. Circuit experiment: power law with slope ≈ −3.25 for 1.1-2.4, outliers above 2.4.

## Claims about criticality / dynamics and the evidence behind them
- Claim: dragon-king-like distributions (power law for small/medium events plus outlying extremes) arise in a low-dimensional deterministic system from intermittent loss of stability of antiphase synchrony, i.e. near a synchronization transition, without any large-network criticality. Evidence: simulations and one circuit; distributions span less than one decade in event size.
- They link to Beggs & Plenz 2003 (supercritical-looking bumps when GABA_A is blocked) and de Arcangelis 2011/van Kessenich 2018, suggesting their mechanism as a possible dynamical origin of large outlier avalanches near criticality; this is a suggestion, not tested.

## Limitations and criticisms
- Stated: the role of the saddle point and the origin of a power law in a low-dimensional system are left for future work.
- Own: the "power law" spans event sizes 1.2-2.5 (a factor of about 2, i.e. ~0.3 decades), which cannot establish scale-free behaviour; no MLE, no GOF p-value, no comparison with lognormal/exponential. Peak amplitudes of a summed voltage are not avalanche sizes. H_S = μ + 6σ is a convention whose result depends on how frequent large events are (events disappear when they become common). Only two neurons, so nothing about collective criticality. Useful as a cautionary example: power-law-looking event distributions with humps can come from simple synchronization dynamics.

## Relevance to this project
- Mostly a dynamical-systems paper. Main lesson for the Avalanche axis: a bump/hump in the tail of the size distribution can be produced by transient in-phase synchronization events, not by supercriticality per se. For PS patients under IPS, large synchronous events (photoparoxysmal discharges) could create such outliers; `power_law.compare_all_distributions` should be run with and without the largest events, and the tail inspected visually before interpreting τ or branching ratio.
- Synchrony axis: the mechanism (intermittent escape from an antiphase/partially synchronized manifold) is related to metastability; bursts of high Kuramoto R in `synchrony_criticality/kuramoto.py` could be the EEG analogue of these extreme events.
- Extreme-event threshold μ + 6σ on peak amplitudes is an alternative to our z-score thresholds in `binarization.py`, but 6σ would leave almost no events in EEG; not recommended for avalanche definitions.
- Do not cite this paper as evidence of neural criticality.

## Key equations / definitions
- HR neuron with sigmoidal chemical synapse (above).
- Extreme event: peak of x exceeding H_S = μ + 6σ (μ, σ of all peak values).
- Dragon king: power-law body with outlying, more probable extreme events (Sornette 2002 terminology; here "dragon-king-like").

## Related papers cited that we should know
- Beggs & Plenz 2003: avalanches; bumps under GABA_A blockade.
- de Arcangelis 2011; van Kessenich, Luković, de Arcangelis & Herrmann 2018 (PRE): models of large avalanches/outliers.
- Cavalcante, Oriá, Sornette, Ott & Gauthier 2013 (PRL): dragon kings near synchronization in coupled electronic oscillators (on-off intermittency).
- Sornette 2002 (PNAS); Sornette & Quillon 2012: dragon-king concept.
- Ansmann, Karnatak, Lehnertz & Feudel 2013 (PRE): extreme events in excitable networks.
- Hindmarsh & Rose 1984: bursting neuron model.
- Belykh, de Lange & Hasler 2005: synchronization of bursting neurons with chemical synapses.
- Ott & Sommerer 1994: on-off intermittency.
