# A mean-field approach to the dynamics of networks of complex neurons, from nonlinear Integrate-and-Fire to Hodgkin-Huxley models
- Authors: M. Carlu, O. Chehab, L. Dalla Porta, D. Depannemaecker, C. Héricé, M. Jedynak, E. Köksal Ersöz, P. Muratore, S. Souihel (equal contribution), C. Capone, Y. Zerlaut, A. Destexhe, M. di Volo. 2019, bioRxiv preprint (posted 10 Dec 2019), DOI 10.1101/870345. (The version read is the preprint; the published version, if any, was not checked.)
- Drive: https://drive.google.com/file/d/12izhqH-LD4gGHxZ1JcNEAps_tZvjbxbw/view
- Type: model / method
- Read: full (main text, figure captions, tables, discussion; reference list skimmed)

## Question
Can the semi-analytic "transfer function + Master-Equation" mean-field (El Boustani & Destexhe 2009; Zerlaut et al. 2016, 2018) be extended from AdEx neurons to more biophysical neurons (Hodgkin-Huxley, Morris-Lecar) and still predict population rates, their variance, and responses to stimuli in the asynchronous-irregular (AI) regime?

## Data and methods
- No experimental data: simulations only.
- Network: random directed, N = 10^4, 80% excitatory regular-spiking (RS), 20% inhibitory fast-spiking (FS), connection probability p = 0.05 (Ke ~ 400, Ki ~ 100 inputs). Conductance-based exponential synapses, tau = 5 ms, Ee = 0 mV, Ei = -70 mV. Qe = 1.5 nS, Qi = 5 nS (AdEx, HH); Qe = 4 nS, Qi = 10 nS (ML). External Poisson drive 4 Hz to all cells.
- Neuron models: AdEx (cm 150 pF, gL 10 nS, EL -65 mV, vt -50 mV, Delta 2 mV RS / 0.5 mV FS, adaptation b = 60 pA, a = 4 nS, tau_w = 500 ms for RS; FS without adaptation); HH after Pospischil et al. 2008 (5-D, M-current gM = 0.03 mS/cm2 for RS, 0 for FS); Morris-Lecar in type-II excitability (EL -50 mV RS / -70 mV FS).
- Mean field: second-order Master Equation (Eqs. 17-18) for population rates nu_mu and covariances c_lambda_eta, Markovian time step T ~ 20 ms; assumes at most one spike per T (rates < ~50 Hz). First order reduces to Wilson-Cowan with a model-specific transfer function F.
- Transfer function: F = (1/2tau_V) erfc((V_thr_eff - mu_V)/(sqrt2 sigma_V)), where mu_V, sigma_V, tau_V are subthreshold voltage moments computed from Poisson input conductances (Eqs. 20-24, spiking currents neglected), and V_thr_eff is a second-order polynomial in (mu_V, sigma_V, tau_V^N) fitted to single-neuron simulations (fit parameters in Tables 1-3).
- Stimulus test: time-varying Poisson input with Gaussian rise/decay (A = 2 Hz, T1 = 100 ms, T2 = 150 ms, t0 = 2 s). Population-rate histograms over Tw = 10 s compared with the mean-field Gaussian (mean and variance).

## Main results
- The semi-analytic fit reproduces single-cell transfer functions of AdEx, HH and ML for RS and FS cells at low rates (good up to ~50 Hz; worse above ~100 Hz). FS gain is ~3-4 times RS gain in all models.
- ML shows depolarization block (DB) at inputs above ~8 Hz, giving a bell-shaped transfer function, which the fit captures; HH shows DB only at ~600-700 Hz (fitted with an extra factor alpha = 2 over a wide range, Fig. 2b inset).
- All three networks settle in an AI state; mean-field predicts mean and variance of E and I population rates (larger mismatch for HH and ML than for AdEx).
- Responses to slow stimuli are predicted well for AdEx and HH; for ML an excitatory stimulus decreases both E and I rates (because of DB), and the mean field captures this inversion. First- and second-order mean-field means nearly overlap; the second order adds the covariance.
- Faster inputs degrade agreement (Markov time scale must exceed the ~10 ms autocorrelation).

## Claims about criticality / dynamics and the evidence behind them
- Claim: population dynamics depends only on the transfer function, so very different neuron models with matched transfer functions give similar collective dynamics. Evidence: simulations of three models in one AI regime only.
- Claim: DB at the single-cell level can invert population responses (relevant to focal seizures, citing Meijer et al. 2015). Evidence: ML simulations only; no seizure data.
- No claims about criticality; the regime studied is AI (fast-decaying correlations), not near a bifurcation. The authors state that in strongly synchronous regimes the Markov hypothesis fails.

## Limitations and criticisms
- Authors: valid only for AI, low-rate, tonic firing; fails for strong synchrony, bursting, fast inputs, high rates; no dendrites; conductance-based adaptation (IM) not included in the mean field; future work should fit transfer functions to dynamic-clamp recordings.
- Own: no quantitative error metric across parameter sweeps (only example figures); a single network size and connectivity; "data not shown" for Poisson statistics and ML type-II class. Not validated against any recorded population signal (LFP/EEG).

## Relevance to this project
- Axis: Chaos/edge of chaos and model side of all axes (not an analysis method for our EEG). This is the AdEx mean-field that underlies The Virtual Brain "AdEx" node (Zerlaut/di Volo/Destexhe lineage) used in later whole-brain work on anesthesia/sleep; useful if we ever simulate scalp EEG from a whole-brain model to interpret IPS responses or psychedelic changes.
- Photosensitive dataset: IPS is a periodic, fast drive (flash rates up to tens of Hz). The paper warns the Markovian mean field degrades as the input time scale approaches ~10-20 ms, so a mean-field model of photic driving at high flash frequencies (>~15-20 Hz) would need the newer non-Markovian or adaptation-including versions. The depolarization-block mechanism (inverted response to excitation) is a candidate model ingredient for a paroxysmal (PPR) response, but the paper gives no evidence for epilepsy.
- Ayahuasca/psychedelics: the paper itself says nothing about drugs; however, the same framework is the basis for receptor-modulated gain models (changing F's gain). If we fit a neural-mass model to our 19-channel EEG, an AdEx mean field would be more physiological than a sigmoid Wilson-Cowan, but our data cannot constrain cell-level parameters (no intracellular data, ~19 mixed channels after 5-ICA-component reconstruction).
- What to avoid: do not interpret our avalanche or LZC results through a mean-field that assumes AI with fast-decaying correlations, since that regime has no scale-free fluctuations by construction.

## Key equations / definitions
- Master-Equation mean field (second order): T dnu_mu/dt = (F_mu - nu_mu) + 1/2 c_lambda_eta d2F_mu/dnu_lambda dnu_eta; T dc/dt = covariance equation (Eq. 18) including the finite-size term F(1/T - F)/N.
- Transfer function template: F = (1/(2 tau_V)) erfc((V_thr_eff - mu_V)/(sqrt(2) sigma_V)).
- mu_V = (mu_Ge Ee + mu_Gi Ei + gL EL)/mu_G; tau_m_eff = cm/mu_G.

## Related papers cited that we should know
- El Boustani & Destexhe 2009: Master-Equation mean field for spiking networks (basis of this paper).
- Zerlaut et al. 2016, 2018: semi-analytic transfer function from recordings; AdEx mean field for mesoscopic cortical dynamics.
- di Volo et al. 2019: AdEx mean field with adaptation reproducing slow waves (sleep-like) dynamics.
- Meijer et al. 2015: depolarization block in focal seizures modeled with a Gaussian transfer function.
- Montbrió, Pazó & Roxin 2015: exact mean field for QIF neurons (alternative to this approach).
- Wilson & Cowan 1972: original population rate model.
- Capone et al. 2019: transfer function estimation in different rate regimes.
