# Ch. 2 - Insights into Seizure Propagation from Axonal Conduction Times (J. Milton), pp. 15-23

- Read status: FULL.

## Sections
2.1 Axonal conduction velocities (2.1.1 unmyelinated, Path 1; 2.1.2 myelinated, Path 2) - 2.2 Human seizure propagation rates - 2.3 Sub-cortical mediated spread (Path 3) - 2.4 Discussion.

## Main ideas (own words)
- Brain as a "double sphere": cortex outside, subcortical nuclei inside, white matter between. Three routes for secondary generalization: **Path 1** intracortical spread through grey matter ("oil spot"); **Path 2** white-matter cortico-cortical spread; **Path 3** cortex -> subcortical nuclei (thalamus etc.) -> diffuse projection back to cortex.
- Spreading depression (0.002-0.05 cm/s) is too slow to be the main seizure route; astrocytic Ca2+ waves are discussed in Ch. 4.
- Path 1: hippocampal slice spike propagation 30-40 cm/s, but seizure propagation 12-18 cm/s (2-3x slower because of sequential recruitment); neocortical slices 6-9 cm/s within a layer, 10-15 cm/s across columns, with spatially periodic, direction-dependent, phase-inverted and "lurching" patterns. With inhibition intact, Path 1 seizure spread is probably <= 6-18 cm/s.
- Path 2: velocity from fibre diameter (v ~ d g sqrt(-ln g) myelinated; v ~ sqrt(d) unmyelinated). Large myelinated fibres 600-900 cm/s (range 250-2800); applying the same recruitment slowing gives ~200-300 cm/s seizure spread. But 30-45% of callosal axons are unmyelinated and 40-60% of fibres may give 100-200 ms interhemispheric delays; slow paths add < 1 Hz EEG contributions (artefact-dominated band). EEG travelling waves at 10-30 cm/s have been reported (Wright & Sergejew).
- Human data: unfold cortex (~2200 cm^2, radius ~26.5 cm). Uniform radial spread gives full involvement in 1.6-53 s via Path 1 and 0.1-0.5 s via Path 2. Literature consensus 10-40 cm/s, but clinical range is wide: Jacksonian march ~0.05 mm/s (slow, polysynaptic + local inhibition); apparently primary generalized discharges with 5-50 ms interhemispheric lags (60-600 cm/s, Path 2); hippocampal seizures with > 50 s interhemispheric propagation have the best surgical outcome.
- **Path 3 is probably the fastest route to generalization**: cortex-thalamus conduction ~14 ms (~1.7 m/s), thalamus projects diffusely. Cortical after-discharges spread preferentially to subcortex. Subcortical stimulation does not start seizures but modulates them (cerebellum, caudate, centromedian thalamus, vagus/NTS). Gating structures (dentate gyrus, substantia nigra pars reticulata, superior colliculus, centromedian thalamus) permit or block spread. Seizure termination is simultaneous across cortex, suggesting an active subcortical stopping mechanism (thalamo-caudate circuits, brainstem).

## Key numbers
| route | seizure spread estimate |
|---|---|
| unmyelinated intracortical | 6-18 cm/s |
| myelinated white matter | 200-300 cm/s |
| human "consensus" | 10-40 cm/s |
| Jacksonian march | ~0.05 mm/s |
| cortex-thalamus | ~14 ms, ~1.7 m/s |

## Evidence type
Slice electrophysiology, anatomical fibre-diameter estimates, human clinical/iEEG latencies, animal after-discharge studies. Back-of-envelope geometry.

## Limits
- Uniform radial spread on a flattened disc is a crude geometry; recruitment-slowing factor is borrowed from slices.
- No direct human measurement of Path 3 contributions (no technique could monitor cortex-subcortex flow in 2003).

## Relevance to our project
- **Timescales for lag-based synchrony**: interhemispheric delays of 5-50 ms (fast) to 100-200 ms (slow fibres) mean that zero-lag synchrony on scalp is not the only physiological coupling; but zero lag on scalp is dominated by volume conduction. Our lag-insensitive measures (`synchrony_criticality/lag_insensitive.py`) are the right default; genuine non-zero lags in the tens of ms are physiologically plausible.
- **PPR spread**: the PPR is typically posterior at onset and may become generalized; generalization within one flash train (seconds) fits Path 2/Path 3, not slow intracortical spread. Rapid widespread spike-wave in PS patients is consistent with thalamocortical (Path 3) involvement, which scalp EEG cannot see directly (the book insists on this blind spot).
- **Avalanches**: propagation speed bounds the time bin. With 6-300 cm/s and inter-electrode distances of ~5-7 cm (10-20 system), activity can reach neighbouring electrodes in ~20 ms to ~1 s; this supports choosing bin width from the mean inter-event interval rather than a fixed small bin, and warns that a single bin cannot capture both fast (Path 2/3) and slow (Path 1) cascades.
- **Axis mapping**: Synchrony (generalization), Avalanches (spread), Power (no direct link).
