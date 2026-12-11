# Gamma oscillations and photosensitive epilepsy
- Hermes D, Kasteleijn-Nolst Trenité DGA, Winawer J (2017). Current Biology 27(10):R336-R338 (Correspondence). DOI: 10.1016/j.cub.2017.03.076. PMC5438467. Source: PubMed Central full text (not on the author's Drive).
- Type: review (short correspondence; literature comparison table)
- Read: full main text and Table 1 caption; the table arrows are images not included in the PMC text, and Supplementary Tables S1-S2 were not available, so the direction of each table entry is known only from the text.

## Question
Are the image features that make static patterns provocative in photosensitive epilepsy the same features that drive narrowband gamma oscillations in healthy visual cortex, rather than those that drive overall activity (broadband power, multi-unit firing, BOLD)?

## Data and methods
Literature comparison of pairs of image classes along stimulus dimensions: size, contrast, number of orientations (grating vs plaid), luminance vs chromatic (isoluminant), spatial frequency (low -> 1-4 c/deg -> high), sine vs square wave, added noise. Four columns: PPR provocativeness, V1/V2 gamma oscillation, V1/V2 spiking, V1/V2 BOLD. Key distinction: narrowband gamma (peak within 30-80 Hz; neuronal synchrony) vs broadband power increase (asynchronous activity, correlated with multi-unit spiking).

## Main results
- Provocative patterns (PPR): large, high-contrast gratings at 2-4 c/deg; viewing > 500 ms can trigger seizure; provocativeness decreases with smaller size, lower contrast, plaid/checkerboard superposition, added noise; sine and square both provocative; isoluminant (chromatic-only) gratings not provocative. About 30% of photosensitive patients react to stationary patterns.
- Narrowband gamma follows the same dependencies: largest for large, high-contrast gratings, peaks at 2-4 c/deg, reduced by plaids and noise, nearly absent for isoluminant gratings.
- Spiking and BOLD dissociate: larger stimuli raise gamma but lower central firing and BOLD (surround suppression); plaids lower gamma but raise firing and BOLD; noise lowers gamma without changing firing; chromatic gratings give high firing and BOLD but little gamma.
- Prevalence quoted: photosensitivity 0.3-3% of the population; photosensitive epilepsy 1/10,000 (1/4,000 at 5-24 y).

## Claims about criticality / dynamics and the evidence behind them
- Hypothesis: engaging the E-I (fast-spiking basket interneuron, PING/ING-type) circuitry that produces gamma is a risk factor for seizures, "perhaps because this circuit does not self-stabilize in some patients". Evidence: only the qualitative match of stimulus dependencies (no patient gamma data in this paper).
- Explicitly open: whether stroboscopic flicker (3-60 Hz, also provocative) engages the same induced-gamma circuitry - periodic stimuli produce stimulus-locked responses, and the mechanism of flicker-induced PPR remains unexplained.

## Limitations and criticisms
- Correspondence-level synthesis, no new data, no quantitative meta-analysis; table entries partly "variable evidence".
- Own: correlation of stimulus dependencies does not prove causality; contrast-gain control failure (Porciatti 2000) and critical-area accounts (Wilkins) predict many of the same dependencies. Gamma in scalp EEG is contaminated by muscle and microsaccade artefacts.

## Relevance to this project
- Our stimulus is full-field flicker (IPS), exactly the case the authors flag as unresolved. So gamma differences in our PS vs NPS data cannot be assumed; they would be a test. Separate (a) steady-state responses at the flash frequency and harmonics (which can extend into the gamma range for flash rates >= 15 Hz) from (b) induced, non-phase-locked narrowband gamma and (c) broadband (aperiodic) power shifts. Power axis: fit aperiodic + periodic components (e.g. FOOOF-like) per epoch before comparing gamma.
- Our data constraints: 19 scalp channels, ICA reconstruction from 5 components - gamma is likely to be partly removed or mixed with EMG components; verify that the kept components contain occipital gamma at all before interpreting it.
- Synchrony axis: links to Parra et al. 2003 / Kalitzin 2002 (gamma phase clustering before PPR) - the more direct test in IPS (see Lopes da Silva 2003 note in dynamical-systems-brain).
- Chaos/Avalanches: "circuit does not self-stabilize" = loss of E-I stabilisation; in criticality terms, an excursion toward supercritical gain in occipital cortex. Test locally (O1/O2/Oz) rather than whole-head.

## Key equations / definitions
- Narrowband gamma: spectral peak between 30-80 Hz above the broadband/aperiodic level; broadband gamma: power increase across frequencies, a proxy of population firing.

## Related papers cited that we should know
(The PMC text gives only numbered citations without the reference list; the items below are inferred from the text and should be verified.)
- Refs [1, 2]: earlier proposals that visual gamma plays a role in seizure generation in photosensitivity (likely Parra et al. 2003 Brain and Kalitzin et al. 2002 - see this folder's open list).
- Ref [3]: the authors' own work separating narrowband gamma from broadband power in human visual cortex.
- Ref [9]: review of E-I models of gamma.
