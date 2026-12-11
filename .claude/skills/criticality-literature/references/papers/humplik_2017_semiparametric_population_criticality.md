# Probabilistic models for neural populations that naturally capture global coupling and criticality
- Jan Humplik, Gašper Tkačik, 2017, PLoS Comput Biol 13(9):e1005763. DOI: 10.1371/journal.pcbi.1005763
- Source: open-access PDF via Undermind (cite key Hum17)
- Type: method / model (maximum-entropy statistics) + retinal data
- Read: full (26 pages) via Undermind full-text reader
- Reading list: Wilting & Priesemann 2019, ref #36

## Question
Can energy-based population models with a learned monotone nonlinearity V(E) efficiently capture global coupling and "thermodynamic" criticality signatures, and does V map onto a latent variable?

## Data and methods
- Salamander retina: 160 ganglion cells, 297 repeats of a 19-s natural movie; binary words, 20-ms bins (1 if ≥ 1 spike). Subpopulations 40-140 neurons (5 random draws); 60 repeats held out. Two more datasets: 120 cells (checkerboard), 111 cells (full-field flicker).
- Models: pairwise (Ising), K-pairwise, semiparametric independent and semiparametric pairwise p(s) ∝ exp[−V(E(s))]. Persistent contrastive divergence; V piecewise with 20 bins; likelihood via annealed importance sampling (10⁴ intermediate distributions); density of states via Wang-Landau; latent-variable density on [0,5], 400 bins.
- Evaluation: held-out log-likelihood, single-neuron prediction; bootstrap error bars. No p-values or surrogates.

## Main results
- Semiparametric pairwise model beats pairwise and K-pairwise in held-out likelihood, more so as N grows; also best single-neuron prediction; reproduces covariances and third moments.
- Learned V is concave and approaches log density of states as N grows — the expected signature of a critical (Zipf-like) population.
- Inferred latent variable h is bimodal (modes ~0.7 and ~1.3): "silent" vs "active" population states.

## Claims about criticality / dynamics and the evidence behind them
Criticality is defined statistically: the standard deviation of log p_N(s)/N does not vanish as N → ∞ (Zipf law). The models capture it efficiently, and the signature can be produced by a single fluctuating latent variable (global gain). Authors explicitly do not claim a mechanism or that the signatures are non-trivial.

## Limitations and criticisms
- Authors: criticality requires extrapolation in N; latent variable is only an effective description; stationary model discards temporal information; latent entropy growth may reflect limited model capacity.
- Own: this is "thermodynamic" (statistical) criticality, a different concept from dynamical criticality of avalanches/branching (Wilting & Priesemann stress the distinction). Shows how a latent common input generates Zipf-like criticality — a null-model argument (see Schwab 2014, Aitchison 2016, Priesemann & Shriki 2018).

## Relevance to this project
- Conceptual only: keep "statistical criticality" (Zipf, specific heat) separate from avalanche/branching criticality in the thesis.
- Warning for EEG: a slowly varying common drive (arousal, photic stimulation, alpha state switching) can produce critical-looking statistics; a two-state latent variable is a natural null for our IPS on/off blocks.
- Not applicable to 19-channel scalp EEG as such (needs many binary units).

## Key equations / definitions
- Pairwise: p(s) = Z⁻¹ exp(Σ J_ij s_i s_j). Semiparametric: p(s) = exp[−V(E(s;α))]/Z.
- Criticality: σ(log p_N(s))/N ↛ 0 as N → ∞. Critical large-N limit: V(E) ≈ log ρ(E).
- Latent mixture: e^{−V(E)}/Z = ∫ q(h) e^{−hE}/Z(h) dh.

## Related papers cited that we should know
- Mora & Bialek 2011 — are biological systems poised at criticality (note mora_2011).
- Tkačik et al. 2014, 2015 — K-pairwise models; thermodynamic signatures in retina.
- Schwab, Nemenman & Mehta 2014; Aitchison, Corradi & Latham 2016 — Zipf from latent variables without fine-tuning.
- Macke, Opper & Bethge 2011 — common input explains higher-order correlations.
