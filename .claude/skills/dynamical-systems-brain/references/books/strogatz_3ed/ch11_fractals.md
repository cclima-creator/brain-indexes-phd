# Ch. 11 — Fractals (pp. 435–460)

Part III: Chaos. Countable vs. uncountable sets, the Cantor set, similarity dimension, box dimension,
pointwise and correlation dimensions (Grassberger–Procaccia), multifractals. A short, deliberately
modest chapter that supplies the geometry needed for strange attractors (Ch. 12). Notes in our own words.

## Sections covered
11.0 Introduction · 11.1 Countable and Uncountable Sets · 11.2 Cantor Set · 11.3 Dimension of
Self-Similar Fractals · 11.4 Box Dimension · 11.5 Pointwise and Correlation Dimensions (incl.
Multifractals) · Exercises.

## Key concepts
- **Fractal**: a set with fine structure at arbitrarily small scales, usually with exact, approximate or
  statistical self-similarity. The chapter's purpose is to make Lorenz's "infinite complex of surfaces"
  precise.
- **Countable vs. uncountable**:
  - Countable means a one-to-one correspondence with the naturals exists. Evens, integers and
    rationals are countable (the rationals by the weaving table).
  - The reals in [0, 1] are uncountable (Cantor's diagonal argument).
- **Middle-thirds Cantor set** C: remove open middle thirds repeatedly. Properties:
  1. structure at all scales;
  2. exact self-similarity (the left third, magnified ×3, is C again);
  3. non-integer dimension ln2/ln3 ≈ 0.63;
  4. measure zero (total length (2/3)^n → 0);
  5. uncountably many points: exactly the points with no 1s in their base-3 expansion.
- **Topological Cantor set**: closed, totally disconnected (contains no intervals) and with no isolated
  points. This is a topological, deformation-robust notion. Cross-sections of strange attractors are
  often topological Cantor sets without being self-similar.
- **Von Koch curve**: infinite arc length between any two points, yet no area; dimension ln4/ln3 ≈ 1.26.
  The motivating paradox for non-integer dimension.
- **Similarity dimension**: if a set is m copies of itself scaled down by r, then d = ln m / ln r.
  - even-fifths Cantor set: ln3/ln5.
  - **Box (capacity) dimension**: N(ε) ∝ ε^{−d}, i.e. d = lim ln N(ε)/ln(1/ε). It works for
    non-self-similar sets: in the random-square-removal example, d = ln8/ln3.
  - Critique of the box dimension: costly in memory and time, and it can be "wrong"; the rationals in
    [0, 1] have box dimension 1 though countable.
  - The **Hausdorff dimension** (covers of variable size) is better behaved but harder to compute.
- **Pointwise dimension** at x on attractor A: N_x(ε), the number of trajectory points within ε of x,
  scales like ε^d. Most of those points come from distant times that happen to return near x, so the
  quantity measures recurrence frequency.
- **Correlation dimension** (Grassberger–Procaccia 1983): average N_x(ε) over many x to get C(ε) ∝ ε^d.
  - It weights regions by how often the trajectory visits them: it is a property of the invariant
    measure, not just of the set.
  - Generally d_corr ≤ d_box, usually close.
  - Estimate it as the slope of log C vs. log ε **only within a scaling region**: minimum
    inter-point spacing ≪ ε ≪ attractor diameter. The curve saturates at large ε, and at small ε data
    sparsity and residual correlations distort it.
- **Results quoted**:
  - Lorenz attractor d_corr = 2.05 ± 0.01, from 15,000 points; within ±5% from a few thousand.
  - Logistic map at r∞: d_corr = 0.500 ± 0.005 vs. d_box ≈ 0.538. That attractor is a topological
    Cantor set, not strictly self-similar.
  - At small ε, deviations come from residual correlations between successive points at the onset of
    chaos.
- **Multifractals**:
  - When the local scaling varies across the set, a single dimension is insufficient. Define S_α as
    the points of pointwise dimension α, and f(α) as the dimension of S_α. This **multifractal spectrum**
    is typically a cap-shaped curve whose maximum equals the box dimension (Halsey et al. 1986).
  - At the onset of chaos f(α) is itself universal. This gives stronger tests, which were confirmed
    experimentally (Glazier & Libchaber 1988), though a rigorous theory is lacking.

## Key equations
- d_sim = ln m / ln r; d_box = lim_{ε→0} ln N(ε)/ln(1/ε).
- N_x(ε) ∝ ε^{d_pointwise}; C(ε) ∝ ε^{d_corr}; d_corr ≤ d_box.
- Cantor: ln2/ln3 ≈ 0.63; Koch: ln4/ln3 ≈ 1.26; Lorenz d_corr ≈ 2.05.

## Worked examples (selection)
- Countability proofs (evens, integers, rationals); diagonal argument for the reals.
- Cantor set: measure zero; base-3 characterization; uncountability.
- Similarity dimensions of the Cantor set, the Koch curve and the even-fifths Cantor set.
- Box dimension of the Cantor set and of a random (non-self-similar) carpet.
- Correlation dimension of the Lorenz attractor and of the logistic attractor at r∞.

## Exercises relevant to us (brief)
- **11.2.6 Devil's staircase**: the cumulative distribution of a random point on the Cantor set. The
  same shape appears as the staircase of mode-locking plateaus in forced oscillators: plateaus of
  rational frequency ratio as forcing frequency varies. It is relevant to IPS frequency sweeps.
- **11.3.10 / 11.4.10 fat fractals**: fractals with nonzero measure (cf. the parameter set of chaos in
  the logistic map).
- **11.4.6 strange repeller for the tent map** (r > 2): the set of points that never escape is a
  Cantor set. This is the geometry behind **transient chaos**: chaotic-looking excursions before
  escape.
- **11.4.8 random fractals**: thought question on statistical self-similarity.
- **11.5.1 project**: compute the Lorenz correlation dimension and its dependence on r. This is a
  good validation exercise for our own correlation-dimension code.

## Relevance to brain/EEG
- **Chaos/complexity axis**: the correlation dimension (Grassberger–Procaccia) was historically the
  first "chaos measure" applied to EEG, including claims of low-dimensional seizure dynamics. This
  chapter gives the clean definition and, implicitly, the pitfalls:
  - It needs a clear **scaling region**. With 19 channels rebuilt from 5 ICA components, the data
    occupy at most a 5-dimensional linear subspace. Any dimension estimate from the channel space is
    bounded by the rank, which is an artefact of the preprocessing, not of brain dynamics. Embedding
    single components (Ch. 12, delay embedding) avoids that, but then the usual data-length limits
    apply.
  - Temporal correlations bias the estimate low at small ε. This is the same mechanism as in the r∞
    example; in EEG, use a Theiler window to exclude temporally close pairs.
  - Saturation at large ε, together with finite data, means that only low dimensions can be
    resolved. A common rule of thumb is that N must grow roughly exponentially with d (not stated
    in the book, but implied by "scaling region" arguments).
  - Coloured noise (e.g. 1/f signals) can produce apparently finite, low correlation dimensions; the
    book does not discuss this. Surrogate tests are essential.
- **Lower dimension during seizures**: the classic finding that the correlation dimension drops
  during seizures is consistent with a collapse onto a lower-dimensional (more periodic, more
  synchronized) attractor. It is best interpreted as reduced complexity/increased regularity, not as
  proof of chaos either before or during the seizure.
- **Multifractals and the avalanche axis**: f(α) generalizes a single scaling exponent to a spectrum.
  Multifractal analyses of EEG (e.g. multifractal DFA, wavelet leaders) are the statistical cousins
  of this idea. Like avalanche power laws, a "fractal" signature needs a scaling range of at least
  one to two decades and appropriate null models.
- **Fractal geometry vs. fractal time series**: this chapter is about fractal *sets in state space*
  (attractor geometry). Fractal or 1/f *temporal* scaling in EEG (Hurst exponents, DFA, LRTC) is a
  different notion, and the two should not be conflated when writing.
- **Transient chaos / strange repellers** (11.4.6): a chaotic saddle can produce irregular transients
  before settling. This is a candidate picture for irregular pre-ictal or post-stimulus transients
  that do not reflect a chaotic attractor.

## Cautions
- Dimension estimates are only as good as the scaling region. Always show the log C vs. log ε plot
  (or the local-slope plot), never just a number.
- Box dimension is impractical in high dimensions; correlation dimension is the practical choice but
  measures the invariant measure, not the set.
- A non-integer dimension estimate from data does not by itself imply a strange attractor: noise,
  nonstationarity, filtering and short records all produce spurious values.
- The book stays at an introductory level (no Hausdorff theory, no embedding issues here, which are in
  Ch. 12). For theory, it points to Falconer (1990).
