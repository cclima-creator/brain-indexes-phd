# How critical is brain criticality?
- Jordan O'Byrne, Karim Jerbi, 2022, Trends in Neurosciences 45(11): 820–837 (Feature Review). DOI 10.1016/j.tins.2022.08.007. Drive: https://drive.google.com/file/d/1XgoRgGdGBde_lzi-XQ-00tvqAVcNunvn/view (a Google-Doc copy with the same title exists: 1tBYaDvJafu5DGqqbXLF8E8neLZFHUCPRmTFgNp2BZIc, not read).
- Type: review (pro-criticality, didactic)
- Read: full main text, Boxes 1–4, Figures 1–2 captions, Outstanding questions; the reference list was only searched for specific items. The PDF text is two-column interleaved with the glossary, so a few sentences are scrambled.

## Question
Didactic overview of avalanche criticality and edge-of-chaos criticality, their computational benefits, the link to cognition and consciousness, and a case for "distance to criticality" as a biomarker of cognitive states and mental illness.

## Data and methods
- No new data. Figure 1 uses a simulated branching model (from their ref. 199) and an Ising illustration.
- Box 1 (avalanche metrics): avalanche size/duration distributions after time-binning of discrete events or thresholded continuous signals; exponents depend on universality class, input, oscillations and subsampling, so exponent values alone are weak; scaling relations and shape collapse; κ (Shew) for deviation from power law; DCC (Ma et al. 2019) for deviation from the scaling relation; branching ratio (events in bin t+1 / bin t) and MR estimator (Wilting & Priesemann 2018) robust to subsampling; DFA of amplitude envelopes for LRTC.
- Box 2 (edge of chaos): 0–1 chaos test on MEG/ECoG (Toker et al. 2022), LZC as a proxy maximized at the edge of chaos, active information storage, covariance eigenspectrum / largest eigenvalue from the width of the covariance distribution (Dahmen et al. 2019), AR-estimated eigenmodes of ECoG (Solovey et al. 2015), fMRI phase diagram (Ezaki et al. 2020).
- Box 3: brain rhythms and criticality: LRTC of alpha/beta envelopes; Kuramoto "edge of synchrony"; CROS model (Poil et al. 2012) gives both avalanches and LRTC alpha.
- Box 4: renormalization group and universality.

## Main results (as reviewed)
- Evidence "broadly" supports critical or near-critical dynamics; many in vivo spiking studies indicate slightly subcritical dynamics (Priesemann 2014; Wilting & Priesemann 2019; Fosque 2021), others report dynamics far from the transition.
- Edge of chaos: waking brain near the edge; anesthesia (propofol damping 5–100 Hz eigenmodes, ketamine only > 50 Hz; Solovey 2015); Toker 2022: wake slightly chaotic, anesthesia further chaotic, epilepsy stable side, psychedelics closer to the edge; LZC tracks proximity.
- Attention/meditation shift toward subcritical; psychedelics closer to critical point.
- Normative reasons for near-criticality: buffer against seizures (supercritical), driven non-equilibrium systems must be subcritical (quasicriticality), task-dependent trade-offs.

## Claims about criticality / dynamics and the evidence behind them
- 1/f aperiodic slope is presented as "consistent with critical dynamics", with the caveat that many noncritical processes produce power laws (their refs 9, 94–97 include Bédard et al. 2006 and Touboul & Destexhe); the caveat is one paragraph, the rest of the review proceeds as pro.
- Distance to criticality as a biomarker (schizophrenia, autism, dementia, depression) – based on correlational studies.
- Epilepsy: an older idea that seizures are supercritical is questioned (single-unit MR study found no link; recent work suggests a discontinuous transition).

## Limitations and criticisms
- No systematic treatment of the null models: Destexhe/Touboul critiques are cited only as "noncritical processes can also produce power laws"; no discussion of thresholding artefacts, common input, or that DCC/scaling relations also pass in non-critical models (Destexhe & Touboul 2021, not cited).
- LZC as a validated proxy of edge of chaos depends on one model-based study (Toker 2022); LZC is also driven by spectral power and noise.
- Mixes avalanche, chaos and synchrony criticality into one "distance" without a common control parameter.

## Relevance to this project
- Central for the project's framing: the four axes map onto this review (Power ↔ 1/f; Avalanches ↔ Box 1; Synchrony ↔ Box 3 Kuramoto/LRTC; Chaos ↔ Box 2). edgeofpy (O'Byrne) is the reference implementation followed in `avalanche_criticality/binarization.py` and `power_law.py`.
- Photosensitive epilepsy: the review itself notes that the "epilepsy = supercritical" story is contested and points to a discontinuous transition; a PPR is better framed as a bifurcation/excitability problem than as avalanche criticality.
- Ayahuasca: prediction "psychedelics closer to the critical point" (Toker 2022 and others) – a testable direction for our Chaos and Avalanche axes, but must be checked against surrogates and power changes (alpha suppression changes LZC and thresholds).
- What to avoid: calling the aperiodic slope or LZC "criticality" without a null model.

## Key equations / definitions
- Branching parameter m: m < 1 subcritical, m = 1 critical, m > 1 supercritical.
- DCC = |(τ_t − 1)/(τ − 1) − 1/(σνz)| (Box 1, from Ma et al. 2019).

## Related papers cited that we should know
- Toker et al. 2022 PNAS – near-critical slow cortical electrodynamics; 0–1 chaos test; anesthesia/epilepsy/psychedelics.
- Dahmen et al. 2019 – second type of criticality (edge of chaos) from covariances.
- Wilting & Priesemann 2018 Nat Commun / 2019 – MR estimator; reverberating regime.
- Fosque et al. 2021 PRL – quasicriticality.
- Solovey et al. 2015 – loss of consciousness and ECoG eigenmode damping.
- Ezaki et al. 2020 – closer-to-critical resting-state dynamics (fMRI phase diagram).
- Poil et al. 2012 – CROS model, avalanches plus LRTC alpha.
- Linkenkaer-Hansen et al. 2001 J Neurosci – LRTC in alpha/beta.
- Priesemann et al. 2014 Front Syst Neurosci – driven slightly subcritical state.
- Hagemann et al. (ref. 157) – MR analysis in epilepsy patients, no supercritical link; Wang et al. (ref. 158) – discontinuous transition in epilepsy (titles not checked).
