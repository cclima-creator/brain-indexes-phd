# Ch. 6 - Electrocorticographic Coherence Patterns of Epileptic Seizures (V.L. Towle, F. Ahmad, M. Kohrman, K. Hecox, S. Chkhenkeli), pp. 69-81

- Read status: FULL (colour coherence maps only via captions).

## Sections
6.1 Lateral coherence - 6.2 ECoG recordings - 6.3 Ictal coherence - 6.4 Interictal coherence.

## Main ideas (own words)
- Lateral coherence = magnitude-squared coherence across cortical sites, per frequency band, with an associated phase lag (direction/timing of flow). Coherence falls with distance (more at high frequencies) and rises during seizures (especially at high frequencies).
- Methods: 8x8 subdural grids, mastoid/forehead reference, 1-5 s segments, bands delta 1-4, theta 4-7, alpha 7-13, beta 13-30, gamma 30-70 Hz (text has a typo "30-10"); all N(N-1)/2 pairs, drawn as lines with width ~ coherence.
- Case 1 (hemimegalencephaly, 45 s seizure, 5 Hz spike-wave slowing then abrupt stop): seizure behaves as a **unitary coherent** phenomenon across distant patches; **interictally the seizing area was incoherent with surroundings and internally low-coherent ("functionally disconnected")**, then became synchronous in the seizure (ictal and interictal maps complementary).
- Case 2 (tuberous sclerosis, 96 s seizure): raw EEG suggests a migrating seizure; coherence shows **two incoherent regions** taking turns rather than one travelling wave. Interictally, coherence was *increased* in the region that would seize; no ictal coherence pattern because the seizure was not unitary.
- Other cases: interictal delta coherence > 0.7 revealed a second independent frontal focus (with cell loss where coherence dropped and hypertrophic cells where coherence was high); pathological coherence between a mesial temporal tumour and language cortex during epileptiform periods explained transient aphasia; in an AVM case, interictal coherence linked the lesion to a quiet anterior area that started spiking after resection (coherence "heralded" a post-resection focus).
- Coherence is reduced by noise and by nonlinear coupling, so it is a partial descriptor; still, linear coherence captures much.

## Key equation
Coherence gamma(f) = |S_xy(f)| / sqrt(S_xx(f) S_yy(f)) (magnitude; squared version often used; "like r^2").

## Evidence type
Paediatric and adult clinical ECoG case series (n of a few patients), qualitative.

## Limits
Anecdotal; common reference contaminates coherence; no surrogate/statistical thresholds; interictal coherence can go up or down in the future seizure area depending on the case, so there is no consistent marker.

## Relevance to our project
- **Synchrony axis direction is not fixed**: the pre-transition network can be hypo- or hyper-coherent. For PS vs NPS baseline (pre-IPS) comparisons, do not assume PS = higher synchrony; both "disconnected" and "hyperconnected" phenotypes exist.
- **Apparent propagation can be alternation of incoherent sources**: on our 19-channel reconstructed scalp, apparent spread of a PPR across the head may be several sources switching, not a wave. Phase-lag consistency (directional measures) is needed before calling it propagation.
- **Scalp constraint**: common reference and volume conduction inflate coherence much more on scalp than on ECoG; use average/REST reference and lag-insensitive measures (imaginary coherency, wPLI), and with 5 ICA components, compute synchrony at the component level or between distant regions only.
- **Provocation reveals hidden coupling**: "areas that look normal but become epileptic with stimulation" is the logic of IPS; coherence changes during IPS (not only at rest) are where PS-NPS differences should be largest.
