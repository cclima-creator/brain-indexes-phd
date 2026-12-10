# Computational models of epilepsy
- Stefanescu RA, Shivakeshavan RG, Talathi SS. 2012. Seizure 21:748-759. DOI: 10.1016/j.seizure.2012.08.012. Drive: https://drive.google.com/file/d/1kaNNdSUX69iJY-PnI9BZnC8Tj86kJLNo/view
- Type: review
- Read: full (main text and reference list; figures via captions)

## Question
What modelling frameworks (deterministic micro/macro, stochastic, statistical) are used to study epilepsy as a dynamical disease, and how can they guide therapy (electrical and optogenetic stimulation)?

## Data and methods
- Didactic dynamical-systems introduction using the Morris-Lecar neuron: nullclines, fixed points, stability, basins, limit cycle; bistability (stable fixed point + limit cycle) at I = 35 uA/cm^2 (paper writes mA/cm^2), loss of the limit cycle at I = 30, so a bifurcation lies at 30 < I* < 35.
- Taxonomy of models: deterministic micro-scale (Hodgkin-Huxley, compartmental, reduced: Morris-Lecar, Hindmarsh-Rose, FitzHugh-Nagumo) vs macro-scale (Wilson-Cowan, neural mass: impulse response h(t) = A a t e^{-at}, sigmoid s(v) = e0 / (1 + exp(r(v0 - v))); Jansen-Rit; Wendling); non-deterministic: stochastic (Langevin SDEs, Fokker-Planck) and statistical (AR, SVM/ANN, GLM, SEM, Markov and hidden Markov models).
- Three case studies: (1) Ullah et al.: HH E/I network with K+/glia dynamics; (2) Santhakumar et al.: multicompartmental dentate gyrus with mossy fibre sprouting; (3) Suffczynski, Kalitzin & Lopes da Silva 2004: thalamocortical neural mass model, bistability.
- Own preliminary work: closed-loop optogenetic (ChR2) control of synchrony in a Wang-Buzsaki network of 100 all-to-all coupled interneurons; proportional feedback u(t) = a H <V(t)> Theta(S(t) - zeta), H = 0.01 mW/mm^2; synchrony measure S(t) (Hansel & Sompolinsky).

## Main results
- Ullah: raising extracellular K+ narrows the E-I coupling region supporting stable localized persistent activity and favours spread (seizure-like); glia-induced perturbations produce seizures depending on baseline E-E strength (reconciles Oberheim vs Fellin results).
- Santhakumar: mossy fibre sprouting in a topographic network induces a bifurcation to self-sustained seizure-like activity; robust to delays and strengths.
- Suffczynski: with cortical input Pex as parameter, fixed point -> limit cycle at Pex_bif, return at a lower value: hysteresis, bistability between spindle-like fluctuations (noise around a fixed point) and SWD (limit cycle); SWD noise-induced and hence unpredictable; a 10 ms, 40 Hz pulse can trigger SWD and a counter-pulse at the right phase can abort it.
- van Drongelen: epileptiform bursting can emerge with weak excitatory synapses (excess excitation not necessary), confirmed in mouse slices.
- Tass: coordinated-reset multisite stimulation desynchronizes oscillator networks; closed-loop variants.
- Own: weak light feedback (below spiking threshold) suppresses synchrony in the WB network (Fig. 4, qualitative).

## Claims about criticality / dynamics and the evidence behind them
- Seizure transitions = attractor switching in a multistable landscape, either by parameter change (bifurcation) or by perturbation/noise; light-induced seizures given explicitly as an example of an external trigger. Evidence is from cited models; the review adds no new data except the proof-of-principle controller.

## Limitations and criticisms
- Stated: models capture only a small part of brain/epilepsy complexity.
- Own: a broad tutorial-level review; no quantitative comparison of model predictions with data; no treatment of early-warning signals, critical slowing down or of how to estimate model parameters from EEG (only a mention of Bayesian ERP fitting, DCM). Optogenetic results are a single illustration without statistics.

## Relevance to this project
- Background for the Chaos and Synchrony axes and for the PPR modelling discussion: the Suffczynski 2004 bistable thalamocortical model is the reference model for noise-induced SWD; its stimulation-triggered SWD (short 40 Hz pulse) is a direct analogue of photic triggering of PPR.
- If we fit or simulate a neural mass model (Jansen-Rit / Wendling) to PS vs NPS IPS responses, the equations in Figs. 2-3 give the standard form; Python: The Virtual Brain (`tvb-library`, `JansenRit` model), `neurolib` (ALN, Wilson-Cowan, Hopf), or hand-coded with `scipy.integrate.solve_ivp` / Euler-Maruyama for the stochastic version.
- Markov/HMM state models of transitions map onto our `avalanches_dynamics/transitions.py` (k-means states, transition counts, sequence memory).
- Constraint: our EEG (19 channels, 5 ICA components) supports macro-scale models only; micro-scale mechanisms (K+, sprouting) are not identifiable from scalp data.

## Key equations / definitions
- Neural mass PSP kernel: h(t) = A a t e^{-a t}, equivalently v'' + 2a v' + a^2 v = A a r(t).
- Sigmoid: s(v) = e0 / (1 + exp(r (v0 - v))).
- Two-population E-I neural mass: y0'' + 2b y0' + b^2 y0 = B b s(C1 y1); y1'' + 2a y1' + a^2 y1 = A a [p(t) - s(C2 y0)].
- Bistability, hysteresis interval Pex* < Pex < Pex_bif.

## Related papers cited that we should know
- Suffczynski, Kalitzin & Lopes da Silva 2004 Neuroscience 126:467-484: bistable network model of non-convulsive (absence) phenomena.
- Lopes da Silva et al. 2003 Epilepsia: three routes to seizure (note in this folder).
- Milton 2010 Epilepsy Behav: epilepsy as a dynamic disease, tutorial.
- Jansen & Rit 1995 Biol Cybern: alpha and VEP neural mass model.
- Wendling et al. 2002 Eur J Neurosci: fast epileptic activity from impaired dendritic GABA inhibition.
- Wilson & Cowan 1972, 1973.
- van Drongelen et al. 2005: emergent epileptiform activity with weak excitatory synapses.
- Stacey, Krieger & Litt 2011 J Neurophysiol: noise and network recruitment to coherent oscillations.
- Prusseit & Lehnertz 2008: stochastic qualifiers (Fokker-Planck) of epileptic dynamics.
- Lytton 2008 Nat Rev Neurosci; Soltesz & Stacey 2008 book: modelling epilepsy.
- Tass and Hauptmann: coordinated reset desynchronizing stimulation.
