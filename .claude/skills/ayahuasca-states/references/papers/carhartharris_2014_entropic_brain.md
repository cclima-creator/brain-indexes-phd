# The entropic brain: a theory of conscious states informed by neuroimaging research with psychedelic drugs
- Carhart-Harris RL, Leech R, Hellyer PJ, Shanahan M, Feilding A, Tagliazucchi E, Chialvo DR, Nutt D; 2014; Frontiers in Human Neuroscience 8: 20; DOI 10.3389/fnhum.2014.00020; PMC3909994 (read via PubMed Central; no Drive copy)
- Type: review / theory (with some new psilocybin fMRI analyses)
- Read: full text available; read in full the introduction, pharmacology, psilocybin fMRI/MEG, primary consciousness, MTL, network entropy, criticality and system mechanics sections; psychoanalytic sections (ego, metacognition, spiritual experience, construct validity) skimmed

## Question
Can the quality of conscious states be indexed by the entropy of brain activity, with psychedelic ("primary") states being higher-entropy and closer to criticality than normal adult waking ("secondary") consciousness?

## Data and methods
- Theoretical synthesis plus reanalyses of Imperial psilocybin datasets (IV 2 mg psilocybin vs placebo; n = 15 ASL, n = 15 BOLD; MEG from Muthukumaraswamy 2013).
- New analyses described: (1) "metastability" = variance over time of intra-network synchrony in 9 canonical resting-state networks; Shannon entropy of binned variance distributions; Bonferroni p < 0.006. (2) Connectivity-motif entropy: 4 nodes (L/R hippocampus, L/R ACC), thresholded links, 64 possible motifs per time point, entropy of motif sequence (Tagliazucchi). (3) Hippocampal BOLD variance.

## Main results
- Psilocybin decreased CBF and BOLD in DMN hubs (PCC, mPFC) and thalamus/putamen; decreased DMN and DAN connectivity; MEG broadband power decrease in association cortex (PCC).
- Increased metastability (variance of intra-network synchrony) and its entropy in high-level association networks only (not sensory/motor); no change with placebo.
- Greater repertoire of connectivity motifs and higher motif-sequence entropy under psilocybin (hippocampus-ACC system); some motifs exclusive to psilocybin.
- Increased hippocampal/parahippocampal BOLD variance; hippocampus-DMN decoupling.
- Theory: normal adult waking consciousness is **near-critical but slightly sub-critical** (citing Priesemann 2013); primary states (psychedelics, REM dreaming, early psychosis, temporal lobe epilepsy dreamy state) are more entropic and "closer to criticality-proper", perhaps supercritical. Inverted-U between entropy and cognition (Fig. 7). Depression/OCD/addiction = pathologically sub-critical, deep attractor basins; psychedelics flatten basins.
- Mechanism: 5-HT2A on apical dendrites of layer-5 pyramidal neurons, densest in PCC and association cortex, lowest in motor cortex; depolarisation -> desynchronisation; posterior cingulate alpha and DMN integrity = entropy suppression and ego.

## Claims about criticality / dynamics and the evidence behind them
- Signatures of criticality listed: maximal metastability, maximal sensitivity to perturbation, avalanches. Claims psychedelics move the brain toward criticality; supporting evidence is the increased variance/entropy of fMRI measures and phenomenology (hypersuggestibility, sensitivity to set and setting). No avalanche, branching, DFA or susceptibility measure was computed. "Entropy" and "criticality" are treated as nearly interchangeable, which later work (Toker 2022, criticality reviews) disputes.

## Limitations and criticisms
- Authors: speculative; MTL recordings infeasible; constructs (ego, primary consciousness) hard to operationalise.
- Own: the entropy metrics are of variance distributions over a few minutes of BOLD (sensitive to motion, physiology and vascular effects of 5-HT2A agonists); motif entropy on 4 nodes; equating a higher-variance state with being "closer to criticality" assumes the waking state is subcritical - a supercritical or disordered state also has high entropy. Psychoanalytic framing (Freud, ego) is not testable as stated. The Priesemann 2013 citation concerned spiking data in rats/monkeys/humans, not psychedelic states.

## Relevance to this project
- This is the origin of the "more entropy = closer to criticality" heuristic that SKILL.md tells us not to accept. For our ayahuasca data, test the two claims separately:
  1. **Chaos/entropy axis**: does LZ/entropy rise vs placebo? (expected yes, mostly through alpha loss).
  2. **Avalanche axis**: does criticality evidence (branching ratio, exponent relation, DFA, Fano) move toward the critical values? It can go either way, and entropy can rise if dynamics become more disordered (supercritical or noise-dominated).
- The inverted-U (entropy vs cognition) is a specific shape claim: an index that peaks at criticality (e.g., Toker's LZ vs Lyapunov inverse-U) would be needed to show "closer to the peak" rather than "further along one side".
- Synchrony axis: "metastability" here = variance of network synchrony over time - a Kuramoto-order-parameter variance can be computed on our scalp channels/ICs (`synchrony_criticality/`), but the 5-component reconstruction limits the number of independent oscillators.

## Key equations / definitions
- Shannon entropy H = -sum p_i log p_i over binned distribution of a brain parameter (e.g., intra-network synchrony variance) or of motif sequences.
- Metastability = variance over time of a network's internal synchrony.

## Related papers cited that we should know
- Muthukumaraswamy et al. 2013 - psilocybin MEG.
- Carhart-Harris et al. 2012 - psilocybin ASL/BOLD decreases in DMN.
- Tagliazucchi et al. 2014 - psilocybin motif entropy (later published).
- Priesemann et al. 2013 - slightly subcritical spiking in waking.
- Beggs & Plenz 2003 - neuronal avalanches.
- Chialvo 2010 - emergent complex neural dynamics.
- Friston 2010 - free-energy principle.
- Tognoli & Kelso 2014 - metastability.
