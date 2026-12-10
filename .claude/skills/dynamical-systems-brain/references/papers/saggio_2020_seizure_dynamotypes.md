# A taxonomy of seizure dynamotypes
- Saggio ML, Crisp D, Scott JM, Karoly P, Kuhlmann L, Nakatani M, Murai T, Dümpelmann M, Schulze-Bonhage A, Ikeda A, Cook M, Gliske SV, Lin J, Bernard C, Jirsa V, Stacey WC. 2020. eLife 9:e55632. DOI: 10.7554/eLife.55632. Drive: https://drive.google.com/file/d/1iCOvrioU6BsEwGv5nxgECu6L8xQTarlh/view
- Type: empirical + model (Tools and Resources)
- Read: main text full; Appendix read selectively (data collection I.1, spike analysis I.2, visual/automated classification I.4, validation I.5, model equations II, noise-driven vs bifurcation-driven II.4, part of II.5). Appendix figure primers and section V not read in detail. Equations extracted with garbled symbols.

## Question
Can seizures be classified objectively by the bifurcations at their onset and offset (the "dynamotype"), do all 16 theoretically predicted onset/offset combinations occur in humans, and how do patients move between types?

## Data and methods
- Theory: planar (2-variable) bursting; 6 bifurcations relevant: onset = SN (saddle-node), SNIC, supercritical Hopf (SupH), subcritical Hopf (SubH); offset = SH (saddle-homoclinic), SNIC, SupH, FLC (fold limit cycle). 4 x 4 = 16 dynamotypes (Izhikevich 2000 classes).
- Scaling laws (Fig. 1): SupH onset/offset amplitude ~ sqrt(distance), frequency non-zero; SNIC frequency ~ sqrt(distance); SH frequency ~ 1/ln(distance) (ISI grows logarithmically); SN, SubH, FLC no scaling law. DC (baseline) shift possible only with SN (onset) and SH (offset).
- Data: 120 patients with focal-onset seizures, intracranial EEG (grid/depth), 7 centres; first analysable seizure per patient; single electrode (highest amplitude in clinical seizure-onset zone). 51 DC-coupled (Kyoto, Michigan; high-pass 0.016 Hz), 69 non-DC. Longitudinal: 13 patients from the Melbourne NeuroVista implanted device, >2000 seizures, 658 seizures >25 s analysed for offset ISI.
- Spike analysis: decimate to ~200 Hz; 1 Hz high-pass (non-DC); spikes = sharp transients <250 ms, findpeaks with manual per-patient tuning; ISI and peak-to-peak amplitude per spike; first/last 5 s (up to 15 s) analysed. DC shift = deflection >5x background reached in <0.5 s and lasting >1 s. "Constant" = no trend over 10 spikes; slowing = last two ISI >50% larger than mean ISI 10 s earlier.
- Validation: gold-standard simulated set (60 per bifurcation, 240 onsets + 240 offsets) from the canonical model, noise sigma = 0.01 added, rescaled to ISI ~0.2 s, ~200 Hz. Features: ISI trend slope, amplitude trend slope, normalized upper/lower peak medians (DC). Multinomial logistic regression GoF vs 10,000 label permutations; three blinded human reviewers; Fleiss kappa.
- Model (Saggio 2017): dx/dt = y; dy/dt = -x^3 + mu2 x + mu1 + nu y + x^2 y (unfolding of the degenerate Takens-Bogdanov singularity); parameters (mu2, mu1, nu) on a sphere of radius R = 0.4 -> 2D "seizure map"; slow variable z moves the system along a great-circle path between onset and offset curves (hysteresis-loop bursting), rate c << 1, threshold d; ultraslow drift moves the path itself.

## Main results
- Validation: features beat all 10,000 permutations (p < 1e-4). Reviewers on simulated onsets: unanimous 80%, 2/3 18.3%, no consensus 1.7%; accuracies 100%, 97.9%, 80.4% (onset) and 99.85%, 99.85%, 78.75% (offset). Human reviewers more reliable than the automated algorithm on clinical data.
- DC-coupled onsets (n = 51): SN(+DC) 41%, SN(-DC)/SubH 37%, SupH 14%, SNIC 6%, no consensus 2%. Non-DC onsets (n = 69): SN/SubH 67%, SupH 26%, SNIC 6%.
- DC offsets: SH(+DC) 20%, SH(-DC)/SNIC 20%, FLC 53%, SupH 6%. Non-DC offsets: FLC 54%, SH/SNIC 41%, SupH 3%.
- 12 dynamotypes identified in 49 DC patients; most common SN/FLC and SN/SH. Nearly half of SN onsets switched to sqrt amplitude growth (SupH) after 2-5 s.
- All 13 long-term patients expressed both slowing-down and constant-ISI offsets: patients' dynamotypes vary over time (non-bijectivity).
- No correlation of dynamotype with sex, pathology or localization; older patients more SupH onsets; no relation to the Perucca 2014 visual onset patterns.
- Model reproduces mid-seizure switches SupH -> SH (5 clinical examples in >2000 seizures; 10/100 simulations) and status epilepticus when noise overrides the slow variable (status probability increases with noise variance).
- Absence seizures (not in dataset) argued to be SubH/FLC.

## Claims about criticality / dynamics and the evidence behind them
- Seizure onset/offset are bifurcations of a low-dimensional collective (order-parameter) dynamics; evidence: consistency of amplitude/ISI scaling with predicted laws, inter-rater reliability; authors admit bifurcations cannot be unambiguously proven from data.
- Two timescales beyond the fast oscillation: slow (seizure duration) permittivity variable, and ultraslow (hours-years) drift on the map, e.g. circadian/multidien rhythms.
- Noise-induced onsets (Lopes da Silva 2003) are compatible: they need bistability, which exists only near SN and SubH; such seizures would be labelled SN/SubH (no scaling law). Noise-driven transitions lack scaling laws.
- Proximity to onset bifurcation should be visible as variance increase (cites Meisel 2015), preictal spikes, altered responses to electrical probing (Freestone 2011), loss of resilience (Chang 2018).

## Limitations and criticisms
- Stated: SN(-DC) vs SubH and SH(-DC) vs SNIC indistinguishable without DC; noise inflates "arbitrary" (SN/SubH, FLC) classes; assumes timescale separation and planar bifurcations; visual classification preferred over automated; only focal drug-resistant epilepsy, single electrode, first seizure.
- Own: classification of scaling from 5-15 spikes is weakly constrained; human visual labels can be biased by expectation. Single-channel analysis ignores spatial recruitment (a "SupH" amplitude growth in a channel can be due to spread, not a local bifurcation). Model is phenomenological: variables have no biophysical meaning.

## Relevance to this project
- PPR framing (Chaos / Synchrony axes): the PPR is generalized and often spike-wave-like; per the paper, absence-like discharges (abrupt onset, no amplitude scaling, abrupt end) are SubH/FLC, the class compatible with bistability and thus with noise-induced or stimulus-induced (resonator) onset. The remark that SubH onsets behave as resonators requiring a resonant stimulus frequency while SN onsets behave as integrators is directly relevant to the frequency dependence of photosensitivity (PPR peaks around 15-20 Hz IPS): a frequency-selective response argues for a resonator (Hopf-type) mechanism.
- Practical checks on our data: at PPR onset, inspect amplitude envelope growth (sqrt law = SupH) vs abrupt jump (SN/SubH); at offset (usually stimulus stops), ISI slowing vs abrupt stop. Scalp EEG with ICA reconstruction is AC-coupled (no DC), so SN/SubH cannot be separated. With ~19 channels from 5 ICA components, amplitude trends are mixtures; pick the channel/component with the largest PPR.
- EWS: bistability (SubH) allows noise-induced onset without CSD; a SupH onset would show CSD. This supports testing variance/autocorrelation trends before PPR in PS vs NPS, and comparing PPR-onset amplitude profiles.
- Code: no current repo function; a small module (e.g. `avalanches_dynamics/transitions.py` or a new `ppr_onset.py`) could use `scipy.signal.find_peaks` on high-pass data, then linear fits of ISI and amplitude vs spike index over first/last 5-15 spikes, as in their features. Their MATLAB code: doi 10.7302/ejhy-5h41.

## Key equations / definitions
- Canonical model: dx/dt = y; dy/dt = -x^3 + mu2 x + mu1 + nu y + x^2 y; parameters on sphere radius R = 0.4; slow variable z drives (mu2, mu1, nu) along a great-circle arc between offset point A and onset point B.
- Scaling: SupH amplitude ~ sqrt(mu); SNIC frequency ~ sqrt(mu); SH frequency ~ 1/|ln mu|.
- Dynamotype = (onset bifurcation, offset bifurcation).

## Related papers cited that we should know
- Jirsa et al. 2014 Brain: Epileptor, SN/SH dynamotype across species.
- Saggio et al. 2017 J Math Neurosci: canonical fast-slow model for all bursting classes / seizure map.
- Izhikevich 2000 Int J Bifurc Chaos: neural excitability, spiking and bursting classes.
- Kalitzin et al. 2010 Epilepsia/J Neurosci Methods (cited): stimulation-based probing and noise-induced seizure models.
- Suffczynski et al. 2006: ictal/interictal duration statistics and noise vs deterministic transitions.
- Meisel et al. 2015: variance/EWS near seizure onset (criticality in human cortex).
- Chang et al. 2018 Nat Neurosci: loss of network resilience precedes seizures.
- Freestone et al. 2011 Epilepsy Behav: electrical probing of cortical excitability.
- Kramer et al. 2012 PNAS: human seizures self-terminate across spatial scales via a critical transition.
- Karoly et al. 2017; Baud et al. 2018: circadian and multidien seizure cycles.
- Breakspear et al. 2006 Cereb Cortex; Benjamin et al. 2012; Goodfellow 2012/2016: models of generalized seizures and ictogenicity.
- Wendling et al. 2016: computational models of epileptiform activity (generalized seizures).
