# The Cortex and the Critical Point: Understanding the Power of Emergence
- Authors, year, venue: John M. Beggs, 2022, The MIT Press (Cambridge, MA). Open access, CC BY-NC-ND. ISBN 9780262544030 (paperback); LCCN 2021046107. No DOI was found in the text that was returned.
- Drive: https://drive.google.com/file/d/1L93WlAngaaZTS97zf0eRbEFQ8v8KFbir/view
- Type: book (introductory monograph written by a proponent)
- Read: **partial**. The Drive text extraction (about 194k characters) stops at **p. 69, in the middle of chapter 3, section "Objections to These Signatures of Criticality"**. It ends mid-argument, while Beggs is replying to Destexhe & Touboul (2021) on Ornstein-Uhlenbeck processes and "degrees of freedom". **Not read:** the rest of ch. 3; ch. 4 Optimality (p. 73); ch. 5 Universality (p. 93); ch. 6 Homeostasis and Health (p. 109); ch. 7 Quasicriticality (p. 131); ch. 8 Cortex (p. 145); ch. 9 Epilogue (p. 163); Appendix (p. 169, which holds the derivations of the exponent relation, LRTC/DFA and power-law fitting); Notes; References. The notes for those chapters below come only from the author's own chapter overview in the Introduction. The book is open access on direct.mit.edu, so the full PDF can be re-read from there.

## Question
Does the cortex operate near a critical phase transition point, and what would follow from that? Beggs's working definition of the criticality hypothesis: a network of neurons that interacts collectively near a critical phase transition point "simultaneously optimizes multiple information processing functions" (ch. 1). The book is also meant to explain to non-physicists how the early "power laws are not enough" objections were answered.

## Structure and chapter-by-chapter notes

### Introduction (read)
- **Argument.** There are three ways activity can propagate: damped, amplified (ending in seizure), or critical (input strength is preserved). Being near the critical point optimises information transmission, storage, computation and sensitivity. Development brings the brain to the critical point through sprouting and pruning (Tetzlaff 2010; Stewart & Plenz 2008). Homeostasis keeps it there. Sleep deprivation pushes it toward over-amplification and sleep restores it (Meisel 2013; Ma 2019).
- **Positioning.** The book is not a comprehensive review; for that it points to Plenz & Niebur 2014 and Tomen, Herrmann & Ernst 2019. It deliberately uses a single model (the critical branching model) and mostly spike data.
- **Arguments against, as framed here.** The lack of consensus comes from early over-reliance on power laws, which are "necessary, but not sufficient". Beggs says the field answered with better methods that are poorly explained, and the book sets out to explain them.
- **Author's own contributions (self-described):** Beggs & Plenz 2003; the critical branching model (Haldeman & Beggs 2005); the exponent relation as a signature (Friedman et al. 2012); quasicriticality (Williams-Garcia 2014; Fosque 2021).

### Ch. 1 The Main Idea (read)
- **Argument.** A toy network of binary neurons. With weak connections (fewer than one descendant per active neuron) activity dies out. With strong connections (about 2 descendants) it saturates. With medium connections (exactly 1) it is critical. The critical setting maximises a "guessing game" measure of information transmission, the reach of information through layers, and the lifetime of information. Information decays as a power law in time, I(T) ∝ T^−α. Cascade sizes follow P(S) ∝ S^−τ with τ = 1.5 (example: 1,000 cascades of size 1, about 32 of size 10, 1 of size 100, from more than 24,000 activations). The phase transition separates an inactive phase from an active phase. In larger networks the information peak gets sharper.
- **Evidence reviewed.**
  1. Linkenkaer-Hansen et al. 2001: MEG alpha (8–12 Hz) amplitude autocorrelation decays as a power law in 10 subjects (r² > 0.97, eyes open and eyes closed). Shuffled data show no correlation.
  2. Worrell et al. 2002: interictal hippocampal depth recordings in 7 epilepsy patients, 5 h each. Energy (amplitude squared) is power-law distributed with slope about −1.9, but each patient has a different exponent, so there is no single universal exponent.
  3. Beggs & Plenz 2003: rat cortical cultures and acute slices on 60-electrode arrays, 10 h recordings. Events are nLFPs beyond −3 SD. Bin Δt = 4 ms, matched to the mean inter-electrode propagation time. An avalanche is a run of consecutive active bins bracketed by empty bins. Size exponent −1.5. Duration exponent about −2, with an exponential cutoff. σ = 1.04 ± 0.19 over 7 slice networks. Controls: shuffled data give no power law; deleting every other electrode or half the electrodes leaves the distribution shape unchanged; the same exponents appear in cultures and acute slices; size measured as electrode count or as summed amplitude gives the same law; picrotoxin destroys the power law and it recovers after washout. A feed-forward model has maximal mutual information near σ = 1. The peak sits slightly above 1 in small networks and moves toward 1 as the network grows.
- **Limitations Beggs states for the 2003 study.** nLFPs are not single units; 60 channels; subsampling (Levina & Priesemann 2017); in vitro with no behaviour.
- **Arguments against, and Beggs's replies.**
  - "If it is found everywhere it is trivial." Reply: the wings analogy.
  - "The brain must sit somewhere in the middle anyway." Reply: the critical regime is narrow. Shuffling, and spike jitter of only 20 ms, destroy the signatures (Friedman 2012). Drugs (Beggs & Plenz 2003; Ponce-Alvarez 2018) and stimulus intensity (Shew 2015) move the network away from it. Only visual areas of turtle cortex are near-critical during visual stimulation (Shew 2015).
  - "Power laws do not prove criticality" (Mitzenmacher 2004; Reed & Hughes 2002, sums of exponentials; Beggs & Timme 2012, fragmentation). Reply: newer methods (Friedman 2012; Wilting & Priesemann 2018), some of which critics accepted (Touboul & Destexhe 2017, "but now see Destexhe & Touboul 2021"). Rigorous fits show power laws in many datasets (Clauset 2009; Yu 2014).
  - Remaining open criticisms, listed by Beggs himself: behavioural relevance (Fagerholm 2015) and critical vs slightly subcritical (Wilting & Priesemann 2019a).
- **Methods introduced.** Avalanche definition, branching ratio as mean descendants per ancestor, power-law exponent, and LRTC via autocorrelation (details deferred to the appendix, which was not read).

### Ch. 2 Emergent Phenomena (read)
- **Argument.** Emergence (starling murmurations with correlation length of flock size, Cavagna 2010; the stadium wave) is lost when a system is taken apart. Methodological reductionism misses it, and downward causation is discussed. The chapter lists 7 properties of emergent phenomena. Brain examples: travelling waves (Rubino 2006; Muller 2014/2018), spiral waves (Huang 2010), pulses in slices (Wu 1999), synchrony, oscillations, and repeating spike sequences (Hahnloser 2002).
- **Model.** A 21×21 sheet of binary neurons. Parameters: threshold (1–6), refractory period (1–7), connection radius (1 to 3 units, giving 4 to 28 inputs), spontaneous firing probability (0.01–0.03), random or nearest-neighbour wiring. The phase table (radius 3, p = 0.02) has "ordered" (periodic) activity at low threshold, "disordered" (random) activity at high threshold, and "complex" activity only at threshold 4 with refractory period ≥ 4, i.e. at the border. This is likened to Brunel 2000 (SR / SI / AI states) and Keane & Gong 2015. The Game of Life is used as an example of maximal emergent complexity at the edge between extinction and chaos (Nordfalk & Alstrøm 1996). Beggs notes that such structures are noise-intolerant and unlikely to exist literally in cortex.
- **Methods prescribed for studying emergence (useful checklist).** (1) Record many interacting parts. (2) Sample at the natural spatio-temporal scale: about 1 ms resolution and 100–200 µm neighbour distances; subsampling in time lumps independent events together. (3) Identify connectivity. (4) Manipulate interactions (E/I balance, neuromodulators, states). (5) Build a phase diagram. (6) Track where the system sits in the phase diagram and whether it returns there after perturbation (homeostasis). (7) Look for causes at multiple scales.
- **Arguments against.** None specific. The chapter is conceptual, and "complexity at the transition" is shown only in toy models.

### Ch. 3 The Critical Point (read up to p. 69)
- **Argument.** The chapter uses a non-equilibrium branching model, chosen because cortex is constantly driven. Nodes are binary with probabilistic directed links and no threshold. σ_construct is the sum of outgoing transmission probabilities. Drive is P_spont ≈ 10^−5.
- **Six signatures of the critical point:**
  1. The empirical branching ratio is about 1.
  2. A control parameter (σ, not the amount of drive) tunes the system between phases.
  3. An order parameter (density of active sites ρ) distinguishes the phases. In the branching model this is a continuous (second-order) transition. Discontinuous transitions are an open alternative (Millman 2010; Martinello 2017; Scarpetta 2018).
  4. Several power laws appear.
  5. The exponent relation holds: (α − 1)/(τ − 1) = γ, where τ is the size exponent, α the duration exponent and γ the ⟨S⟩(T) exponent. Example from a 128-neuron model with σ = 1: τ = 1.46, α = 1.61, γ_fit about 1.33, and (1.61 − 1)/(1.46 − 1) = 1.33. Models at σ = 0.75 or 1.25 give curved distributions and fail the relation.
  6. Shape collapse: the mean temporal profile rescaled by T^(γ−1) collapses onto a universal scaling function (an inverted parabola for the branching model).
  A sharp peak in information-processing functions (ch. 4) is mentioned as a seventh signature.
- **Note on the branching-ratio estimator.** Strong spontaneous drive lowers the measured σ, because isolated events have no descendants. The naive descendants/ancestors estimator is replaced by the multistep-regression (MR) estimator (Wilting & Priesemann 2018; Spitzner 2020).
- **Evidence (in vitro spikes, organotypic cultures, 512-electrode array, sampling ≥ 10 kHz, 1.2 ms frames, about 310 ± 20 neurons per culture, 1 h to more than 7 h recordings).**
  - σ, MR estimator, in vivo spikes: σ = 0.9875 ± 0.0105 (monkey n = 8, cat n = 1, rat n = 5; Wilting & Priesemann 2019b). Beggs's slice culture: σ = 0.9971.
  - Dissociated cultures (n = 36, measured repeatedly over weeks; Timme 2016b): the naive estimator gives a median of about 0.65 (broad distribution). The MR estimator gives a sharp peak just below 1. DNQX or muscimol bring σ to about 0.5, and so does shuffling.
  - **Beggs's interpretation:** values are almost always slightly below 1. Of the possible explanations (too few neurons, noise, or a genuine finding), he favours the genuine one: cortex is near-critical but slightly subcritical (Priesemann 2014; Wilting & Priesemann 2019b; quasicriticality, Williams-Garcia 2014). He argues that this does not undermine the book's thesis.
  - Phases: slice cultures show downward-curved (subcritical), straight, and upward-curved (supercritical, with a dip and bump) size distributions. The text attributes the subcritical case to muscimol and the supercritical case to bicuculline; the words "enhance (e.g., muscimol) or reduce (e.g., bicuculline) inhibition" are as printed. Untreated slices are near-critical on average (Friedman 2012). A similar continuum is seen in rat S1 in vivo (Gautam 2015).
  - Exponent relation, single culture (Friedman 2012): τ ≈ 1.58 ± 0.03, α ≈ 1.77 ± 0.05, γ_fit ≈ 1.338 ± 0.004, and predicted γ = 1.33. Across 13 cultures the points lie on a line with γ = 1.31 ± 0.04 (a plot first used by Shew 2015, turtle). Also replicated in rat V1 in vivo (Ma 2019) and freely moving mice (Fontenele 2019). Note that **γ ≈ 1.3, not 2**: the mean-field value is not observed.
  - Shape collapse: avalanches of 65, 85 and 105 ms collapse (Friedman 2012). Replicated in rat spikes in vivo (Ma 2019) and monkey LFP (Miller, Yu & Plenz 2019).
- **Arguments against criticality discussed (pp. 67–69), and replies.**
  1. *Distributions often fail rigorous power-law tests.* Reply: when fitted properly (Clauset-type likelihood-ratio tests; Yu 2014; Bellay 2015; Shew 2015; Timme 2016; Ponce-Alvarez 2018; toolboxes Alstott 2014 and Marshall 2016), power laws win. Beggs admits this depends on cognitive state (Hahn 2017) and on data type and binning (Priesemann 2014).
  2. *Non-critical mechanisms make power laws* (e.g. a mixture of exponential decays with widely different time constants, from ms synaptic currents to days of protein turnover; Fusi 2005; Gal 2010). Reply: such power laws show no phase transition. They resist manipulation and do not give the curved–straight–curved continuum. A tunable transition plus multiple power laws satisfying the exponent relation is "excellent evidence" (Beggs & Timme 2012).
  3. *Very simple models reproduce all the signatures:* Destexhe & Touboul 2021 show that an Ornstein–Uhlenbeck process satisfies the exponent relation and shape collapse. Reply (cut off by the extraction): a degrees-of-freedom argument. An OU process has one degree of freedom (noise / restoring-force ratio), while neural networks have many, so the same power laws can come from different mechanisms (dynamical systems vs statistical mechanics). **The end of this reply was not read.**

### Ch. 4–9 and Appendix (NOT read; content only from the author's overview in the Introduction)
- Ch. 4 Optimality: scale-free properties give optimal information transmission, storage, dynamic range, sensitivity and computational power. A sharp peak at the critical point is treated as a further signature, and larger networks give sharper peaks.
- Ch. 5 Universality: simple models apply across species and scales, which explains why τ = 1.5 for this model class.
- Ch. 6 Homeostasis and Health: homeostatic regulation of near-criticality; departures from it are linked to neurological disorders (epilepsy and supercriticality, with David Hsu).
- Ch. 7 Quasicriticality: a driven brain cannot be exactly critical. Quasicriticality is set against competing theories as "not yet resolved" (Williams-Garcia 2014; Fosque 2021).
- Ch. 8 Cortex: how near-criticality amplified intelligence, and what "near" means.
- Ch. 9 Epilogue: known and unknown.
- Appendix: derivations of the exponent relation and the scaling function, LRTC measurement, power-law fitting, exercise code and datasets (CRCNS hc-8 and ssc-3).

## Claims about criticality and the evidence behind them
| Claim | Measured | Method | Null / control | Strongest objection, and whether the book answers it (pages read) |
|---|---|---|---|---|
| Cortex is near-critical | spikes in vitro, plus a few in vivo studies | τ, α, γ, exponent relation, shape collapse, σ | shuffle, 20 ms jitter, drugs | Destexhe & Touboul 2021 (OU process gives the same signatures). Answer only partly read (degrees-of-freedom argument). Latent-variable / common-drive models (Priesemann & Shriki 2018; Touboul & Destexhe 2017) are not explicitly discussed in the pages read. |
| Slightly subcritical, not critical | σ by the MR estimator | Wilting & Priesemann 2018 | DNQX, muscimol | Fully conceded: "close to, but slightly below". |
| A real phase transition exists | size-distribution shape under drugs | pharmacological tuning | — | The continuum shown is curved / straight / curved. It does not demonstrate scaling of an order parameter in vivo. |
| Power laws are real | sizes, durations | Clauset LR tests (cited) | lognormal etc. | State- and binning-dependence (Priesemann 2014; Hahn 2017) is acknowledged. |
| Information is optimal at criticality | models | MI in feed-forward networks | — | Shown only in models; evidence in data deferred to ch. 4 (not read). |

## Limitations and criticisms
- **Stated by the author:** introductory and selective (one model, spike data); early work relied too heavily on power laws; subsampling; in vitro preparations; the open question of critical vs subcritical.
- **My own (in the pages read):**
  - The six signatures are presented as jointly diagnostic. But exponent relation and shape collapse can be satisfied by non-critical stochastic processes (Destexhe & Touboul 2021), and power laws by latent common drive. The phase-transition argument rests on pharmacological manipulation of slices, which has no analogue in human EEG.
  - The empirical γ ≈ 1.3 differs from the mean-field branching-process value (γ = 2), so the data do not sit in the model's universality class. This is not discussed in ch. 3; it may be in ch. 5.
  - The naive-σ histogram (median about 0.65) vs the MR histogram (about 1) shows how strongly the estimator decides the conclusion. That is directly relevant to EEG.
  - Beggs counts "satisfying the exponent relation within error" as the strongest evidence. With few decades of scaling, the uncertainty of the exponents is large.

## Relevance to this project
- **Axis: Avalanches / criticality** (`avalanche_criticality/`). The book is the conceptual source for the exponent-relation / DCC logic and the "six signatures" checklist.
  - `power_law.third_exponent`, `power_law.dcc`, `power_law.avalanche_criticality` implement (α − 1)/(τ − 1) vs γ. Beggs's convention is **τ = size, α = duration, γ = ⟨S⟩(T)**. Our docstrings should state the same convention explicitly, because the Vranic-Peters thesis swaps them (see that note).
  - `branching_ratio.py` implements only the conventional estimators ("bins", "ancestors", "geometric"). Beggs shows these are biased low compared with the MR estimator (median about 0.65 vs about 1 in the same cultures). For 19-channel scalp EEG (massive subsampling plus volume conduction) we should add or compare an MR estimator (Wilting & Priesemann 2018; `mrestimator`, Spitzner 2020). We should report σ as relative (PS vs NPS, IPS vs rest, ayahuasca vs placebo), not against 1.
  - Shape collapse is not implemented in the repo; it could be added (Marshall et al. 2016 NCC toolbox procedure: rescale by T^(γ−1)).
  - Time bin: Beggs's Δt was matched to the inter-electrode propagation time (4 ms at 60 electrodes, 200 µm spacing). For EEG, `binarization.detect_avalanches(max_iei_s=0.008)` and `branching_ratio_sweep` (4–18 ms) follow the same logic. We should keep reporting the bin dependence (Priesemann 2014).
- **Axis: Synchrony / LRTC.** Linkenkaer-Hansen 2001 (alpha amplitude LRTC) is the EEG/MEG pillar cited. It maps to `edge_of_chaos.chaos_indexes.compute_dfa` and `compute_fei_ratio`.
- **Datasets.**
  - PS/NPS under IPS: Beggs's claim that stimulus intensity moves networks away from criticality (Shew 2015), and that sleep deprivation pushes toward supercriticality (Meisel 2013), give a framework for IPS as a perturbation. Ch. 6 (epilepsy) should be read in full before citing the book on seizures.
  - Ayahuasca: no psychedelic content in the pages read.
- **EEG constraints.** Everything in the read chapters is spikes or LFP at the mesoscale. Beggs's own sampling requirements (about 1 ms, about 100 µm) are violated by 19-channel scalp EEG with volume conduction and a 5-ICA-component reconstruction. EEG avalanches are therefore at best coarse-grained proxies, and the "signatures" should be interpreted as relative indices.

## Key equations / definitions
- σ_construct = Σ_i p_i (sum of outgoing transmission probabilities). σ_empirical = ⟨descendants/ancestor⟩ (naive estimator).
- P(S) ∝ S^−τ; P(T) ∝ T^−α; ⟨S⟩(T) ∝ T^γ; exponent relation (α − 1)/(τ − 1) = γ.
- Scale-free ratio: P(aS)/P(S) = a^−τ, independent of S.
- Shape collapse: s(t, T) / T^(γ−1) plotted against t/T collapses onto a universal scaling function F(t/T).
- Order parameter ρ (density of active sites) vs control parameter σ; continuous (2nd order) vs discontinuous (1st order) transition.

## Related papers cited that we should know
- Beggs & Plenz 2003: original neuronal avalanches (60-electrode arrays, 4 ms bins, τ = 1.5, σ ≈ 1).
- Friedman et al. 2012: exponent relation and shape collapse in spikes (512-electrode array).
- Wilting & Priesemann 2018 / 2019b: MR estimator; in vivo σ ≈ 0.99, reverberating regime.
- Priesemann et al. 2014: slightly subcritical in vivo; binning dependence.
- Williams-Garcia et al. 2014; Fosque et al. 2021: quasicriticality.
- Shew et al. 2015: turtle visual cortex, stimulus drives away from criticality; τ–α scatter plot.
- Linkenkaer-Hansen et al. 2001: LRTC in MEG/EEG alpha.
- Worrell et al. 2002: power-law energy in human hippocampus, patient-specific exponents.
- Destexhe & Touboul 2021; Touboul & Destexhe 2017: OU and other non-critical models reproduce the signatures.
- Mitzenmacher 2004; Reed & Hughes 2002; Beggs & Timme 2012: non-critical generators of power laws.
- Clauset, Shalizi & Newman 2009; Alstott et al. 2014; Marshall et al. 2016 (NCC toolbox); Spitzner et al. 2020 (mrestimator): methods and toolboxes.
- Yu et al. 2014: rigorous power-law tests on LFP avalanches.
- Ma et al. 2019; Fontenele et al. 2019; Gautam et al. 2015: in vivo spike avalanche criticality.
- Miller, Yu & Plenz 2019: shape collapse in monkey LFP.
- Meisel et al. 2013: sleep deprivation and criticality in humans.
- Hahn et al. 2017; Fagerholm et al. 2015: state- and behaviour-dependence of criticality.
- Sethna, Dahmen & Myers 2001: crackling noise, exponent relation.
- Haldeman & Beggs 2005; Kinouchi & Copelli 2006: optimal transmission and dynamic range at criticality.
- Brunel 2000: phase diagram of balanced spiking networks (SR / SI / AI).
- Shriki et al. 2013; Haimovici et al. 2013; Priesemann et al. 2013: human MEG / fMRI / iEEG avalanches.
