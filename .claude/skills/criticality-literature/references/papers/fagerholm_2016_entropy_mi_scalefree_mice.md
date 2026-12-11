# Cortical Entropy, Mutual Information and Scale-Free Dynamics in Waking Mice
- Erik D. Fagerholm, Gregory Scott, Woodrow L. Shew, Chenchen Song, Robert Leech, Thomas Knöpfel, David J. Sharp, 2016, Cerebral Cortex 26(10):3945–3952. DOI: 10.1093/cercor/bhw200. PMID 27384059, PMC5028006
- Drive: not on Drive (full text via Undermind, cite key Fag16)
- Type: empirical (wide-field voltage imaging in mice)
- Read: full (via Undermind)

## Question
Do cortical information capacity (entropy) and transmission (mutual information) increase during recovery from anaesthesia, and are they maximal when cascades are scale-free (κ ≈ 1)?

## Data and methods
- 5 mice: 3 wild-type with VSFP Butterfly 1.2 in L2/3 pyramidal cells (one hemisphere), imaged while recovering from pentobarbital (40 mg/kg i.p.); 2 transgenic (both hemispheres) imaged awake ≥ 48 h after sedation. Head-fixed, resting.
- Transcranial wide-field imaging, 320 × 240 px, **50 Hz (20-ms frames)**, 60-s recordings with 60-s pauses; 33 × 33 µm² px, effective resolution < 100 µm.
- Active pixel: crossing **+1 SD from below**. Cascade = spatiotemporally connected cluster (first neighbours in space and time); size z = number of active pixels; alternative temporal-only definition checked.
- κ vs reference P(z) ∝ z^−1.5, 10 equally spaced points of the CDF. No branching ratio.
- Repertoire: k-means (k = 10, 50, 200) per 50-s window; state entropy H_state; transition entropy from first-order Markov model. Regional: 8 × 8-px regions, Shannon entropy of binary patterns; MI between regions, summed per region (bias corrected by shuffled-order control; nearby pairs excluded).

## Main results
- Recovery: κ → 1 with time since drug (r < −0.68, p < 0.001); H_state ↑ (r > 0.65) and H_trans ↑ (r > 0.49); both maximal near κ = 1; for κ > 1 inverse relations (r < −0.67; r < −0.78).
- Regional entropy and summed MI ↑ (r > 0.63; r > 0.49); regional κ → 1 (r < −0.96). Mixed models: κ inversely related to entropy and transmission (t < −3.43, p < 0.001).
- Awake mice: κ ≈ 1, no trends.

## Claims and evidence
Information capacity and transmission are highest in awake, scale-free-like dynamics; anaesthesia gives κ > 1 (excess large cascades). Authors say scale-free cascades are necessary but not sufficient for criticality.

## Limitations and criticisms
- Stated: relative measures (depend on pixel sampling and area); 3 + 2 mice; anaesthesia recovery not a causal manipulation of κ.
- Own: κ only vs −1.5; 20-ms frames and +1 SD threshold of a smooth optical signal; no surrogate for time-varying global drive (anaesthesia slow waves produce large cascades by themselves).

## Relevance to this project
- Combines an avalanche index (κ) with repertoire entropy (k-means states, transition entropy) — the same pairing as our `avalanche_criticality/repertoire.py`. Supports reporting repertoire/entropy together with κ in ayahuasca vs placebo. Anaesthesia → κ > 1 (supercritical-like large cascades from synchronised slow waves) warns that κ also tracks synchrony, not only branching.

## Key equations
H_state = −Σ p_i log2 p_i; IT_x = Σ_{y≠x} MI(x,y).

## Related papers cited that we should know
Shew 2009/2011; Scott et al. 2014 J Neurosci (voltage imaging avalanches in mice); Fagerholm 2015.
