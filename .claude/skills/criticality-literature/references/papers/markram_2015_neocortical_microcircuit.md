# Reconstruction and Simulation of Neocortical Microcircuitry
- Henry Markram, Eilif Muller, Srikanth Ramaswamy, Michael W. Reimann (co-first) ... Felix Schürmann (last), 2015, Cell 163:456-492. DOI: 10.1016/j.cell.2015.09.029
- Source: open-access PDF via Undermind (cite key Mar15)
- Type: model (data-driven biophysical simulation)
- Read: main article (38 pages) via Undermind full-text reader, focused on network states; Supplemental Information not available
- Reading list: Wilting & Priesemann 2019, ref #49

## Question
Can a dense, biologically detailed neocortical microcircuit be reconstructed from sparse data, and what network states does it produce?

## Data and methods
- Juvenile rat (P14) hind-limb somatosensory cortex, 0.29 mm³, ~31,000 neurons (87% excitatory), 55 m-types, 207 me-types, ~8 million connections, ~37 million intrinsic synapses; conductance-based neurons with stochastic, short-term-plastic synapses (NEURON).
- In vivo-like conditions approximated by lowering extracellular calcium (reduces release probability) and tonic depolarization (~90-100% of threshold). Validation against independent data ("zero tweak").

## Main results
- Synchronous-asynchronous (SA) spectrum: at [Ca²⁺]o = 2 mM (in vitro-like) ~1-Hz synchronous bursts; at 1 mM asynchronous irregular activity; transition at ~1.23-1.31 mM across reconstructions. Lowering Ca from 2 to 1.3 mM shifts E/I PSP ratio ~3.5-fold towards inhibition.
- Four regimes (evoked/spontaneous × regenerative/non-regenerative). In vivo-like regime: graded, spatially restricted responses to thalamic input; in vitro-like: all-or-none spreading.
- In vivo phenomena (precise timing, triplets, diverse population coupling) best reproduced near the SA transition.

## Claims about criticality / dynamics and the evidence behind them
In vivo cortex operates near, on the asynchronous side of, a synchronous-asynchronous transition; the synchronous/regenerative side is described as supercritical with avalanche-like spreading. Model-based interpretation; no avalanche or branching analysis, no formal critical point.

## Limitations and criticisms
- Authors: first draft, sparse data; no gap junctions, glia, neuromodulation, plasticity; one area, juvenile male rats; no UP/DOWN states.
- Own: Wilting & Priesemann cite it as model support for a state close to but below a transition, i.e. the reverberating/slightly subcritical regime. Calcium is a crude proxy of in vivo state.

## Relevance to this project
- Conceptual: photosensitive cortex may sit closer to the regenerative (synchronous) side; IPS pushes along the evoked axis. The "evoked regenerative vs non-regenerative" classification is a useful vocabulary for PPR (spreading, self-sustained) vs normal SSVEP (graded, local).
- No method for EEG.

## Key equations / definitions
- SA spectrum; regimes ER, SR, EN, SN (evoked/spontaneous, regenerative/non-regenerative).

## Related papers cited that we should know
- Renart et al. 2010 — asynchronous state in cortex.
- Tan et al. 2014 — sensory stimulation shifts V1 from synchronous to asynchronous.
- Okun et al. 2015 — diverse population coupling.
- Beggs & Plenz 2003 — avalanches.
