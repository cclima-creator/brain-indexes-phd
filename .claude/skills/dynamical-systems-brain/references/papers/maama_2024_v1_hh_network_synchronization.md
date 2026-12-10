# Emergent properties in a V1-inspired network of Hodgkin-Huxley neurons
- Authors: M. Maama, B. Ambrosio, M. A. Aziz-Alaoui, S. M. Mintchev. Year: 2024. Journal: Mathematical Modelling of Natural Phenomena 19: 3. DOI: 10.1051/mmnp/2024001. Drive: https://drive.google.com/file/d/1T3NQ7T-g4zs8ZRIH9LsOg1LvnucrKBZz/view
- Type: model (numerical + some analytical propositions)
- Read: full (figures described from captions only)

## Question
In a stochastically driven random E/I network of HH neurons with a topology inspired by a V1 local layer (Chariker-Shapley-Young models), which coupling parameter drives the transition from asynchronous ("randomly homogeneous") activity to partial and full synchronization, and what emergent properties (gamma rhythm, gE-gI correlation) accompany it?

## Data and methods
- Single unit: HH with C = 1, gNa = 120, gK = 36, gL = 0.3, ENa = 50, EK = -77, EL = -54.387 (mV, mS/cm2).
- Single-cell review: bistability between stable rest and stable limit cycle for I in about [6.3, 9.5] uA/cm2 (their simulations show coexistence on an interval containing [6.4, 7.5]); subcritical Hopf near I = 9.5; supercritical Hopf near I = 150 (diagram reproduced from Balti et al. 2018). Basins of attraction at I = 7 plotted in (V, n, h) projection. Slow-fast structure described.
- Driven cell: gE jumps by Sdr/tauE at Poisson times (rate lambda); E[gE] -> Sdr * lambda. Spiking onset between Sdr = 0.006 (no spikes) and 0.007; Sdr = 0.008 gives 6 spikes/s; Sdr = 0.04 gives 60 Hz (lambda = 0.9/ms) and 84 Hz (lambda = 2.7/ms).
- Network: N = 500 (375 E, 125 I); fixed random in-degrees Nee = 50, Nei = 25, Nie = 190, Nii = 25; tauE = 2 ms, tauI = 3 ms; VE = 0, VI = -80 mV; spike threshold for kicks Tr = -10 mV; drive rho_E = 0.9, rho_I = 2.7 per ms, Sdr = 0.04; dt = 0.01 ms. Couplings varied one at a time in [0.002, 0.03] around 0.01.
- Measures: raster plots, ISI distributions (mean, SD), Pearson correlation of gE and gI in one neuron, network-mean V, distribution of V across E neurons over time, mean rates. 50 network realizations checked for robustness.

## Main results (with numbers)
- SEE is the most effective parameter: SEE = 0.01 random homogeneous; 0.017 partial synchronization (about 190 of 375 E cells fire per event); 0.02 and 0.03 full synchronization.
- gE-gI correlation rises with SEE: r = 0.15, 0.28, 0.61, 0.75 (SEE = 0.01, 0.017, 0.02, 0.03).
- Network events at about 40 Hz (gamma) in partial and full synchrony, although isolated cells fire at 60 Hz (E) and 84 Hz (I).
- E rates: 10.35, 11.49, 36.51, 40.11 Hz (SEE = 0.001, 0.01, 0.02, 0.03); I rates about 48-49 Hz unchanged. E ISI mean/SD: 77.6/29, 52.4/12.3, 27.6/1.6, 23.2/0.3 ms.
- In full synchrony I-population spiking starts before and ends with or after E spiking ("encapsulation"), stated as new relative to PING/REI.
- Same four states found in 50 random network realizations.

## Claims about criticality / dynamics and the evidence behind them
- Claim: rhythm emerges from network interaction, not from single-cell frequency; the transition random -> partial -> full synchrony is controlled by recurrent excitation. Evidence: simulations at 4 SEE values; no bifurcation analysis of the network, no finite-size scaling, no order parameter curve.
- Single-cell bistability (rest vs. limit cycle) is invoked to explain that network input acts as a fluctuating I(t) near the subcritical Hopf region.

## Limitations and criticisms
- Stated: mostly computational; one topology (checked with 50 realizations); proposes 2-D reduced models for future rigorous analysis.
- Own: only 4 SEE values shown, so the "path" is not a resolved bifurcation diagram; no quantitative synchrony order parameter (e.g. Kuramoto R or spike-count variance ratio) nor hysteresis test; no orientation input, so "V1-inspired" refers to connectivity ratios only; parameters (Poisson kicks, Tr = -10) are not fitted to data.

## Relevance to this project
- Axis: Synchrony and Power (gamma). Gives a mechanistic picture: increasing recurrent excitation moves a V1-like E/I network from asynchronous to gamma-synchronous states, with E/I conductance correlation as a marker. For the PS vs NPS question, a hyperexcitable visual cortex (higher effective SEE) would be expected to show stronger, more regular gamma under photic drive - consistent with gamma/occipital accounts of PPR (to be checked with the photosensitivity-ppr skill).
- What we can measure on EEG: a synchrony order parameter across ICA sources (`synchrony_criticality/kuramoto.py`) and gamma power; we cannot measure gE-gI correlation. Regularity of events (ISI SD collapse) has an EEG analogue in the coefficient of variation of inter-burst intervals of the gamma envelope. Scalp gamma is contaminated by muscle; with 19 channels it is coarse.
- To claim a transition in data, sweep a control parameter (flash frequency/intensity) and look for a sharp change of an order parameter plus increased variance near it; this paper does not provide such a protocol.

## Key equations / definitions
- C dV_i/dt = gNa m^3 h (ENa - V_i) + gK n^4 (EK - V_i) + gL (EL - V_i) + gE_i (EE - V_i) + gI_i (EI - V_i)
- tauE dgE_i/dt = -gE_i + Sdr sum_{s in D(i)} delta(t-s) + S_QE sum_{j in Gamma_E(i), s in N(j)} delta(t-s); analogous for gI_i.
- Mean drive conductance: lim E[gE] = Sdr lambda.

## Related papers cited that we should know
- Chariker & Young 2014 (J Comput Neurosci): emergent spike patterns, REI mechanism.
- Chariker, Shapley & Young 2016/2018 (J Neurosci): orientation selectivity from sparse LGN input; rhythm and synchrony in a cortical network model (the "CSY" model).
- Balti, Lanza & Aziz-Alaoui 2018: harmonic balance bifurcation diagram of HH (bistability, subcritical Hopf).
- Ambrosio & Young 2022 (Front Comput Neurosci): reduced 2-D models generating brain-rhythm-like signals.
- Atallah & Scanziani 2009 (Neuron): gamma frequency set by E/I balance.
- Borgers & Kopell / Whittington et al. (PING literature) - cited as [14, 24, 52], details not checked.
