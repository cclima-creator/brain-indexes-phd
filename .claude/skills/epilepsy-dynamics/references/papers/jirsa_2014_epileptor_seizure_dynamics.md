# On the nature of seizure dynamics
- Jirsa VK, Stacey WC, Quilichini PP, Ivanov AI, Bernard C. 2014. Brain 137:2210-2230. DOI: 10.1093/brain/awu133. Full-text PDF via Undermind (open-access copy, cite key Jir14); PMC4107736 exists but PMC returned no XML text.
- Type: model + empirical (in vitro, zebrafish, human iEEG)
- Read: full main text, methods, figure and table captions (supplementary material not available; minus signs in the equations were lost in PDF extraction and are reconstructed from the standard Epileptor form - check against the paper before coding)

## Question
Are there invariant dynamical properties shared by seizures across brain regions, species and pathologies? Can seizures be classified by the bifurcations at onset and offset, and can a minimal generic model reproduce onset, time course, offset and recurrence?

## Data and methods
- In vitro: intact immature mouse hippocampus-septum preparations (P5-7) in low-Mg2+ ACSF (or raised K+), DC-coupled field recordings in CA1 stratum oriens (low-pass 3 kHz), patch clamp (GABAergic and glutamatergic currents, current clamp), K+-sensitive microelectrodes, O2 electrodes, NADH/FAD imaging. Dual-chamber: hippocampus and septum perfused separately.
- Other data: zebrafish hyperthermia-induced seizures; low-Ca2+ slices (Jiruska et al. 2010); human iEEG from ieeg.org (first 24 patients with identifiable seizures; AC-coupled, 0.1-100 Hz, 512 Hz).
- Noise analysis: PSD (pwelch), 1/f^k fit 4-10 Hz (k ≈ 1-2.5), White test for heteroskedasticity, noise intensity as second moment about the median over 0.1 s, pre-ictal (1-60 s) vs interictal (> 60 s) comparison (Mann-Whitney, t-tests).
- Interspike interval (ISI) scaling at offset: band-pass 4-100 Hz, spike peaks via findpeaks + manual threshold; ISI vs time-to-seizure-end fitted with several models (least squares, adjusted R2); log fit to last points.
- Theory: classification of bursters (Izhikevich 2000): 4 bifurcations of equilibria (saddle-node/fold, SNIC, supercritical Hopf, subcritical Hopf) x 4 bifurcations of limit cycles (SNIC, saddle homoclinic, supercritical Hopf, fold limit cycle) = 16 classes. Scaling signatures: onset by SN or subcritical Hopf = abrupt fixed amplitude/frequency; SN has a baseline (DC) shift, subcritical Hopf none; SNIC onset frequency from zero (√µ); supercritical Hopf amplitude from zero (√µ). Offset: homoclinic = frequency to zero with logarithmic ISI scaling + DC shift; fold limit cycle = fixed frequency + DC shift; SNIC frequency √µ; Hopf amplitude √µ.
- Epileptor: 5 (6 with g) state variables: ensemble 1 (x1, y1) fast discharges (Hindmarsh-Rose-like), ensemble 2 (x2, y2) spike-wave events (SNIC excitable), slow permittivity z. Parameters x0 = -1.6, y0 = 1, τ0 = 2857, τ1 = 1, τ2 = 10, I_rest1 = 3.1, I_rest2 = 0.45, γ = 0.01; additive Gaussian noise variance 0.025 (ensemble 1) and 0.25 (ensemble 2); Euler-Maruyama. Observable = x1 + x2 (or -x1 + x2) as field potential.

## Main results
- Seizure-like events (SLEs) built from two "building blocks": fast discharges and spike-wave events (SWEs); same patterns in mouse, zebrafish and human.
- Onset: abrupt appearance of fast discharges + DC shift at onset (-0.26 ± 0.08 mV, n = 15 SLEs from 5 hippocampi; smaller and shorter, 1-3 min, than spreading depression) -> saddle-node, not subcritical Hopf.
- Offset: logarithmic ISI scaling in all in vitro SLEs (n = 16 hippocampi), zebrafish (n = 2) and 20/24 (83%) human patients -> homoclinic bifurcation. Four patients had constant ISI (compatible with fold/Hopf or fold/fold-cycle classes). Low-Ca2+ SLEs (no synaptic transmission) still show DC shift and log scaling.
- Dominant class: fold/homoclinic ("square-wave burster"). Bistability between SN and homoclinic points; separatrix = seizure threshold; normal trajectories approaching the separatrix produce interictal/preictal spikes (number of preictal spikes scales with distance to bifurcation).
- Multiple routes to onset (experimentally validated in dual chamber, hippocampus held subthreshold with 0.4-0.6 mM Mg2+): (i) stimulation (septal train 10 s, 10 Hz, 170-230 µA) triggers SLE; same train fails for at least 10 min after a seizure (refractory period, n = 3) because the system is outside the bistable range; (ii) increased synaptic noise (raising K+ by 5 mM in the septum chamber) triggers SLE; (iii) osmolarity change (50 mM mannitol) triggers SLE without noise increase; subthreshold noise (+2 mM K+) and osmolarity (10 mM mannitol) are synergistic.
- Slow variable correlates: extracellular K+, pO2, NADH/FAD follow z during and after SLEs (time course and offset) but no measured variable drove the system to onset during the interictal period.
- Cell correlates: GABAergic interneurons fire during SWEs and enter depolarization block during fast discharges; glutamatergic input synchronized with fast discharges; mapping of ensembles to E/I populations is not one-to-one.

## Claims about criticality / dynamics and the evidence behind them
- Claim: seizures are a universal, conserved behaviour of neural systems whose onset/offset are invariant bifurcations; evidence: DC shift and log-ISI scaling across species/preparations (moderate n). Human DC shifts are not tested (AC recordings); only offset scaling is tested in humans.
- Claim: normal and ictal states coexist (bistability); seizures can be reached by many paths (slow drift of permittivity, stimulation, noise, osmolarity) - "many biophysical mechanisms, one dynamics".
- Interictal spikes as markers of position in state space, not necessarily drivers.
- Analogy-based models (sandpiles/SOC, Osorio pendula) are explicitly contrasted: they show multistability or scaling but do not produce time series fitted to data.
- Absence seizures are noted as a different case (Hopf onset without slow process in earlier models).

## Limitations and criticisms
- Stated: other seizure classes exist; biophysical identity of z unknown; correlates may be specific to the low-Mg2+ immature hippocampus; single-region analysis.
- Own: the immature (P5-7) hippocampus in low Mg2+ is far from adult human epilepsy; log-ISI fitting is sensitive to the choice of end point and to manual spike detection; comparison of models by visual and R2 criteria (no formal model selection with penalties described in main text); the SN-onset inference relies on DC recordings unavailable clinically; parameters fit "visually". Later work (Saggio 2020) found more variety of dynamotypes in humans.

## Relevance to this project
- Axes: Chaos/dynamics (bifurcations, timescales), Power (amplitude/frequency scaling at onset/offset), Synchrony.
- PPR: the photoparoxysmal response is a provoked, usually self-limited discharge that often outlasts or stops with the stimulus. The Epileptor framework suggests concrete, cheap checks on our IPS data: (1) at PPR onset, does amplitude/frequency appear abruptly (SN or subcritical Hopf) or grow from zero (supercritical Hopf/SNIC)? (2) at PPR offset (especially self-sustained PPRs after stimulus end), do inter-spike intervals of spike-wave complexes lengthen logarithmically (homoclinic) or stay constant? (3) refractoriness: is a second PPR harder to evoke shortly after a first one (outside bistable range), as in the 10-min refractory period here? Also: stimulation and noise are two separate routes to onset, which maps onto "IPS as periodic kicks" vs "IPS raising background synaptic drive".
- Caveats: our scalp EEG is AC-coupled (no DC shift observable), ~19 channels reconstructed from 5 ICA components, so spike timing is reliable only for large generalized discharges; PPRs are generalized spike-wave, closer to the absence-type dynamics the authors explicitly set aside.
- Code: no direct index in the repo; a small ISI-vs-time-to-end fitter (log vs linear vs sqrt) could go with the avalanche/event code in `avalanches_dynamics/`.

## Key equations / definitions
- Epileptor (signs as in the standard form; verify):
  - dx1/dt = y1 - f1(x1, x2) - z + I_rest1
  - dy1/dt = y0 - 5 x1^2 - y1
  - dz/dt = (1/τ0)(4(x1 - x0) - z)
  - dx2/dt = -y2 + x2 - x2^3 + I_rest2 + 0.002 g(x1) - 0.3(z - 3.5)
  - dy2/dt = (1/τ2)(-y2 + f2(x1, x2))
  - g(x1) = ∫_{t0}^{t} e^{-γ(t-τ)} x1(τ) dτ
  - f1 = x1^3 - 3 x1^2 if x1 < 0; (x2 - 0.6 (z - 4)^2) x1 if x1 ≥ 0
  - f2 = 0 if x2 < -0.25; 6 (x2 + 0.25) if x2 ≥ -0.25
  - initial conditions x1 = 0, y1 = -5, z = 3, x2 = 0, y2 = 0.
- Homoclinic offset: ISI ∝ -log(time to bifurcation) (ISI grows logarithmically as offset approaches).
- Taxonomy: class = onset bifurcation / offset bifurcation (16 classes).

## Related papers cited that we should know
- Izhikevich 2000 (Int J Bifurcat Chaos) - neural excitability, spiking and bursting; 16 burster classes.
- Kuznetsov 1998 - Elements of Applied Bifurcation Theory.
- Lopes da Silva et al. 2003 (Epilepsia; IEEE TBME) - dynamical diseases, bistability, routes to seizure.
- Kramer et al. 2012 (PNAS) - seizures self-terminate via a critical transition, slowing near offset.
- Cook et al. 2013 (Lancet Neurol) - NeuroVista seizure advisory system.
- Huberfeld et al. 2011 (Nat Neurosci) - preictal discharges in human slices.
- Stacey et al. 2011 - preictal states.
- Suffczynski et al. 2006; Stacey et al. 2011 - noise-initiated epileptiform activity in models.
- Wendling et al. 2002 (Eur J Neurosci) - physiological NMM for fast onset activity.
- Breakspear et al. 2006 (Cereb Cortex) - corticothalamic model of absence/generalized seizures.
- Marder & Taylor 2011 (Nat Neurosci) - many parameter sets, same function (degeneracy).
- Perucca et al. 2013 (Brain) - intracranial seizure onset patterns.
