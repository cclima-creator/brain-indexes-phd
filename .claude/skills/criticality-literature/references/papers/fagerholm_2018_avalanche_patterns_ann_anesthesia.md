# The characteristic patterns of neuronal avalanches in mice under anesthesia and at rest: An investigation using constrained artificial neural networks
- Erik D. Fagerholm, Martin Dinov, Thomas Knöpfel, Robert Leech, 2018, PLoS ONE 13(5):e0197893. DOI: 10.1371/journal.pone.0197893. PMID 29795654, PMC5967741
- Drive: not on Drive (full text via Undermind, cite key Fag18)
- Type: empirical + method (voltage imaging, machine learning)
- Read: full (via Undermind)

## Question
Do neuronal avalanches have repeatable spatiotemporal activation patterns, and do they differ between anaesthesia and awake rest? Which constrained ANN architecture (how space and time are combined) best classifies avalanche vs quiescent frames in each state?

## Data and methods
- **One mouse**, two datasets: < 20 min after pentobarbital (anaesthetised) and 180–200 min after (awake rest); 10 segments each; 2,104 avalanches.
- Genetically encoded voltage indicator, L2/3 pyramidal cells, one hemisphere; **50 Hz (~19.5 ms/frame)**, ~33 × 33 µm px; motor, somatosensory, visual, retrosplenial regions.
- Per-pixel z-score; event = crossing **+3 SD from below** (point process). Avalanche frame: cluster > 10 px transitioning in that frame and in the 2 preceding and 2 following frames → min duration 100 ms, min size 50 px; temporal contiguity only (no spatial adjacency). Quiescence frames flanked by 2 avalanche-free frames on each side.
- Seven feed-forward ANN architectures (single vs two-frame input; spatial/temporal mixing together or separately), RBM pre-training (40 hidden units, 4 groups of 10 per region); 80/10/10 split, balanced classes. Hidden activations clustered (4 clusters) and back-projected to cortical maps; spatial entropy H = −Σ p log2 p in overlapping 10 × 10 neighbourhoods.

## Main results
- Best architecture: #7 (space and time mixed in the same stage) under anaesthesia; #3 (separate stages) awake; robust to detection thresholds. Two-frame > single-frame. Exact MSEs only in figures.
- Awake maps have higher spatial entropy than anaesthetised (all p < .001; t 14.76–113.61 avalanche, 47.90–92.11 quiescence). Dominant trajectories visual → motor; awake motor-cortex loop.

## Claims and evidence
Awake avalanches are spatiotemporally more complex, "consistent with" near-critical awake dynamics; no direct criticality test.

## Limitations and criticisms
- Stated: single mouse; state-dependent noise correlations; no spatial adjacency criterion; statistical patterns only.
- Own: statistics treat frames as independent samples from one animal (pseudo-replication); no avalanche-size statistics or exponents.

## Relevance to this project
- Low direct relevance. Idea worth keeping: the repertoire/pattern content of avalanches (which channels participate) differs by state — our `repertoire.py` does a simpler version. Not a criticality measure.

## Key equations
H = −Σ p log2 p (spatial map entropy).

## Related papers cited that we should know
Fagerholm 2016 Cereb Cortex; Scott 2014 J Neurosci; Tagliazucchi 2012.
