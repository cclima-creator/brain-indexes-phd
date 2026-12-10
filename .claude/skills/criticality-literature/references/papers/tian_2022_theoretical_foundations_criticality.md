# Theoretical foundations of studying criticality in the brain
- Yang Tian, Zeren Tan, Hedong Hou, Guoqi Li, Aohua Cheng, Yike Qiu, Kangyu Weng, Chun Chen, Pei Sun, 2022, Network Neuroscience 6(4): 1148–1185. DOI 10.1162/netn_a_00269. Drive: https://drive.google.com/file/d/10VATGcjHzqavW_1wKBRXabG0_nn0Taxk/view (NOTE: the Drive file is titled "Review criticality avalanches vs oscillation kuramoto" but its content is this paper).
- Type: review (theory + statistical methods)
- Read: full main text incl. Box 1, Tables 1–3, figure captions; equations are partly garbled in the PDF-to-text conversion (fractions/subscripts lost), so formulas below are reconstructed from the surrounding text; reference list not read.

## Question
Give neuroscientists an accessible, systematic account of the physics (directed percolation and relatives) behind four types of brain criticality and of the error-prone statistical steps used to test them.

## Data and methods
- Classification: ordinary criticality (OC, fine-tuned), quasi-criticality (qC, Williams-García 2014; Fosque 2021: stimulus drive moves the system to a Widom line, finite susceptibility), self-organized criticality (SOC, needs conserved dynamics and infinite timescale separation), self-organized quasi-criticality (SOqC, Bonachela & Muñoz 2009: bulk dissipation e.g. leaky neurons → hovering around the critical point; dynamical percolation class).
- Two phase pairs: absorbing vs active (directed percolation) and asynchronous vs synchronous (order parameter: Kuramoto ω ∈ [0,1] or ISI CV; CV thresholds ≈ 1 or ≈ 3/2 from Fontenele 2019). Theory for the synchronous transition is incomplete.
- Langevin/Reggeon field theory for ρ(x,t) with energy field ν(x,t), drive f and dissipation g; mean-field derivations of OC, qC, SOC, SOqC.
- Branching process derivation (Box 1): P_S(s) ~ s^(−3/2), P_T(t) ~ t^(−2) at μ = 1.
- Statistical recipes: Clauset MLE (unbinned) and Virkar & Clauset (binned), xmin by KS, semiparametric bootstrap p (reject if p < 0.1), Vuong LR test for alternatives; shape collapse evaluated by comparing γ from area fit and from collapse, choosing an avalanche-size threshold that keeps > 80% of samples and < 1% difference, then dynamic time warping error; autocorrelation decay compared between subsampled critical and non-critical conditions with statistical tests.

## Main results (review content)
- Mean-field DP: size exponent 3/2, lifetime 2, γ = (α−1)/(β−1) = 2 (paper's notation: α lifetime, β size).
- Table 3 (from Girardi-Schappo 2021, 45 observations/30 studies, only datasets satisfying the scaling relation): LFP with spike sorting α 1.35–2.67, β 1.3–2.5, γ 1.16–1.48; thresholded LFP α 1.82–2.84, β 1.57–2.59, γ 1.12–1.39; Ca/voltage imaging α 2.15–3.5, β 1.5–2.3, γ 1.75–2.5. Whole-brain M/EEG and ECoG studies either did not report all three exponents (Palva 2013, Shriki 2013, Zhigalov 2015) or did not find the scaling relation (Varley 2020).
- Shape collapse: H(t/T) parabolic for mean-field; asymmetric version with skew c (Laurson 2013) suggested for time-irreversible neural data; thresholding before collapse can bias γ (Villegas 2019).
- LRTC: χ in [0.58 ± 0.23, 0.73 ± 0.31] (MEG) and [0.52 ± 0.35, 0.81 ± 0.32] (EEG) alpha (Linkenkaer-Hansen 2001) cited as an example of autocorrelation-decay coefficients.

## Claims about criticality and the evidence
- Power laws are necessary but not sufficient; non-critical mechanisms include aggregated stochastic systems (Touboul & Destexhe 2010, 2017), neutral dynamics (Martinello 2017), bistability/discontinuous transitions (di Santo 2016; Buendía 2020). "Exponents are meaningless unless they satisfy the scaling relation."
- Exact universality class cannot be determined from avalanche data alone; most tests are mean-field DP predictions.
- Criticality and the asynchronous-irregular state need not conflict; they claim exponents can be derived under independent activation (Wilting & Priesemann 2019; Girardi-Schappo 2021; Li & Shew 2020).

## Limitations and criticisms
- The statement that the scaling relation rescues the inference is contradicted by Destexhe & Touboul 2021 (non-critical models satisfy it with bulk fits) – not cited.
- Claiming exponents under independent activation are compatible with criticality is ambiguous: it is the same fact Touboul & Destexhe use to argue power laws arise without criticality.
- Several typos in symbols (e.g. "λT = 2 and λT = 3/2"); garbled formulas in the PDF text.
- Focus is microscopic (spikes); little on EEG.

## Relevance to this project
- Synchrony axis (`synchrony_criticality/kuramoto.py`): useful definitions of the async–sync transition with Kuramoto ω; the review stresses that DP-based avalanche tests are not validated for synchronization transitions – do not mix avalanche exponents and Kuramoto metastability as the "same" criticality.
- Avalanches axis: recipe for shape collapse and for binned MLE (Virkar & Clauset) – relevant because our EEG avalanche sizes are small integers bounded by ~19 channels. Table 3 shows no EEG study reported all three exponents satisfying the relation at that time; our DCC-based reports should be framed accordingly.
- Note that the different thresholds used for PS and NPS are a thresholding choice that this review flags as error-prone for collapse and exponent estimation.

## Key equations / definitions
- P_T(t) ∝ t^−α, P_S(s) ∝ s^−β, <S>(T) ∝ T^γ, γ = (α − 1)/(β − 1).
- <S(t|T)> = T^(γ−1) H(t/T); mean-field H ∝ (t/T)(1 − t/T).
- Branching: P_S(s) ~ s^−3/2 μ^(s−1) e^(s(1−μ)), P_T(t) ~ t^−2 μ^(t−1) e^(t(1−μ)) (Otter 1949).

## Related papers cited that we should know
- Girardi-Schappo 2021 – compilation of experimental avalanche exponents and scaling relations.
- Fosque et al. 2021; Williams-García et al. 2014 – quasicriticality, Widom line.
- Bonachela & Muñoz 2009; Buendía et al. 2020 – SOqC, dynamical percolation.
- di Santo et al. 2018 – Landau–Ginzburg theory; avalanches at the edge of synchronization.
- Martinello et al. 2017 – neutral theory: power-law avalanches without criticality.
- Marshall et al. 2016 – NCC toolbox for avalanche analysis.
- Virkar & Clauset 2014 – power-law fits on binned data.
- Villegas et al. 2019 – thresholding effects on scaling.
- Touboul & Destexhe 2010, 2017 – non-critical power laws.
