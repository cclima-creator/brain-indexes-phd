# Artificial intelligence as a surrogate brain: bridging neural dynamical models and data
- Authors: Yinuo Zhang, Demao Liu, Zhichao Liang (equal contribution), Jiani Cheng, Kexin Lou, Jinqiao Duan, Ting Gao, Bin Hu, Quanying Liu. 2026 (advance access 25 Oct 2025), National Science Review 13: nwaf457. DOI 10.1093/nsr/nwaf457
- Drive: https://drive.google.com/file/d/1Mx-RouOH_5Hy_2cQqdCsuDe0PELFqpi6/view
- Type: review (with a small benchmark in the online supplement)
- Read: full main text and figure captions; reference list skimmed; online supplementary material (benchmark details, Fig. S1, mathematical definitions of well-posedness) not in the file.

## Question
How should data-driven ("surrogate brain") models of whole-brain dynamics be built, fitted (inverse problem), evaluated and used, and how do white-box (mechanistic), black-box (deep learning) and gray-box (hybrid) models compare?

## Data and methods
- Framework: latent state x_t with dynamics dx/dt = F_theta(x, u) + xi and observation y = h_phi(x) + eta. The review then sets h to identity (y = x), i.e. it ignores the forward/observation model (important for EEG, where h is the lead field).
- White-box: HH, IF/LIF, neural masses (Wilson-Cowan, Jansen-Rit, Epileptor, Larter-Breakspear), neural fields, brain network models with delays (TVB, BrainPy, neurolib).
- Black-box: MLP on fMRI (Luo et al. 2025), WaveNet EEG forecasting in theta/alpha (Pankka et al. 2025), VAEs, LFADS, neural ODEs, RNNs, deep Koopman models (linearisation in lifted space), EEG/iEEG foundation models (Brant, LaBraM, Neuro-GPT, NeuroLM, BrainWave, BrainLM). Distinction stressed: foundation models are population-level; a surrogate brain must be individually calibrated.
- Gray-box: dendritic PLRNN (Brenner et al.), E-I (Dale) RNNs (Song et al. 2016), low-rank RNNs, SNNs, PINNs, Hamiltonian/Lagrangian networks; Sip et al. 2023 combining variational inference with a learned network model.
- Inverse problem: Bayesian (MCMC, neural density estimators, variational inference) vs deterministic regularised optimisation (Table 1 of optimisers). Well-posedness (existence, uniqueness, stability; Hadamard), condition number, numerical checks (multiple initialisations, noise perturbation, sensitivity analysis). Regularisation: L1, L2, smoothness, total variation, anatomical (DTI) and functional priors, physics residuals, early stopping, dropout etc.
- Evaluation: point-wise (MSE, R2), distributional (KL, Wasserstein, Hellinger), dynamical/topological (largest Lyapunov exponent, correlation/fractal dimension, persistent homology), neuroscientific (spatio-temporal patterns, spectra, static and dynamic FC, decoding, clinical outcome such as overlap with resected zone). Fig. 4 example with a stochastic Jansen-Rit model: one surrogate has lower RMSE but the other better KL and relative correlation dimension.
- Applications: parameter and bifurcation analysis, energy/quasi-potential landscapes (Ye et al. 2023: three coexisting working-memory attractors), linear state-space models x(t+1) = A x(t) + B u(t), virtual perturbation (E/I ratio, coupling), Virtual Epileptic Patient (Jirsa et al. 2023; Wang et al. 2023), model-guided closed-loop stimulation (where, when, how; Koopman-based control for epilepsy; Ott-Antonsen reductions).

## Main results
- Review; no new empirical results in the main text. Benchmark (supplement): dend-PLRNN, E-I RNN and low-rank RNN show distinct performance profiles; with 10 metrics, "different metrics can yield markedly different evaluations of the same model" (Fig. S1, not read).
- Main messages: pointwise error is a poor criterion for chaotic/high-dimensional systems; evaluate invariant (distributional, geometric, dynamical) properties; black-box parameters need not be unique, so evaluate prediction, robustness and generalisation instead; surrogates trained only on rest are unreliable for out-of-distribution interventions (need OOD detection and uncertainty quantification).

## Claims about criticality / dynamics and the evidence behind them
- States that the brain "is often hypothesized to operate at the edge of chaos" and proposes the maximal Lyapunov exponent and fractal dimension as validation metrics for surrogates (citing O'Byrne & Jerbi 2022 and Morales & Muñoz 2021). This is a citation, not evidence; the review does not discuss the null models or critiques of criticality.
- Claims surrogates enable "counterfactual" and "virtual perturbation" experiments; evidence is from cited studies (e.g. Luo et al. 2025 effective connectivity by perturbing a surrogate), and the authors themselves warn that responses outside the training distribution are not validated.

## Limitations and criticisms
- Authors: multi-scale integration unresolved; limited individual data and overfitting; interpretability vs capacity trade-off; explainability tools are correlational; OOD reliability; ethics/privacy.
- Own: setting y = x removes the central EEG issue (volume conduction / lead field, reference); for scalp EEG an identity observation model means the surrogate learns mixed sensor dynamics, not source dynamics. The review is broad and largely descriptive; no quantitative comparison across methods in the main text; Lyapunov exponents and correlation dimension estimated from learned models inherit the estimation problems known for short noisy data, which are not discussed.

## Relevance to this project
- Axis: Chaos/edge of chaos (Lyapunov exponents, dimension) and method background for `avalanches_dynamics/state_space.py` and `avalanches_dynamics/transitions.py`.
- Evaluation advice we should adopt: when comparing conditions with model-based indices (e.g. a fitted linear VAR/state-space model, or a neural mass fit), check invariant measures (spectra, FC, distribution distances, Lyapunov/dimension) rather than one-step prediction error alone; report several metrics because they disagree.
- Photosensitive dataset: the "where/when/how" stimulation framing maps onto IPS: the flash is an input u_t, so a fitted input-driven model x(t+1) = A x(t) + B u(t) (linear) or a Koopman/VAR model with exogenous input could quantify how close PS vs NPS dynamics are to instability (eigenvalues of A, i.e. distance to criticality) and how strongly the photic input is amplified (B, transfer function). Caveats: ~19 channels after 5-ICA-component reconstruction give an effective rank of ~5, so A is poorly identifiable beyond a 5-dimensional subspace (fit in ICA/PCA space); limited epochs per frequency risk overfitting; use leave-one-subject-out validation as the review recommends.
- Ayahuasca/psychedelics: no direct content. Possible use: a surrogate (VAR or low-rank RNN) fitted per subject and condition, then compare the eigenvalue spectrum / largest Lyapunov exponent of the learned dynamics between ayahuasca and placebo, as an alternative to signal-level chaos indices (`compute_lyapunov_exponent`, `compute_01_chaos_test` in `edge_of_chaos/chaos_indexes.py`). Requires a clear null (surrogate fitted to phase-randomised data) to show that the learned "chaos" is not imposed by architecture and noise.
- Avoid: deep black-box models on our data size; claiming mechanism from good fit (non-uniqueness emphasised by the review).

## Key equations / definitions
- dx/dt = F_theta(x, u) + xi; y = h_phi(x) + eta.
- Brain network model: dx_i/dt = f(x_i) + sum_j g(G_ij, x_i, x_j(t - D_ij)) + xi_i.
- Regularised inverse problem: theta_hat = argmin_theta { d(F_theta(x), dx/dt) + lambda R(theta) }.
- Condition number cond(K) = ||K|| ||K^-1|| (ratio of extreme singular values).

## Related papers cited that we should know
- Pandarinath et al. 2018 (Nat Methods): LFADS.
- Brenner et al. (ICML, PMLR 162): tractable dendritic RNNs for reconstructing nonlinear dynamical systems.
- Song, Yang & Wang 2016 (PLoS Comput Biol): excitatory-inhibitory RNNs.
- Luo et al. 2025 (Nat Methods): effective connectivity by virtually perturbing a surrogate brain.
- Pankka et al. 2025 (Neural Comput): probabilistic deep-learning EEG forecasting.
- Sip et al. 2023 (Sci Adv): data-driven network model of regional differences in resting fMRI.
- Jirsa et al. 2023 (Lancet Neurol) and Wang et al. 2023 (Sci Transl Med): virtual epileptic patient / personalised models.
- Liang et al. (IEEE JBHI): online Koopman operator for closed-loop stimulation in epilepsy.
- Ye, Feng & Li 2023 (PLoS Comput Biol): energy landscape and transition paths for working memory.
- O'Byrne & Jerbi 2022 (Trends Neurosci): How critical is brain criticality?
- Morales & Muñoz 2021 (Biology): optimal input representation at the edge of chaos.
- Ableidinger, Buckwar & Hinterleitner 2017 (J Math Neurosci): stochastic Jansen-Rit model.
