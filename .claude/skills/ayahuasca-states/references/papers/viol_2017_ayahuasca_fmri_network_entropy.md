# Shannon entropy of brain functional complex networks under the influence of the psychedelic Ayahuasca
- Viol A, Palhano-Fontes F, Onias H, de Araujo DB, Viswanathan GM; 2017; Scientific Reports 7: 7388; DOI 10.1038/s41598-017-06854-0; PMC5547073 (read via PubMed Central; no Drive copy)
- Type: empirical (fMRI graph analysis)
- Read: full (main text; supplementary figures/discussion not included)

## Question
Does ayahuasca increase the entropy of whole-brain fMRI functional networks, as predicted by the entropic brain hypothesis?

## Data and methods
- 10 right-handed experienced users (Santo Daime, >= 5 years, twice a month); 1.5 T fMRI, 150 volumes, TR 1.7 s (~4.25 min per scan), eyes closed rest, **before vs 40 min after** ayahuasca (2.2 mL/kg; 0.8 mg/mL DMT, 0.21 mg/mL harmine, harmaline not detected). **No placebo.** Same cohort as de Araujo 2012 / Palhano-Fontes 2015.
- One excluded for motion (9 left), two more excluded because no common threshold range -> **n = 7** in the network analysis.
- 104 Harvard-Oxford regions; regression of motion, WM, CSF and **global signal**; MODWT wavelet scale 3 (~0.03-0.07 Hz); Pearson correlation; non-significant (p >= 0.05) correlations zeroed.
- Binary graphs by thresholding |r| at 0.25-0.43, density matched across conditions; mean degree 24-39 (16 values). Metrics: degree-distribution Shannon entropy S = -sum P(k) log P(k), geodesic distance, global/local efficiency, clustering. Maslov-Sneppen degree-preserving randomization (30 per network) as "iso-entropic" null.
- Paired t-tests per mean degree (no correction across 16 degrees stated); motion check (FD vs entropy change r = 0.005).

## Main results
- Degree variance increased in all subjects; kurtosis decreased in 6/7 -> broader degree distributions.
- **Entropy of degree distribution increased** after ayahuasca across mean degrees (p < 0.005 at many degrees) and in every subject.
- Mean geodesic distance up, global efficiency down (not explained by degree distribution alone); clustering and local efficiency up (largely explained by the degree distribution).
- Pre-ayahuasca entropy correlated with change in CADSS dissociation (r = 0.91, p = 0.004, n = 7); geodesic distance/global efficiency changes vs CADSS r = 0.71/0.67 (n.s.).

## Claims about criticality / dynamics and the evidence behind them
- Claim: result supports the entropic brain hypothesis; networks become less globally integrated and more locally integrated (possible modular shift, not detected by modularity algorithms). Evidence: n = 7, open label, static graph metrics. "Entropy" here is the entropy of the **node-degree histogram**, not of temporal dynamics, and is unrelated to criticality as such.

## Limitations and criticisms
- Authors: small n, all experienced; no placebo (expectancy); dependence on atlas, correlation method and threshold; threshold range forces small-world graphs.
- Own: excluding subjects to get a common threshold range is a form of selection; 4-min scans at 1.5 T; global-signal regression changes correlation structure (and psychedelics change global signal); multiple tests over 16 non-independent degrees; correlations with n = 7. Degree-distribution entropy is a weak operationalization of "brain entropy" - shows that different "entropy" measures in this literature are not comparable.

## Relevance to this project
- **Synchrony axis**: a network-topology version of the entropic-brain claim for ayahuasca. Our functional networks from 16-19 scalp channels after 5-component ICA reconstruction would have a correlation matrix of rank <= 5 - graph metrics such as degree entropy, clustering and path length would be dominated by that rank constraint and by volume conduction; do not try to replicate this on our data.
- Use as a caution: "entropy increase" in ayahuasca papers covers many different quantities (degree entropy here, LZ in EEG, sample entropy, spectral entropy). They must not be pooled as evidence that ayahuasca moves the brain "closer to criticality".

## Key equations / definitions
- S[P] = -sum_k P(k) ln P(k), P(k) degree distribution of thresholded network.
- D = mean shortest path; E_g = mean 1/d_ij; E_l = average efficiency of neighbour subgraphs; C = clustering.

## Related papers cited that we should know
- Carhart-Harris et al. 2014 - entropic brain hypothesis.
- Tagliazucchi et al. 2014 - psilocybin, larger repertoire of connectivity motifs (entropy).
- Petri et al. 2014 - psilocybin homological scaffolds.
- Lebedev et al. 2016 - LSD sample entropy, personality change.
- Schartner et al. 2017 - LZ increase with LSD, psilocybin, ketamine (MEG).
- Palhano-Fontes et al. 2015 - same cohort, DMN deactivation.
- Schröter et al. 2012 - propofol network topology.
