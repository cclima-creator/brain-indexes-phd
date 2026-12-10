# Criticality as a Determinant of Integrated Information Φ in Human Brain Networks
- Kim H, Lee U (2019). Entropy 21(10): 981. DOI: 10.3390/e21100981
- Drive: https://drive.google.com/file/d/1flM6EyQYyTiK8BdiiW9iEgwcw9_YcEgr/view
- Type: model (Kuramoto on DTI connectome) + empirical (64-ch EEG, sevoflurane)
- Read: full main text, figure captions and references. Supplementary text, Tables S1-S2 and Figure S1 only as described in the main file. Several Greek symbols (Φ and its surrogate, "Φ-bar") are garbled in the extracted text; the surrogate is referred to below as Φ̄.

## Question
Is integrated information (Φ, IIT 2.0 style) maximal at network criticality (measured by the pair correlation function, PCF), and do PCF and Φ decrease together when consciousness is reduced by anesthesia?

## Data and methods
- Model: Kuramoto phase oscillators with delays on a 78-region cortical structural network (DTI of 80 young adults; Gong et al.). dθ_j/dt = ω_j + S Σ_k A_jk sin(θ_k(t - τ_jk) - θ_j(t)); binary A; ω ~ N(10 Hz, 0.5 Hz); delays from distances with 8.6 m/s; coupling S from 0 to 18 in steps of 0.2; 100 configurations with random initial phases/frequencies, averaged.
- Criticality = PCF = N [⟨Re(z)²⟩_t - ⟨Re(z)⟩_t²], with z = r e^{iΨ} = (1/N) Σ e^{iθ_j}: the variance (susceptibility) of the real part of the Kuramoto order parameter (Yoon et al. 2015).
- Φ: autoregressive φ_AR (Barrett & Seth) on bipartitions; surrogate Φ̄ = mean over k = 200 random sample units of n = 8 channels (127 bipartitions each) of Φ_i minus the median Φ of shuffled surrogates; same 200 units used across windows. Cross-check with Kitazono et al. Queyranne-based Φ toolbox (Fig. S1; trivial partitions not removed).
- EEG: secondary analysis of Blain-Moraes et al. (sevoflurane), 7 healthy volunteers, 64 channels, eyes closed, sevoflurane stepped 0.4% → 0.6% → 0.8% → 0.6% → 0.4%; consciousness proxy = response rate to verbal command every 30 s. First 12 s of every minute analysed; average reference; windowed-sinc FIR, alpha 8-12 Hz.
- Functional connectivity: phase lag index (Stam, Nolte & Daffertshofer) from Hilbert phase; 20 surrogate datasets by random time-point cut-and-swap per channel; edge = 1 if PLI minus median surrogate PLI > 0.1.
- Simulated EEG: 78 Kuramoto sources at the critical coupling projected to 64 scalp sensors (3-shell spherical model, conductivities 0.33/0.0042/0.33 S/m, random dipole orientations, FieldTrip), PLI network of simulated vs real EEG compared by Spearman correlation.
- Stats: one-way ANOVA + Tukey-Kramer across states (model and EEG separately).

## Main results
- Model: PCF peaks at intermediate coupling while order parameter r increases monotonically; Φ̄ peaks at about the same coupling. At the PCF peak, functional PLI network resembles structural degree: Spearman r = 0.57 (p < 0.001) between node PLI and node degree, lower away from the peak; the correlation of instantaneous phases with degree fluctuates strongly in time at criticality (large repertoire).
- EEG: PCF and Φ̄ highest in conscious baseline and recovery, lower during sevoflurane unconsciousness, both tracking response rate (Fig. 4A, values only in figures/supplementary tables). Correlation between real-EEG PLI network and simulated "critical" EEG PLI network is higher in conscious states.

## Claims about criticality and the evidence
- Claim: network criticality (large functional variability under strong structural constraint) is a necessary condition for large Φ; anesthesia moves the brain away from criticality and lowers Φ. Evidence: co-peaking of two quantities in one model; co-variation in 7 subjects.
- Unusual labelling: in the model the incoherent (low-coupling) state is called "supercritical" and the highly synchronised state "subcritical" (Fig. 2A text), the reverse of the usual Kuramoto convention (sync = ordered = supercritical coupling). Read their figures with care.

## Limitations and criticisms
- Authors: Φ̄ is a relative surrogate, not true Φ; IIT 2.0-based φ_AR; link between phase lead-lag and causal partitions not derived; response rate ≠ consciousness (covert consciousness); n = 7; cortex-only connectome.
- Own: (1) PCF and Φ in a Kuramoto model are both maximal at the synchronisation transition almost by construction (any variance-based quantity peaks there); co-peaking does not show that criticality "determines" Φ. (2) EEG: PCF on sensor-level alpha phases is strongly affected by volume conduction and by alpha power (phase estimates are unreliable when alpha amplitude is low, and sevoflurane changes alpha topography). No amplitude control. (3) 12 s windows give a noisy variance estimate. (4) No null model for PCF (e.g. phase-shuffled surrogates). (5) Maschke et al. 2024 failed to replicate reduced alpha PCF under propofol/xenon on sensor-level EEG and found no correlation with PCI. (6) Statistics are ANOVA on state means with n = 7.

## Relevance to this project
- Axis: Synchrony ("edge of synchrony"). Our `synchrony_criticality/kuramoto.py` computes R(t), `global_synchrony`, `metastability` (SD of R) and circular-shift surrogates; PCF differs from metastability only in using the variance of Re(z) scaled by N rather than SD of |z|. Adding PCF is trivial (N·var(Re z) per epoch) and would make our synchrony axis comparable with Kim & Lee 2019, Lee et al. 2019 NeuroImage and Maschke 2024. Normalise by the circular-shift surrogate PCF, as we already do for R.
- Ayahuasca vs placebo: the IIT/criticality framing predicts higher PCF and Φ under psychedelics only if they move toward criticality; given the big alpha suppression under ayahuasca, alpha-band phase-based PCF will be confounded by alpha SNR. Use bands with preserved power or amplitude-stratified epochs, and report alongside Maschke's null PCF result.
- PS vs NPS under IPS: the model's structure-function argument predicts that a hypersynchronised state (high r, low PCF) loses repertoire; during IPS, entrainment raises r in both groups, so compare PCF/metastability changes relative to stimulation frequency and between groups, with lag-insensitive connectivity (`lag_insensitive.py`) to avoid volume-conduction inflation.
- EEG constraints: with 19 channels and a 5-component ICA reconstruction, the scalp phases are highly redundant; N in PCF should be the effective number of independent signals, not 19. Results on PCF must be checked on unreconstructed data.

## Key equations / definitions
- Kuramoto with delays (above). z(t) = r e^{iΨ} = (1/N) Σ_j e^{iθ_j(t)}; PCF = N(⟨Re z²⟩ - ⟨Re z⟩²).
- φ_AR[X; τ, {M1, M2}] = Σ_k ½ log det Σ(E_Mk) - ½ log det Σ(E_X) (prediction-error covariances of a linear AR model).
- PLI_ij = |⟨sign(Δθ_ij(t))⟩|.

## Related papers cited that we should know
- Yoon et al. 2015 PRE: PCF and susceptibility in the Kuramoto model on scale-free networks.
- Lee H et al. 2019 NeuroImage: critical dynamics, FC and consciousness in large-scale networks (same group).
- Moon et al. (two papers, years not checked): global topology/local dynamics and "structure shapes dynamics and directionality" in brain networks.
- Kim H et al. (Φ̄ from high-density EEG, same group) and Barrett & Seth (year not checked): practical measures of integrated information for time series.
- Kitazono, Kanai & Oizumi (year not checked): efficient algorithms for the minimum information partition.
- Tagliazucchi et al. (year not checked): Large-scale signatures of unconsciousness consistent with departure from criticality.
- Meisel et al. 2012 PLoS Comput Biol (note in this folder).
- Moretti & Muñoz 2013 Nat Commun: Griffiths phases.
- Popiel et al. 2020 Entropy: Φ and complexity at criticality in an Ising model.
