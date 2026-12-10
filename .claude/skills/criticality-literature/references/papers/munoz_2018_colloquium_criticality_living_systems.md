# Colloquium: Criticality and dynamical scaling in living systems
- Miguel A. Muñoz, 2018, Reviews of Modern Physics 90(3): 031001 (30 pp). DOI: 10.1103/RevModPhys.90.031001. Drive: https://drive.google.com/file/d/1E8T2D8G-7UBa618Cy_0dafizfabIQzqe/view
- Type: review
- Read: full main text, Appendices A-D and footnotes; reference list (~25 pages) only skimmed.

## Question
Is criticality (operation near a continuous phase transition) a general organizing principle of living systems? The review sets definitions (critical, quasicritical, SOC, generic scale invariance, statistical criticality), lists the claimed functional advantages, and critically examines empirical evidence in neural systems, gene regulatory networks, cell collectives and collective animal motion.

## Data and methods
Review; no new data. Pedagogical core is the contact process (activity propagation with an absorbing phase):
- Mean field: dρ/dt = (λ−1)ρ − λρ², critical point λc = 1; ρst = 1 − 1/λ in active phase; in absorbing phase ρ(t) ~ exp(−δt) (characteristic time ~ 1/δ, "critical slowing down"); at λc, ρ(t) ~ t^−1; susceptibility Ξ ~ δ^−1.
- With demographic noise (√ρ η(t), variance (λ+1)/N) avalanches at criticality: P(S) ~ S^−3/2, F(T) ~ T^−2 (mean-field / Galton-Watson branching exponents).
- Finite-size scaling P(S;N) ~ S^−τ G(S/N): collapse of P·S^τ vs S/N; in finite systems use the peak of susceptibility/correlation length (or the Widom line under external drive) as a proxy for criticality.
- Dynamic range Δ = 10 log10[h(ρ=0.9)/h(ρ=0.1)] (Kinouchi & Copelli 2006), peaks at λc.
- Hopf normal form for hair cells: at the bifurcation response R = F^(1/3), gain R/F = F^(−2/3) diverges for small F.
- Maximum-entropy (Ising) models P(s) = Z^−1 exp(Σ Jij si sj + Σ hi si), with a fictitious inverse temperature β; "statistical criticality" when the specific-heat peak sits at βc ≈ 1.

## Main results (of the review)
- Neural avalanches (Beggs & Plenz 2003 onward): τ ≈ 3/2 (size), α ≈ 2 (duration), finite-size scaling, shape collapse and the exponent relation verified (Friedman et al. 2012), seen from spikes to LFP, EEG, ECoG, MEG and fMRI. Reshuffled data give exponential distributions.
- Five caveats for avalanches, stated explicitly: (i) thresholding can create spurious exponents and inter-avalanche correlations (Laurson 2009, Font-Clos 2015, Janićević 2016), although Petermann 2009 found threshold-invariant exponents in LFP; (ii) time bin: exponents depend on Δt, and the mean-field values are recovered when Δt = mean inter-event interval, but this "needs mathematical clarification"; (iii) subsampling (Priesemann 2009/2013/2014): data better fit slightly subcritical driven dynamics; (iv) limited range: at most 2-3 decades; (v) non-critical generative explanations (Bédard 2006, Touboul & Destexhe 2010, 2017).
- Other neural signatures: edge of synchronization (Yang et al. 2012: synchrony variability maximal and avalanches scale-free at E/I balance; di Santo et al. 2018: if cortex is critical it should be at a synchronization transition); edge of global stability (ECoG eigenvalues hovering at instability in wake, more stable in anesthesia; Solovey 2012, Alonso 2014); edge of percolation in fMRI (Tagliazucchi 2012); statistical criticality of retinal populations (Tkačik 2013-2015); whole-brain models reproduce resting-state FC only near criticality (Haimovici 2013 etc.).
- Loss of criticality signatures in seizures (Meisel 2012), sleep deprivation (Meisel 2013), tasks, anesthesia, deep sleep, and under pharmacological E/I imbalance (supercritical large avalanches; Beggs & Plenz 2003, Shew 2009 dynamic range).
- Models: SOC via synaptic depression (Levina et al. 2007) needs conservative dynamics and infinite time-scale separation; with realistic leaks the system is self-organized quasicritical (hovers around λc). Millman et al. 2010 avalanches are explained by neutral dynamics (Martinello 2017), not criticality, and are not scale-free when measured with time bins. Stochastic amplification of fluctuations (Benayoun 2010) does not reproduce exponents (di Santo 2018b).
- Overall verdict: "there is not a fully convincing proof ... we still do not have a 'smoking gun'" for neural, genetic or collective-motion systems.

## Claims about criticality / dynamics and the evidence behind them
- Claim: criticality gives maximal sensitivity, dynamic range, correlation length, repertoire, information transmission and computational capacity (edge of chaos, reservoir computing). Evidence mostly from models; empirical support from Shew 2009/2015 and Gautam 2015 (dynamic range).
- Claim: brain may sit not at a point but in an extended Griffiths phase (generic scale invariance from hierarchical-modular structural heterogeneity, Moretti & Muñoz 2013), so exact tuning may be unnecessary.
- Distinctions useful for us: activity-propagation (absorbing-state, branching) criticality vs synchronization criticality vs edge of chaos/stability vs percolation vs thermodynamic/statistical criticality; SOC vs self-organized quasicriticality vs adaptive criticality; critical point vs Griffiths phase vs neutral dynamics.

## Limitations and criticisms
- Author's own: (1) biological systems are finite, so finite-size analyses are needed; (2) the two phases that criticality separates must be identified, ideally by experimentally pushing the system to both sides; (3) epistemological "tautology" objection: feature-rich multi-scale data will always be best fit by a model near its critical point, because only there does the model produce multi-scale structure.
- Statistical criticality can arise from marginalising latent common inputs (Schwab, Nemenman & Mehta 2014; Aitchison, Corradi & Latham 2016) or from the inference procedure itself (Mastromatteo & Marsili 2011).
- Own comments: the review is written by a proponent (Granada group) and gives most room to its own theory (Griffiths phases, neutral avalanches, synchronization criticality). It does not discuss branching-ratio estimators (MR estimator) or crackling-noise exponent relations in quantitative detail, nor EEG-specific problems (volume conduction).

## Relevance to this project
- Avalanche axis (`avalanche_criticality/`): the five caveats are a checklist for our pipeline. Thresholding in `binarization.binarize`/`divergence_threshold`; time bin in `iei.robust_iei` and `branching_ratio.branching_ratio_sweep` (we should report exponent dependence on Δt, as the review says Δt = mean IEI is a convention, not a theorem); limited range (our ~19 channels limit sizes to < 2 decades, so `power_law.power_law_range`/`compare_all_distributions` must be interpreted cautiously); subsampling is extreme with 19 scalp electrodes or 5 ICA components. Finite-size scaling is the test the review insists on: we can partially emulate it by varying the number of channels/components used to define avalanches.
- Synchrony axis (`synchrony_criticality/kuramoto.py`, `metastability`): the "edge of synchronization" section supports using synchrony variability (metastability) as a criticality marker and motivates checking co-occurrence with scale-free avalanches (di Santo 2018).
- Chaos axis (`edge_of_chaos/chaos_indexes.py`): edge of global stability (Solovey/Alonso leading eigenvalue) is close in spirit to `compute_lyapunov_exponent(method="dahmen")`; review distinguishes it from avalanche criticality.
- Datasets: the review's "deviation from criticality in pathology" section (seizures lose criticality, E/I imbalance gives supercritical avalanches) is the theoretical motivation for PS vs NPS under IPS; anesthesia/deep sleep findings are the motivation for comparing ayahuasca vs placebo. But the "both phases must be identified" requirement means we should show a direction of deviation (sub vs supercritical), not only a change of exponent.

## Key equations / definitions
- Contact process mean field: dρ/dt = (λ−1)ρ − λρ², λc = 1.
- Finite-size scaling: P(S;N) = S^−τ G(S/N).
- Dynamic range: Δ = 10 log10[h0.9/h0.1].
- Hopf: dφ/dt = (a + iω)φ − |φ|²φ; at a = 0, R = F^(1/3).
- Griffiths phase: extended region of critical-like behaviour due to quenched disorder.
- Neutral dynamics: a "species" of activity with no net growth gives scale-free avalanches without criticality.

## Related papers cited that we should know
- Beggs & Plenz 2003: original LFP avalanches, τ ≈ 3/2.
- Petermann et al. 2009: avalanches in awake monkeys, threshold-invariant exponents.
- Friedman et al. 2012: shape collapse and exponent relation in cultures.
- Priesemann et al. 2009, 2013, 2014: subsampling; slightly subcritical driven dynamics.
- Touboul & Destexhe 2010, 2017: power laws from non-critical processes.
- Martinello et al. 2017: neutral theory of avalanches.
- di Santo et al. 2018a (PNAS): Landau-Ginzburg theory, synchronization criticality.
- Yang et al. 2012: maximal synchrony variability at E/I balance.
- Shew et al. 2009; Gautam et al. 2015: dynamic range maximal at balance.
- Kinouchi & Copelli 2006: dynamic range peaks at criticality.
- Bonachela & Muñoz 2009; Bonachela et al. 2010: self-organized quasicriticality, limits of SOC models.
- Levina, Herrmann & Geisel 2007: SOC by synaptic depression.
- Millman et al. 2010: up/down-state model with avalanches.
- Moretti & Muñoz 2013: Griffiths phases in hierarchical-modular networks.
- Tagliazucchi et al. 2012: fMRI point process and percolation.
- Solovey et al. 2012; Alonso et al. 2014: ECoG eigenvalues at edge of stability, loss under anesthesia.
- Meisel et al. 2012, 2013: loss of criticality in seizures and sleep deprivation.
- Tkačik et al. 2013-2015; Mora & Bialek 2011: statistical criticality.
- Schwab, Nemenman & Mehta 2014; Aitchison, Corradi & Latham 2016: Zipf/criticality from latent variables.
- Laurson et al. 2009; Font-Clos et al. 2015; Janićević et al. 2016: thresholding artefacts.
- Benayoun et al. 2010: stochastic amplification of fluctuations.
- Markram et al. 2015: Blue Brain model at edge of synchrony transition.
