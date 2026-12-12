# Epileptic fast activity can be explained by a model of impaired GABAergic dendritic inhibition
- Wendling F, Bartolomei F, Bellanger JJ, Chauvel P. 2002. European Journal of Neuroscience 15:1499-1508. DOI: 10.1046/j.1460-9568.2002.01985.x. Drive: https://drive.google.com/file/d/1TLF--6q00f_hDuQClg6U3x4PEkmLU5fO/view
- Type: model (neural mass) with qualitative comparison to human SEEG
- Read: full (10 pages; two-column layout interleaved by extraction, reconstructed; Table 1 values garbled and reconstructed - they match the widely used published values, verify before coding)

## Question
Can a neural mass model explain the low-voltage fast (gamma) activity typical of focal seizure onset in human depth EEG, and which change in inhibition produces the interictal-to-ictal transition?

## Data and methods
- Extension of the Jansen-Rit / Lopes da Silva population model (Wendling 2000) with a 4th subset: pyramidal cells, excitatory interneurons, slow dendritic-projecting GABA-A interneurons (GABA-A,slow), fast somatic-projecting GABA-A interneurons (GABA-A,fast). Slow interneurons also inhibit fast ones (Banks 2000). Based on Cossart 2001: in experimental TLE dendritic inhibition is reduced while somatic inhibition is increased; White 2000: two GABA-A interneuron classes; fast ones generate hippocampal gamma.
- Each subset: 2nd-order linear PSP kernel h(t) = W w t e^(-wt) (excitatory A,a; slow inhibitory B,b; fast inhibitory G,g) and asymmetric sigmoid S(v) = 2e0 / (1 + e^{r(v0 - v)}). 10 ODEs (5 second-order).
- Parameters (Table 1, standard from Jansen & Rit 1995): A = 3.25 mV, B = 22 mV, G = 10 mV; a = 100 s⁻¹, b = 50 s⁻¹, g = 500 s⁻¹ (somatic time constant 10x shorter than dendritic); C = 135, C1 = C, C2 = 0.8C, C3 = C4 = 0.25C, C5 = 0.3C, C6 = 0.1C, C7 = 0.8C; e0 = 2.5 s⁻¹, v0 = 6 mV, r = 0.56 mV⁻¹. Input p(t) = Gaussian white noise, 30-150 pulses/s.
- Exploration: A from 3 to 7 mV (0.5 steps), B 0-50 mV (1 mV), G 0-30 mV (1 mV) -> about 13,500 simulations, each 20 s at 200 Hz (Runge-Kutta). Automatic classification of each simulation into 6 activity types by spectral features -> "activity maps" in the (B, G) plane for each A.
- 6 types: (1) normal background; (2) sporadic spikes; (3) sustained spike discharges; (4) slow rhythmic activity; (5) low-voltage rapid (gamma) discharge; (6) slow quasi-sinusoidal activity.
- Real data: human hippocampal SEEG (128-channel BMSI, 200 Hz, band-pass 0.16-100 Hz), two seizure onsets compared qualitatively (visual, PSD).

## Main results
- Rapid activity (type 5, red) appears when excitation A is raised and dendritic inhibition B is lowered while somatic inhibition G stays constant; slow quasi-sinusoidal activity (type 6) appears at low G. The sustained-spikes region grows with A; the slow-rhythmic region is almost independent of A.
- Low A (≤ 4 mV): main transition is normal -> slow rhythmic (typical of structures outside the epileptogenic zone); small rapid-activity region. A > 4 mV: sporadic and sustained spikes appear (typical of epileptogenic structures).
- Seizure 1 (hippocampal TLE onset): background -> rhythmic spikes -> low-voltage rapid discharge (55-60 Hz gamma) -> high-amplitude 8-9 Hz quasi-sinusoidal. Reproduced by a path in (B, G): two successive reductions of B (G constant), then B up and G down; 10 s per step, abrupt parameter steps (hence too-abrupt simulated transitions). PSD peaks of simulated segments close to real ones.
- Seizure 2: mixed spikes + slow rhythmic for 10 s, slow rhythmic 10-15 s, then 5-s rapid discharge; reproduced by dendritic disinhibition only (B decreasing, G constant).
- Interpretation: loss of dendritic (slow) inhibition releases fast somatic interneurons, which then impose fast IPSPs on pyramidal cells -> low-voltage fast activity (consistent with Penttonen 1998: rapid discharges reflect rhythmic IPSPs in hyperpolarized pyramidal cells).

## Claims about criticality / dynamics and the evidence behind them
- The interictal-to-ictal transition and the sequence of ictal patterns are explained by slow parameter drift (dendritic disinhibition) through an activity map - a parameter-path (bifurcation-crossing) view, not a noise-induced jump. Evidence: qualitative resemblance in 2 seizures; no quantitative fit or statistics.
- Fast onset activity is "inhibition-based", i.e. a signature of altered inhibition rather than excess excitation alone.

## Limitations and criticisms
- Stated: transitions too abrupt because parameters are stepped; precise waveform fit not the aim.
- Own: only visual/PSD comparison on two seizures; parameter paths are hand-chosen and not unique (many paths fit); single population, no network; 200 Hz sampling limits fast activity to < 100 Hz; the 6-class automatic classifier's features and thresholds are not given. Later work (Wendling 2016 review; Jansen-Rit/Wendling-type NMMs in Table 1 of Dallmer-Zerbe 2023) built on it for network ictogenicity, and many later "Wendling model" papers use these parameter values.

## Relevance to this project
- Axes: Power (the model maps E/I parameters onto spectral types: alpha-like background, slow rhythmic, gamma, 8-9 Hz quasi-sinusoidal), Synchrony and Chaos (parameter-path transitions).
- PPR: the PPR is generalized spike-wave and/or occipital spikes, not low-voltage fast activity, so the specific dendritic-disinhibition story is less directly relevant. But (1) visual cortex gamma under IPS (SSVEP gamma resonance is a candidate PPR mechanism, Parra 2003) is an inhibition-based rhythm in this framework: altered fast/slow inhibition in V1 could change gamma phase clustering before a PPR; (2) the "activity map" approach is a template for asking which (A, B, G) regime a subject's occipital IPS response falls into; (3) Jansen-Rit (the parent model) was designed for visual evoked potentials, so a Jansen-Rit/Wendling occipital node driven by periodic pulses is the natural minimal model of the SSVEP and its harmonics in PS vs NPS.
- Copy: classify simulated outputs by spectral features into regimes, then map our empirical spectral features onto that map (a cheap form of model inversion that tolerates low channel counts).
- Constraints: scalp EEG low-pass and skull attenuation make low-voltage fast activity barely visible; volume conduction, ~19 channels and 5-ICA reconstruction blur focal patterns; AC coupling irrelevant here. Fit of a single-node NMM to one ICA component (the occipital SSVEP one) is feasible; network ictogenicity is not.

## Key equations / definitions
- PSP kernel: z1' = z2; z2' = W w x(t) - 2w z2 - w² z1 (W = A, B or G; w = a, b or g).
- Sigmoid S(v) = 2e0 / (1 + exp(r(v0 - v))).
- Model equations (pyramidal output y1 - y2 - y3 = EEG):
  y0' = y5; y5' = A a S(y1 - y2 - y3) - 2a y5 - a² y0
  y1' = y6; y6' = A a (p(t) + C2 S(C1 y0)) - 2a y6 - a² y1 (sign of p term garbled in extraction)
  y2' = y7; y7' = B b C4 S(C3 y0) - 2b y7 - b² y2
  y3' = y8; y8' = G g C7 S(C5 y0 - C6 y4) - 2g y8 - g² y3
  y4' = y9; y9' = B b S(C3 y0) - 2b y9 - b² y4

## Related papers cited that we should know
- Jansen & Rit 1995 - coupled cortical columns, EEG and visual evoked potentials (parent model; directly relevant to IPS responses).
- Lopes da Silva et al. 1974, 1976 - lumped alpha-rhythm models.
- Wendling et al. 2000 - lumped models of depth-EEG epileptic signals (3-subset version).
- Cossart et al. 2001 - dendritic but not somatic inhibition decreased in experimental epilepsy.
- White et al. 2000; Banks et al. 2000 - GABA-A,fast vs slow interneurons, theta-gamma.
- Whittington et al. 2000; Traub et al. 1999 - inhibition-based gamma rhythms.
- Bartolomei et al. 2001 - SEEG interdependencies in TLE networks.
- Wendling et al. 2016 (later review) - computational models of epileptiform activity.
