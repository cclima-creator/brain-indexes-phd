# A neuronal network model of macaque primary visual cortex (V1): Orientation selectivity and dynamics in the input layer 4C alpha
- Authors: D. McLaughlin, R. Shapley, M. Shelley, D. J. Wielaard. Year: 2000. Journal: PNAS 97(14): 8087-8092. DOI: 10.1073/pnas.110135097. Drive: https://drive.google.com/file/d/1ZG-lcd6IfsZEaKuXOYYk1Z-_6aBePjK6/view
- Type: model (large-scale simulation) compared with single-unit data
- Read: full

## Question
Can a network with anatomically constrained, isotropic local connectivity in cortical (not orientation) coordinates produce the sharpening, diversity and dynamics of orientation selectivity seen in macaque layer 4C alpha, for both drifting gratings and reverse-time-correlation (RTC) stimuli?

## Data and methods
- Model: 1 mm2 of layer 4C alpha, 4 orientation hypercolumns (pinwheels with alternating handedness, periodic tiling), integrate-and-fire conductance-based point neurons, 75% E, 25% I.
- Cell parameters: C = 1 uF/cm2; leak gR = 50e-6 S/cm2 (50 /s); VR = -70 mV (rest = reset), VE = 0, VI = -80 mV; threshold -55 mV.
- Conductances: LGN input + stochastic background (layer 6 etc.) + cortical E and I with Gaussian spatial kernels; coupling lengths from anatomy: L_EE about L_IE about 200 um, L_EI about L_II about 100 um (axonal radii E 200, I 100 um; dendritic about 50 um). Synaptic time-to-peak 3 ms (E), 5 ms (I), plus a slower inhibitory component about 30 ms. Strengths (SEE, SEI, SIE, SII) = (0.8, 7.6, 1.5, 7.6).
- LGN: 17 magnocellular cells converge per cortical cell (experiment suggests about 20); difference-of-Gaussians receptive fields; temporal kernel peaking about 40 ms, undershoot about 60 ms, zero integral; no orientation selectivity of LGN cells.
- Stimuli: drifting gratings (8 Hz in model; experiment 2-10 Hz); RTC with flashed gratings refreshed every 17 ms (16 orientations in model, 18 in experiment).
- Selectivity index: circular variance CV = 1 - |int m(theta) exp(2i theta) dtheta / int m(theta) dtheta| (0 = sharp, 1 = flat). Data: 42 4C alpha neurons (Ringach, Hawken, Shapley unpublished).

## Main results (with numbers)
- Uncoupled (feed-forward) neuron: CV = 0.9 (very weakly tuned; time-averaged LGN input is untuned for drifting gratings; weak selectivity from temporal modulation + threshold + noise).
- Coupled network: sharpening and a broad CV distribution, qualitatively like data (less diverse than data; inhibitory cells more broadly tuned than excitatory).
- Selectivity and firing are higher near pinwheel centres: there short-range inhibition spans all orientations ("global in orientation"), making mean inhibition untuned and sharpening tuning; far from centres inhibition is tuned to the preferred orientation and sharpens less.
- RTC: latency, sharpening and relaxation of selectivity; minimum CV about 0.6 in model and data; uncoupled neuron CV near 1.
- Peak conductances (in s^-1): LGN 180, cortical E 60, inhibitory 650, background up to 200, leak 50: a high-conductance, inhibition-dominated, E/I-balanced regime (gI about 7 gE needed for current balance).

## Claims about criticality / dynamics and the evidence behind them
- Orientation selectivity in 4C alpha is mostly an emergent property of recurrent cortical dynamics ("dynamical thresholding" set by LGN excitation, cortical excitation and inhibition), not of feed-forward geometry. Evidence: model with vs. without coupling + qualitative match to data.
- Operating point: strongly inhibition-dominated, balanced, high-conductance state - not a ring-attractor/marginal state as in Ben-Yishai et al. 1995.
- Prediction: sharper tuning near pinwheel centres (testable; cat data of Maldonado et al. 1997 do not show strong correlation, discussed).

## Limitations and criticisms
- Stated: less CV diversity than experiment; no diversity in LGN convergence patterns; point neurons; cat vs. macaque comparison issues.
- Own: qualitative fit only (no statistics comparing CV distributions); synaptic strengths hand-tuned; no exploration of stability boundaries; no rhythms reported.

## Relevance to this project
- Axis: Synchrony/Power background for visual cortex dynamics under patterned input. Supports the view that V1 operates in an inhibition-dominated balanced state; loss of inhibition (or E/I imbalance) is a natural mechanism for photosensitive runaway excitation (link with photosensitivity-ppr skill). Not directly an EEG method.
- Contrast with ring models: the same function (tuning) can arise from very different dynamical regimes (marginal attractor vs. balanced input-driven state). Lesson for our data: a low-dimensional or "attractor-like" EEG trajectory is not evidence for a specific mechanism.
- The CV index is the same as 1 - |first circular moment|, i.e. the Kuramoto R computed over stimulus angle; our `kuramoto_order_parameter` is the same mathematics over channels.

## Key equations / definitions
- dv/dt = -gR v - gE(t)(v - VE) - gI(t)(v - VI); spike at v = threshold, reset to VR.
- gEE_j(t) = F(t) + SEE sum_k a_{j-k} sum_l G_E(t - t_kl), similar for EI, IE, II; spatial kernels Gaussian with lengths L.
- CV[m] = 1 - |int m(theta) e^{2 i theta} dtheta| / int m(theta) dtheta.

## Related papers cited that we should know
- Ben-Yishai, Bar-Or & Sompolinsky 1995: ring model (note in this folder).
- Somers, Nelson & Sur 1995: emergent orientation selectivity model (note in this folder).
- Troyer, Krukowski, Priebe & Miller 1998: phase-specific push-pull model.
- Ringach, Hawken & Shapley 1997 (Nature): dynamics of orientation tuning by RTC.
- Ferster, Chung & Wheat 1996: cortical cooling, feed-forward argument.
- Borg-Graham, Monier & Fregnac 1998; Hirsch et al. 1998: large visually evoked inhibitory conductances.
- Pugh, Ringach, Shapley & Shelley 2000: feed-forward computational model.
