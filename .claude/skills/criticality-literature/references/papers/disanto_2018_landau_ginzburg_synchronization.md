# Landau-Ginzburg theory of cortex dynamics: Scale-free avalanches emerge at the edge of synchronization
- Serena di Santo, Pablo Villegas, Raffaella Burioni, Miguel A. Muñoz, 2018, PNAS 115(7): E1356-E1365 (published online 29 Jan 2018). DOI: 10.1073/pnas.1712989115. Drive: https://drive.google.com/file/d/1OMQWf13TpoPJjVHTIUndLGGDKGgbxJp5/view
- Type: model
- Read: full main text, Materials and Methods, figure captions; reference list skimmed. The SI Appendix (phase diagram, DFA analysis, inhibitory and non-truncated variants, heterogeneity, small world, exponent values) is NOT in the file.

## Question
Which phase transition does the "critical point" of the cortical criticality hypothesis correspond to? Most models assume a quiescent-to-active (absorbing-state, branching) transition; here a minimal stochastic, spatial Wilson-Cowan-like (Landau-Ginzburg) theory is used to map all phases and see where empirical avalanche statistics are reproduced.

## Data and methods
- No empirical data; numerical simulations.
- Single unit (mesoscopic population of a few thousand neurons): dρ/dt = (−a + R)ρ + bρ² − ρ³ + h; synaptic resources (Tsodyks-Markram): dR/dt = (ξ − R)/τR − Rρ/τD. b > 0 encodes integration/threshold (sigmoid); control parameter ξ = baseline synaptic resources (plays the role of Ca2+).
- Deterministic analysis: case A (fast depletion, e.g. 1/τD = 0.016) gives a limit cycle between two Hopf bifurcations; case B (slow depletion, 1/τD = 0.001) gives bistability between two saddle-nodes (up/down). Neither has a transcritical bifurcation, i.e. no precursor of a quiescent-active critical point. Fig. 1 parameters: h = 1e−3, a = 0.6, b = 1.3, τR = 1e3.
- Network: 2D square lattice N = L² (64² to 512²), diffusive nearest-neighbour coupling D∇²ρ, multiplicative demographic noise σ√ρ η; D = σ = 1; integration δt = 0.01 with the Dornic et al. scheme for multiplicative noise. Case A parameters (Fig. 2): a = 1, b = 1.5, τR = 1e3, τD = 1e2, h = 1e−7.
- Order parameters: time-averaged activity ρ̄; χ = √N σρ (fluctuations of the network-averaged activity); Kuramoto index K = ⟨|N^−1 Σ exp(iφk)|⟩ with phases from (A) Hilbert analytic signal of ρk(t) or (B) linear interpolation between successive "spikes" of each unit; CV of inter-crossing times; DFA for LRTC (SI only).
- Avalanches (Beggs-Plenz-like protocol): a small threshold θ on each unit's ρ; one event per supra-threshold excursion at the time of maximal activity, weighted by the area between crossings; time bin Δt; avalanche = run of non-empty bins bounded by empty bins; size = sum of event weights. Δt = network-averaged inter-spike interval (ISI) is the reference choice. Surrogate: reshuffling event times.
- Small-world rewiring and spatially heterogeneous parameters examined in SI.

## Main results
- Case A phases as ξ increases: down state (ξ < ~0.75); synchronous irregular, with network spikes / waves (0.75 < ξ < ~2.15); asynchronous irregular, with nested oscillations and interfering waves (ξ > ~2.15); up state (e.g. ξ = 5). AI and up states are indistinguishable for N → ∞.
- Down-to-synchronous transition is trivial (onset of oscillations). The synchronous-asynchronous transition is a bona fide continuous transition: χ peaks with height growing with N, peak position ξc(N) follows finite-size scaling to ξc∞ ≈ 2.15(5); K drops there; CV of phase-crossing intervals peaks there; DFA shows LRTC at ξc (SI).
- At ξc and Δt = ISI: size and duration distributions are power laws compatible with branching-process exponents (Fig. 5 shows a 3/2 reference slope for size and ≈ 2 for duration), with finite-size scaling (SI). Exponents decrease with larger Δt, as in Beggs & Plenz 2003. Reshuffled data become exponential. Away from ξc: synchronous side shows strong "heaps" (bumps) of large periodic avalanches in the tail; asynchronous side gives exponential distributions. Heaps are present at criticality too, moving to larger sizes as N grows.
- Case B: only down and up phases with a discontinuous transition and noise-driven up-down switching (proposed as a description of deep sleep / anesthesia); case A near ξc proposed for the awake cortex. Switching between A and B requires changing only the recovery/depletion timescales.
- With b < 0 the model recovers the standard continuous quiescent-active transition; authors argue this is unrealistic because neurons integrate many inputs.

## Claims about criticality / dynamics and the evidence behind them
- Claim: cortical criticality is a synchronization (desynchronization) transition where incipient oscillations and scale-free avalanches coexist, not an absorbing-state transition. Evidence: simulations only (χ scaling, Kuramoto drop, avalanche distributions at ξc).
- Claim: time-binned avalanches from raw continuous signals (no causal information) reproduce empirical findings, closing the gap between models and experiments (unlike Millman/neutral avalanches).
- Authors admit: "our results regarding the emergence of scale-free avalanches are purely computational" and they do not know whether branching exponents arise from effective branching dynamics or generically from the temporal binning procedure (citing Touboul & Destexhe).
- No self-organization mechanism: the system has to be tuned to ξc.

## Limitations and criticisms
- Stated: no theory for the exponents; fine tuning; neutral (causal) avalanches cannot be studied in a coarse-grained model; heterogeneous / connectome networks left to future work.
- Own: exponents are only shown graphically against reference slopes; no MLE, goodness-of-fit or likelihood-ratio tests in the main text. The time-bin dependence of exponents means "Δt = ISI" is a convention that makes the result match; the Touboul-Destexhe objection (power laws from thresholding of synchronous-irregular activity) is acknowledged but not addressed. 2D lattice with diffusive coupling only. Results are for the network-wide raster of all units (no subsampling), whereas experiments see a small subset.

## Relevance to this project
- This is the conceptual bridge between our Avalanche axis and our Synchrony axis: it predicts that avalanche criticality should co-occur with an intermediate, maximally variable Kuramoto order parameter. Concrete tests: correlate, across subjects/conditions, the distance of avalanche exponents from (3/2, 2) or the branching ratio (`avalanche_criticality/power_law.avalanche_criticality`, `branching_ratio.branching_ratio`) with `synchrony_criticality/kuramoto.metastability` (SD of R(t)) and mean R (`global_synchrony`). The model's χ = √N σρ is essentially the SD of the population-average signal and is analogous to metastability.
- Their event definition (threshold crossing, one event at the peak, weighted by area) is close to our `binarization.binarize(mode="peak")`; they use event weights for size, we should check whether our size counts events or amplitudes. Their Δt = mean ISI matches our `iei.robust_iei` choice; they also show exponents shift with Δt, so we should report sensitivity (e.g. `branching_ratio_sweep`).
- The "heaps" at large sizes in the synchronous regime are relevant to photosensitive EEG under IPS: driven or hypersynchronous activity should produce a bump in the tail of the size distribution, which a plain power-law fit would miss. Inspect the tail before using exponents (compare_all_distributions).
- Hilbert phases on single units are what we do in `synchrony_criticality/phase.band_phases`; note they use broadband ρ, not band-passed signals.
- Model phases (synchronous irregular vs asynchronous irregular, up/down for sleep/anesthesia) give a vocabulary for interpreting ayahuasca (desynchronization, alpha suppression) as a move along ξ toward the asynchronous side; this is an interpretation, not tested here.
- EEG caveat: volume conduction inflates zero-lag synchrony, so K from 19 scalp channels or 5 ICA components is not the K of the model; use lag-insensitive measures (`lag_insensitive.py`) for any claim of "edge of synchronization".

## Key equations / definitions
- dρi/dt = (−a + Ri)ρi + bρi² − ρi³ + h + D∇²ρi + σ√ρi ηi
- dRi/dt = (ξ − Ri)/τR − Riρi/τD
- χ = √N σρ (diverges with N at ξc).
- K = ⟨|N^−1 Σk exp(iφk(t))|⟩.
- Phase from spikes: φk(t) = 2π(t − t_n)/(t_{n+1} − t_n).
- Wilson-Cowan: dρ/dt = −aρ + (1 − ρ)S(Wρ − Θ).

## Related papers cited that we should know
- Beggs & Plenz 2003: avalanches, exponent depends on Δt.
- Petermann et al. 2009: finite-size scaling of avalanches in awake monkeys.
- di Santo et al. 2017 (PRE): branching-process statistics as random walks in logarithmic potentials.
- Poil et al. 2012 (J Neurosci): avalanches and oscillations (LRTC) jointly emerge at E/I balance.
- Gireesh & Plenz 2008; Yang et al. 2012: avalanches with nested oscillations; synchrony variability.
- Brunel 2000: SI/AI phases of E-I spiking networks.
- Millman et al. 2010; Martinello et al. 2017: up/down model and neutral avalanches needing causal information.
- Touboul & Destexhe 2017: power laws without criticality.
- Markram et al. 2015: Blue Brain microcircuit best at the edge of synchronization (Ca2+ tuning).
- Buice & Cowan 2007 (ref. 54): field theory of neural networks with an absorbing-state transition.
- Tsodyks & Markram 1997: synaptic depression model.
- Haimovici et al. 2013; Tagliazucchi et al. 2012: whole-brain and fMRI criticality.
- Shriki et al. 2013: MEG avalanches. Bellay et al. 2015: spike avalanches in awake state.
