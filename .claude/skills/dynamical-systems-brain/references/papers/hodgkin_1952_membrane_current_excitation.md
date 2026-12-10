# A quantitative description of membrane current and its application to conduction and excitation in nerve
- Authors: A. L. Hodgkin, A. F. Huxley. Year: 1952. Journal: J. Physiol. 117: 500-544. DOI: not printed in the text (no DOI in the scanned file). Drive: https://drive.google.com/file/d/186oV16MWRnCRW_-7cw908kpC0AgjMh5O/view
- Type: model (fitted to voltage-clamp data) + comparison with experiment
- Read: full text read, but the OCR of the scanned PDF is heavily scrambled in places (word order shuffled in Part I and in several Part III passages; Table 3 with the standard parameter values and most figure axes are unreadable). Equations 1-26 and 30-31, 35-36, the Discussion and the Summary are legible.

## Question
Can the voltage- and time-dependent Na and K conductances measured with the voltage clamp (previous papers of the series) be put in a simple mathematical form that, without further tuning, reproduces the action potential, conduction velocity, refractory period, threshold, subthreshold oscillations, anode-break excitation and accommodation of the squid giant axon?

## Data and methods
- Preparation: isolated squid (Loligo) giant axon, voltage-clamp records from the companion papers (Hodgkin, Huxley & Katz 1952; Hodgkin & Huxley 1952a-c); axons at about 6 deg C and about 20 deg C; temperature correction with Q10 = 3 for the rate constants.
- Membrane as an electrical circuit: capacitance C_M in parallel with three ionic branches (Na, K, leak), each = conductance x driving force (V - V_ion). V measured as displacement from rest (sign convention of the time: depolarization negative).
- K conductance: g_K = gbar_K n^4, dn/dt = alpha_n(1-n) - beta_n n. Fitted to rise (inflexion, needs a 4th power) and fall (single exponential) of g_K after voltage steps (Fig. 2-3, Table 1). alpha_n = 0.01(V+10)/(exp((V+10)/10)-1), beta_n = 0.125 exp(V/80) (old sign convention, ms^-1, 6 deg C).
- Na conductance: g_Na = gbar_Na m^3 h with activation m and inactivation h, each first order: alpha_m = 0.1(V+25)/(exp((V+25)/10)-1), beta_m = 4 exp(V/18), alpha_h = 0.07 exp(V/20), beta_h = 1/(exp((V+30)/10)+1).
- Membrane action potential (space clamp): eqn 26, integrated numerically step by step by hand (Hartree method). Propagated action potential: travelling-wave ODE (eqn 30-31) with K = 2 R2 theta^2 / a; the velocity theta was found by trial: wrong theta makes V diverge to +inf or -inf, the right one gives a bounded solution.
- Linearization around rest (eqns 35-36) to predict subthreshold damped oscillations and the membrane impedance ("inductance").

## Main results (with numbers)
- The fitted equations, derived only from voltage-clamp data, reproduce: form, amplitude and threshold of the membrane and propagated action potential; conduction velocity (calculated 18.8 m/s vs. 21.2 m/s measured in the same fibre at 18.5 deg C); impedance change during the spike; Na entry and K loss per impulse (Table 5, comparable to tracer data of Keynes); absolute and relative refractory periods (Fig. 20); anode-break excitation (Fig. 22); subthreshold responses and damped oscillations, also predicted by the linearized 4th-order system (Fig. 23-24).
- Threshold: there is a sharp threshold for short shocks; the computed threshold was of the order of 6 mV vs. about 15 mV deflection in the closest experimental comparison (read from partly scrambled text, Fig. 12 shows 6, 7, 15 and 90 nC/cm^2 shocks).
- Accommodation: the model shows it (rise of g_K and inactivation during a slowly rising current), so slowly rising currents may never excite.
- Discrepancies acknowledged: delay in K conductance rise too short, positive phase and after-potentials only partly reproduced, spike peak and some subthreshold features off.

## Claims about criticality / dynamics and the evidence behind them
- No dynamical-systems vocabulary in 1952, but the paper contains the core phenomena later read as bifurcation/excitability theory: an all-or-none threshold (excitable fixed point), a damped oscillation around rest (complex eigenvalues of the linearization, i.e. a stable focus close to a Hopf bifurcation), repetitive firing under constant current, refractoriness (slow recovery variables h and n) and anode-break excitation (post-inhibitory rebound).
- Authors' own caution: the equations are an empirical description; the success of the fit is "no evidence in favour of the mechanism" (gating particles) they had in mind. Other equations of different form could fit equally well.

## Limitations and criticisms
- Stated: only short-term behaviour of the isolated squid axon (no pumps, run-down; no after-potentials); resting potential lower than in vivo; parameter values specific to squid.
- Own: a 4-D deterministic single-compartment model; no noise; the global bifurcation structure (subcritical Hopf, bistability of rest and spiking) was found much later (see Maama et al. 2024 note, Hansel et al. 1993 note). Nothing in the paper speaks to population or EEG-scale dynamics.

## Relevance to this project
- Axis: Chaos/edge of chaos (model background) and Synchrony (oscillator models). It is the microscopic building block of the neuron models used in the network papers of this batch (Hansel 1993 phase reduction; Maama 2024 V1 network). Not directly applicable to scalp EEG: 19 channels with volume conduction and a 5-ICA-component reconstruction see population fields, not membrane dynamics.
- Useful conceptually for photosensitivity: excitability = a stable state with a threshold; repeated photic drive near threshold can push a population across it. The data analogue is not the HH equations but perturbation-response measures (evoked response growth with flash rate, recovery time after each flash = "refractoriness"; critical slowing down near a bifurcation).
- Nothing to copy in code. If we ever simulate neurons to test indices (e.g. `edge_of_chaos/chaos_indexes.py` Lyapunov/0-1 test on known regimes), use the modern-sign HH parameters given in Hansel et al. 1993 / Maama et al. 2024 (gNa 120, gK 36, gL 0.3 mS/cm2; ENa 50, EK -77, EL about -54.4 mV), e.g. with `brian2` or `scipy.integrate.solve_ivp`.

## Key equations / definitions
- I = C_M dV/dt + gbar_K n^4 (V - V_K) + gbar_Na m^3 h (V - V_Na) + gbar_l (V - V_l)   (eqn 26)
- dx/dt = alpha_x(V)(1-x) - beta_x(V) x, x in {n, m, h}; x_inf = alpha/(alpha+beta), tau_x = 1/(alpha+beta)
- Propagated wave: (a / 2 R2 theta^2) d2V/dt2 = C_M dV/dt + ionic currents (eqn 30); theta = conduction velocity.

## Related papers cited that we should know
- Hodgkin, Huxley & Katz 1952: voltage-clamp method and measurements.
- Hodgkin & Huxley 1952a-c: Na and K currents, components of conductance, inactivation.
- Cole & Curtis 1939: impedance change during the impulse.
- Cole & Baker 1941: inductive reactance of the axon membrane (linked to subthreshold oscillation).
- Keynes 1951; Keynes & Lewis 1951: ionic exchange per impulse (tracer data used to check the model).
