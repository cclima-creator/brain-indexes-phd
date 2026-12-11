# Slow wave dynamics of scalp EEG can be explained by simple statistical models of long-range connections
- Steeghs-Turchina M, Srinivasan R, Nunez PL, Nunez MD, 2025, NeuroImage 321: 121418. DOI: 10.1016/j.neuroimage.2025.121418. Code: github.com/thatmariia/macro-eeg-model (v0.3.0); data: doi 10.5281/zenodo.13618554
- Drive: https://drive.google.com/file/d/1g1mkevcYuxGnfh7hfPzeg68sNv39jA8_/view
- Type: model
- Read: full (text, appendices A-F, figure captions). Equations partly garbled in the extraction (symbols lost); structure reconstructed from the text.

## Question
Can resting-state scalp EEG features below ~20 Hz (alpha power peak, alpha coherence) be produced by purely macroscopic long-range excitatory connections with distributed axonal delays, with all local activity treated as noise and no local oscillators?

## Data and methods
- Derivation: neural-field relation between synaptic action h and action potentials g with cubic inhibitory term; inhibition set to zero -> linear; local activity replaced by noise -> vector autoregressive model h(t) = sum_k (L(t - k dt) .* K) h(t - k dt) + xi(t), no external input (z = 0).
- 5 regions (Jülich-Brain atlas v3.0.3): frontal, parietal, occipital, temporal lobes and thalamus. Distances: dwMRI streamline lengths (Domhof et al. 2022, 200 subjects, 20% truncated mean over subareas).
- Delays: conduction speed v = 6 m/s per micron of axon diameter; diameters ~ GEV(mu, sigma, xi): custom (0.25, 0.09, -0.25) or literature (Sepehrband 2016: 0.43, 0.16, -0.21; also Saeidi 2023, Liewald 2014). Delay distribution = scaled inverse GEV; lag weights = delay PDF.
- Weights K: custom (hand-tuned to eyes-closed rest, symmetric) or from rs-fMRI FC with K = c FC^1.5 (power-law, chosen because it matched EEG). Literature simulation uses thalamus as relay (delay = sum of region-thalamus delays, KDE).
- Stability: eigenvalues of companion matrix inside unit circle; else K <- 0.9 K repeatedly.
- Simulation: 500 s + 10 s initialization, fs 1000 Hz, 300 lags, noise SD 1950 (white) or 27,000 (pink, 1/f); high-pass 1 Hz Butterworth; 1 s segments; FFT power; coherence between cortical regions (thalamus excluded).
- Alpha test: per segment mean power 8-13 Hz vs 14-20 Hz (pink spectra detrended by 1/f), Shapiro-Wilk then paired t or Wilcoxon, one-sided, mean p over N = 100 simulations; FOOOF (peak width 2-8 Hz, max 10 peaks, fixed aperiodic).
- Simulations #1 custom, #2 literature, #3 (parietal, occipital, temporal), #4 (parietal, occipital, thalamus).

## Main results
- Alpha power peaks in parietal and occipital lobes for custom parameters (white and pink noise); literature parameters give a parietal peak (p < 0.05 but high) and no significant occipital peak (peak shifted to lower frequency).
- High delta power in all simulations; beta/gamma flat with white noise (unrealistic >20 Hz power), decaying with pink noise.
- Coherence: alpha peaks for all pairs except frontal-temporal (beta peak); strongest parietal-occipital. Simulated coherence lower than real EEG overall (no volume conduction), but very high at < 5 Hz, which real EEG lacks.
- Delay-distribution shape sets the peak: distributions shifted to shorter delays give higher-frequency peaks; narrower distributions give more power and harmonics (e.g., 9 and 18 Hz).
- Adding a moving-average (recurrent) term did not improve fit.

## Claims about criticality / dynamics and the evidence behind them
- Claim: alpha rhythm and its coherence can arise from network delays in a linear stochastic system, without a local (thalamic) pacemaker. Evidence: qualitative and statistical match of simulated spectra/coherence to textbook resting EEG; no fit to individual recordings. No criticality claim; the model is a stable (subcritical) linear VAR driven by noise, so its peaks are damped resonances of the delay network.

## Limitations and criticisms
- Authors: linear, local activity = noise, only long-range excitatory fibres (no U-fibres), coarse 5-region parcellation; spurious low-frequency coherence; white noise gives too much high frequency, pink noise too much low frequency; weights hand-tuned; fMRI-to-weight mapping untested.
- Own: comparison to real data is qualitative (references to textbook figures), not to a recorded dataset; the stability rescaling (K <- 0.9 K) means the effective distance to instability is set by an ad hoc loop, and spectral peak heights depend on that distance; no eyes-open/closed manipulation tested.

## Relevance to this project
- Axes: Power (alpha generation), Synchrony (coherence), Chaos (null model).
- Null model for the Chaos axis: a fitted linear VAR with noise reproduces alpha peaks and coherence. Any Chaos index (0-1 test K, LZ, Katz FD, MSE, DFA, entropy production) that does not differ between real EEG and a VAR surrogate fitted to the same data (same spectrum and cross-spectrum) carries no nonlinear/chaotic information. A Gaussian linear VAR is time-reversible only if... (note: a linear Gaussian VAR in steady state has zero entropy production only under symmetric dynamics; a VAR with delays and asymmetric coupling can break detailed balance in the coarse-grained state space), so entropy production must also be compared to its VAR-surrogate value rather than to zero. Implementation: `statsmodels.tsa.api.VAR` on region-averaged signals; place in `edge_of_chaos/` as a surrogate generator.
- Distance to instability: in this model, the spectral radius of the companion matrix is the distance to a (Hopf-like) instability; fitting a VAR to PS vs NPS and comparing the largest eigenvalue modulus would be a linear "critical slowing" index (relates to `avalanches_dynamics/transitions.py`). Defer to criticality-literature skill for interpretation.
- IPS: the model's external input z(t) term (set to 0 here) is where photic drive enters; resonance of the delay network at stimulation frequencies would be a linear explanation of photic driving to test before invoking nonlinear PPR mechanisms.
- Synchrony axis: shows that high low-frequency coherence can be a model artefact; for us, low-frequency coherence/PLV on 19 channels is dominated by volume conduction and ICA reconstruction (5 components impose rank-5 structure), so use lagged/imaginary measures.
- EEG constraints: the paper handles volume conduction by using large lobes; our 19 channels map naturally onto 4 cortical regions, matching this level of description.

## Key equations / definitions
- VAR(p): h(t) = sum_{k=1}^{p} (L(t - k dt) .* K) h(t - k dt) + xi(t), p = 300 lags at 1 kHz.
- Delay tau(u, w) = d(u, w) / (c a), c = 6 m/s per micron, a ~ GEV(mu, sigma, xi).
- Coherence C(u, w, f) = |G(u, w, f)|^2 / (G(u, f) G(w, f)).

## Related papers cited that we should know
- Nunez 1974, 2000; Nunez & Srinivasan 2006 (Electric Fields of the Brain), 2014 (Brain Res): global delay models of EEG, standing waves.
- Jirsa & Haken 1997 (Physica D): macroscopic field theory from neural ensembles.
- Raj et al. 2020 (Hum Brain Mapp): spectral graph theory of brain oscillations.
- Valdés-Hernández et al. 2010 (NeuroImage): white matter architecture correlates with alpha.
- Donoghue et al. 2020 (Nat Neurosci): FOOOF.
- Sorrentino et al. 2022 (J Neurosci): whole-brain propagation delays from MEG + tractography.
- Whitham et al. 2007 (Clin Neurophysiol): scalp EEG >20 Hz contaminated by EMG.
- Sanz-Leon et al. 2015 (NeuroImage): The Virtual Brain.
