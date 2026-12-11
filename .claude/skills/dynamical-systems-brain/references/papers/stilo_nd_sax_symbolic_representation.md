# SAX: A Symbolic Representation of Time Series (lecture slides)
- Giovanni Stilo (Sapienza University of Rome, per e-mail domain), year not given in the file; lecture slides, not a peer-reviewed paper. The SAX method itself is due to Lin, Keogh and colleagues (not named in the slides; not verified here). DOI: none.
- Drive: https://drive.google.com/file/d/1oczVVuw8gjA7-aMN2LG2S6-DyX4GALsU/view
- Type: method (teaching slides)
- Read: full (text of the slides; figures only as axis labels)

## Question
How to represent long time series compactly so that similarity search, clustering, motif discovery, anomaly detection and classification can run fast, with a guarantee that the reduced distance does not exceed the true distance (lower bounding)?

## Data and methods
- Taxonomy of representations: data-adaptive (SVD, APCA, piecewise linear, symbolic) vs non-adaptive (DFT, DWT/Haar, PAA, random mappings).
- SAX: z-normalize; Piecewise Aggregate Approximation (PAA): split a window of length n into w segments and take each segment mean; map each mean to a letter using breakpoints that cut the standard normal into |alphabet| equal-probability regions (justified by the near-Gaussian distribution of subsequence values, normal probability plot for length-128 subsequences). Linear time.
- Distances: Euclidean D(Q,C); PAA distance sqrt(n/w) sqrt(sum (q_i - c_i)^2) lower-bounds Euclidean; MINDIST between SAX words uses a lookup table of breakpoint distances and lower-bounds the PAA distance.
- Application (SAX*): Twitter 1% stream 2012-13 (~7 TB). Parameters W (window), Delta (slot), alphabet Sigma, delta (cluster SD stop), f (minimum cluster size). Regular expression of "collective attention" shapes learned with RPNI from ~30 manually chosen event words: a+b?bb?a+?a+b?bba*?. Complete-linkage hierarchical clustering in sliding windows. Best W = 10 days, Delta = 1 day, Sigma = {a, b}.

## Main results
- Example: a length-128 series becomes the word "ffffffeeeddcbaabceedcbaaaaacddee".
- Event detection and multilingual hashtag clustering (Boston marathon bombing, London 2012 Olympics, new pope). No quantitative evaluation in the slides; authors note the lack of benchmarks.

## Claims about criticality / dynamics and the evidence behind them
None.

## Limitations and criticisms
- Slides, not a paper: no evaluation numbers, no references list, no year.
- Own: SAX keeps the shape of slow trends and discards within-segment fluctuations; the equal-probability breakpoints assume Gaussian z-scored values, which fails for bursty or heavy-tailed EEG (spikes, photoparoxysmal discharges). With a 2-letter alphabet SAX reduces to median binarization of segment means.

## Relevance to this project
- Axis: Chaos, symbolization step. Our `compute_lempel_ziv_complexity` binarizes x > median sample by sample; that is SAX with w = n (no PAA) and alphabet {a, b}. SAX suggests two variants to test sensitivity: (1) PAA before symbolization (equivalent to a low-pass/coarse-graining, like MSE scales), (2) alphabet size 3-4 with Gaussian breakpoints. LZ values will change with both; report the choice.
- Renyi entropy (`compute_renyi_entropy`) uses 16 equal-width bins; equal-probability (quantile) bins as in SAX would remove the sensitivity to outliers but would make the amplitude entropy trivially maximal; this shows that H2 with equal-width bins is effectively a tail/kurtosis measure.
- Entropy production (`_states`) for a single channel already uses quantile bins (SAX-like).
- Possible use for the Avalanches-dynamics axis: SAX words of the global field power around IPS onsets for motif discovery of pre-PPR patterns (speculative).
- EEG constraints: none specific; univariate representation.

## Key equations / definitions
- PAA: c_bar_i = (w/n) sum_{j = n/w (i-1)+1}^{(n/w) i} c_j.
- MINDIST(Q^, C^) = sqrt(n/w) sqrt(sum_i dist(q^_i, c^_i)^2), dist from breakpoint table.

## Related papers cited that we should know
- Oncina & Garcia 1992: RPNI grammar inference.
- Mei & Zhai 2005: temporal text mining.
- Lehmann et al. 2012; Yang & Leskovec 2011: patterns of collective attention.
