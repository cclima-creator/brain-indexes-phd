# Challenges and opportunities for large-scale electrophysiology with Neuropixels probes
- Nicholas A. Steinmetz, Christof Koch, Kenneth D. Harris, Matteo Carandini, 2018, Current Opinion in Neurobiology 50:92–100 (pages per reading list). DOI 10.1016/j.conb.2018.01.009. Not on Drive (Undermind, cite key Ste18).
- Type: review (technology)
- Read: full
- Reading-list entry #80.

## Question
What do Neuropixels probes enable for large-scale in vivo electrophysiology, and what are the practical challenges?

## Data and methods
- Review. Probe: 960 sites on one 10 mm shank (70×20 µm), 384 simultaneously recordable channels, 100 sites/mm (checkerboard), span ≈ 3.8–4 mm (≈ 7.7 mm at half density), on-board amplification/digitization, ≈ 0.3 g. Hundreds of neurons per probe; one neuron seen on > 12 sites.

## Main results
- Opportunities: multi-structure trajectories (cortex + hippocampus, SC + PAG...), 8 probes / > 3,000 sites in one mouse; single-trial population analyses; connected pairs (< 1% of pairs); chronic recordings; combination with imaging/optogenetics.
- Challenges: ≈ 1 GB/min data at 30 kHz; spike sorting not fully automatic, validation needs ground truth; drift (visible along the probe, enables registration); anatomical localization (dye, functional signatures, atlas); no microstimulation; primate chronic use needs flexible probes.
- No discussion of criticality, statistical subsampling or neuron numbers required.

## Claims about criticality / dynamics and the evidence
- None about criticality. Cited in Wilting & Priesemann 2019 as the route to reduce spatial subsampling.

## Limitations and criticisms
- Even thousands of units remain a tiny fraction of a brain area; sorting errors (merges, missed spikes) bias population statistics.

## Relevance to this project
- Axis: background only. Context for the subsampling argument: spike-based criticality studies are moving to thousands of units, while our scalp EEG is at the opposite extreme (19 mixed signals). Not a methods source for our pipeline.

## Key equations / definitions
- None.

## Related papers cited that we should know
- Jun et al. 2017: Neuropixels probes.
- Pachitariu et al. 2016: KiloSort.
- Rossant et al. 2016: spike sorting for dense arrays.
- Harris et al. 2016: data quality in population recordings.
