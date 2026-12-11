# An Emergent Model of Orientation Selectivity in Cat Visual Cortical Simple Cells
- Authors: D. C. Somers, S. B. Nelson, M. Sur. Year: 1995. Journal: J. Neurosci. 15(8): 5448-5465. DOI: not printed in the text. Drive: https://drive.google.com/file/d/1vlvqMe5C394Fpzn2vYdz9ZrmEid4up8K/view
- Type: model (large-scale spiking simulation) compared with published physiology
- Read: full (title and some figure captions scrambled by OCR; last paragraphs of the Discussion on linearity skimmed; references not read in detail)

## Question
Can local recurrent cortical excitation, balanced by broader iso-orientation inhibition, generate sharp, contrast-invariant orientation tuning from weakly oriented LGN input in layer IV of cat area 17, and reconcile the conflicting inhibitory-blockade experiments (bicuculline abolishes tuning; intracellular blockade does not)?

## Data and methods
- Network: 1700 x 200 um of layer IV (1:2.2-1:4 scale); 2205 cortical neurons (20% inhibitory) in 21 orientation columns (84 E + 21 I each; neighbouring columns differ by 15 deg; 12 columns span 180 deg); > 3000 spiking neurons and > 180,000 synapses including 441 ON + 441 OFF retinal ganglion cells and LGN cells (21 x 21 arrays, 4 x 4 deg of visual field).
- Retina: DoG receptive fields (sigma_center 10.6', sigma_surround 31.8', K ratio 17/16), exponential temporal kernels (10/20 ms), 3 ms surround delay. LGN: Poisson spikes (dt 0.25 ms), contrast response R(c) = 15 + 25 log10(c) sp/s.
- Thalamocortical: ON-OFF-ON subfields 1 deg wide, length 1-3 deg (aspect ratio 1:1 to 3:1, mean 2:1); 24 (E) / 16 (I) LGN synapses per cell. No cortical cell gets sharp (20 deg HWHH) tuning from LGN alone.
- Cortical synapses per cell: E receives 36 E (half the anatomical estimate, to limit positive feedback) and 24 I; I receives 56 E and 8 I. Orientation spread of inputs: Gaussian sigma_EXCIT = 7.5 deg, sigma_INHIB = 60 deg, clipped at 60 deg; about 32% of excitatory inputs from neighbouring columns; only local (< 500 um) connections.
- Synapses: gmax 3 nS (E; unitary EPSP about 0.8 mV), 5 nS (I); delays 3 +/- 1 ms cortical; thalamocortical 10 ms onto E, 5 ms onto I (fast feedforward inhibition). Neurons: single compartment, conductance-based, time-varying threshold (-55 mV baseline, +10 mV jump decaying with 10 ms), AHP conductance; RS (C 0.5 nF, gleak 25 nS, gAHP 40 nS, tau 20 ms, refractory 3 ms) and FS (0.2 nF, 20 nS, 20 nS, tau 10 ms, refractory 1.6 ms); EEXC 0, EINH -70, EAHP -90, Eleak -65 mV. RK4, dt 0.25 ms.
- Stimuli: flashed dark bars 1 x 3 deg, 16 orientations (11.25 deg steps), 250-500 ms, contrast 5-100%; 10-18 repeats. Tuning: half-width at half-amplitude (HW).
- Manipulations: remove cortical E and/or I; parameter sweep of gCTX.EX and gCTX.IN (0-10 nS); APB (silence ON pathway); bicuculline (50% cut of inhibitory conductance in one column); intracellular CsF-DIDS (no inhibition + 80% AHP reduction in one cell, with or without -0.3 nA).

## Main results (with numbers)
- Full network: mean HW 17.7 deg (n = 105); E 17.1 +/- 0.6, I 20.5 +/- 0.7 deg. Spontaneous rates 0.5 (E) and 4 sp/s (I).
- Contrast invariance: HW 18.3, 17.4, 17.7 deg at 5, 15, 100% contrast while peak E rate rose from 22.1 to 49.1 sp/s (+122%).
- IPSPs strongest at the preferred orientation: 8.3 times stronger than at cross-orientation.
- Feedforward only: HW 53.3 +/- 19.3 deg (E), 13/84 unoriented, peak 25.3 sp/s. Inhibition without cortical excitation ("inhib 1"): HW 38.4 +/- 22.7, peak 9.8 sp/s; doubled inhibition ("inhib 2"): HW 35.2 +/- 24.2, peak 4.0 sp/s (8.1% of full network).
- Parameter sweep: a diagonal band of balanced E and I strengths gives sharp tuning and vigorous responses; increasing excitation is biphasic (first sharpens, then broadens by non-selective amplification); too much inhibition kills responses.
- APB: tuning stays sharp (E 14.5 +/- 1.3 deg), responses fall 67.6% to 15.9 sp/s.
- Bicuculline in one column: all 105 cells unoriented, peak rates +87.4% to 92.0 sp/s; tuning worse than feedforward; cross-orientation IPSPs 35% larger than normal yet insufficient. CsF-DIDS single cell: HW 17.4 +/- 0.9 (with current) vs. 17.2 normal; 25.4 +/- 1.7 without current.
- With higher (anatomically plausible) recurrent excitation some parameter sets showed runaway excitation "similar to effects in models of epilepsy" and high trial-to-trial variability.

## Claims about criticality / dynamics and the evidence behind them
- Orientation selectivity is an emergent property of recurrent excitation (center-surround in orientation: narrow excitation, broad inhibition), requiring approximate E/I balance; inhibition acts at the population level, not by direct shaping of each cell. Evidence: lesion-like manipulations of the model + match with blockade experiments.
- Dynamical reading (own): the network operates as a recurrent amplifier close to, but below, an instability; reducing inhibition (bicuculline) moves it past the balanced band into non-selective amplification and, with more excitation, runaway (epileptiform) activity.

## Limitations and criticisms
- Stated: lumped synapses inflate within-column connection probability (too uniform tuning); no NMDA, no GABA_B, no adaptation or synaptic depression (which in cortex control positive feedback); single compartment; local connections only.
- Own: no analysis of stability/bifurcation of the network, no oscillations reported; tuning of parameters by hand; flashed bars only.

## Relevance to this project
- Photosensitivity (PS vs NPS): gives a concrete mechanism for how small reductions of inhibition in visual cortex turn selective amplification into non-selective amplification and runaway excitation - the conceptual core of PPR as a failure of E/I balance under strong patterned/flicker input (cross-check with photosensitivity-ppr and epilepsy-dynamics skills). Predicts larger, less selective responses (e.g. broader spatial/frequency tuning of occipital SSVEP/evoked responses) when inhibition is weak.
- EEG analogues we can compute: gain of the occipital evoked/steady-state response vs. flash frequency/intensity, E/I proxies such as the aperiodic exponent (`edge_of_chaos/chaos_indexes.py` `compute_spectral_slope`), and variance/regularity of responses across flashes. Single-cell tuning itself is not measurable on 19 scalp channels.
- For the Synchrony axis: balanced recurrent amplification near instability is the same regime in which small parameter changes produce large changes of synchrony (link to Maama et al. 2024 note: SEE controls the transition to synchrony).

## Key equations / definitions
- C dV/dt = -sum_E g(t)(V - EEXC) - sum_I g(t)(V - EINH) - gleak (V - Eleak) - gAHP(t)(V - EAHP); spike when V > dynamic threshold.
- Synaptic conductance after each presynaptic spike: alpha-like waveform peaking at 1 ms (E), 2 ms (I).
- Tuning sharpness: half-width at half-amplitude (HW) of the orientation tuning curve.

## Related papers cited that we should know
- Hubel & Wiesel 1962: feedforward model.
- Sillito 1975; Sillito et al. 1980; Tsumoto et al. 1979: bicuculline abolishes orientation tuning.
- Nelson et al. 1994: intracellular blockade of inhibition leaves tuning intact.
- Ferster 1986; Douglas, Martin & Whitteridge 1991: iso-orientation IPSPs, cortical amplification.
- Douglas & Martin 1991; Douglas et al. 1995: recurrent excitation as cortical amplifier.
- Pei et al. 1994; Volgushev et al. 1995: rapid sharpening of PSP tuning.
- Traub & Miles 1991: runaway excitation in epilepsy models.
- Shadlen & Newsome 1994; Tsodyks et al. 1994: balanced excitation/inhibition.
