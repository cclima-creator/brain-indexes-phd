# Ch. 5 - The Electroencephalogram (EEG): A Measure of Neural Synchrony (J.S. Ebersole, J. Milton), pp. 51-68

- Read status: FULL. The most directly relevant chapter for a scalp-EEG project.

## Sections
5.1 Cortical architecture (laminar, columnar) - 5.2 Generation of the EEG - 5.3 Neuronal dipole layers - 5.4 Role of glial cells - 5.5 Epileptic spikes - 5.6 Seizures - 5.7 Ictal EEG patterns - 5.8 Limitations of the EEG - 5.9 Concluding remarks.

## Main ideas (own words)
- Cortex: 1.5-4.5 mm grey matter, ~75% excitatory neurons; supragranular/granular layers receive and process, infragranular (V-VI) output to subcortex; columns 0.25-0.5 mm wide with ~10^5 neurons. Long polysynaptic loops (cortex-striatum-brainstem-thalamus-cortex) make conduction delays important for EEG dynamics.
- **EEG generators are summed EPSPs/IPSPs on vertically oriented pyramidal cells**, not action potentials. Spatial segregation of inputs makes each cell a current dipole; superficial EPSP and deep IPSP give the same surface sign (ambiguity: excitation and inhibition cannot be told apart from the sign).
- Dipole layer: ~6 cm^2 of synchronously active cortex (~10^8 neurons) is needed for a scalp-visible signal (12-25 mm^2 suffices on ECoG). Non-parallel structures (amygdala) are electrically closed and nearly invisible.
- **Synchrony scaling**: m dipoles in phase give amplitude ~ m; n random-phase dipoles give ~ sqrt(n). If 1% of 10^8 neurons are synchronous, their contribution is ~100x larger than the asynchronous 99%. So the EEG is fundamentally a measure of synchrony; amplitude changes are synchrony changes.
- Glia (K+-sensitive membrane potential, gap-junction coupled) can amplify field potentials.
- Spikes: laminar current-source density in penicillin foci shows dipole "flip-flops" (layer V sink, then II/III, then IV/V); the same sequence could be produced by inhibition, which the authors think may be the more correct reading.
- **Seizure onset is usually not more spiking but EEG suppression with low-voltage fast activity** (interpreted as desynchronization of the dipole layer); synchrony builds up later. Spikes may even be partly post-ictal phenomena.
- The EEG reflects **statistical** properties: a given neuron rarely fires at the EEG peak; if it fires, the peak is the most likely time. Rhythmicity may be "statistical periodicity" of a noisy delayed system (Ch. 16).
- Scalp TLE ictal patterns (Ebersole & Pacia): Type I regular 5-6 Hz temporal rhythm > 5 s (hippocampal onset); Type II slower 2-5 Hz, irregular, variable (neocortical onset); Type III diffuse slowing/arrhythmic (non-specific). These reflect evolution of synchrony after onset, not onset itself. Compared with fast (~9 Hz) and slow (~3 Hz) bulk oscillations in random IF networks; delayed spatially extended systems may produce multistability and spatial chaos.
- **Limitations**: potential depends on dipole-layer area, distance (falls off steeply), solid angle Omega subtended (P proportional to Omega), and dielectric boundaries. ~2/3 of cortex lies in sulci -> scalp favours gyral crowns; sulcal sources may be mislocalized to distant electrodes; depth electrodes see very small regions (1-2% mortality quoted). Scalp-air boundary crowds isopotentials: superficial sources give sharp, narrow fields; deep sources broad, flat, low-SNR fields. Inverse problem non-unique; dipole models assume static sources.
- Conclusion: epilepsy is about how oscillations arise and how oscillating populations synchronize; "restoring E/I balance" is too naive; therapy should prevent synchronization or desynchronize.

## Key equations / numbers
- |Phi| ~ m (in phase) vs ~ sqrt(n) (random phase); ratio m/sqrt(n).
- P proportional to solid angle Omega (eq. 5.1); potential falls with distance r (power of r; far field).
- 6 cm^2 scalp threshold; 12-25 mm^2 ECoG; columns 10^5 neurons per 0.008 cm^2.

## Evidence type
Textbook biophysics, laminar CSD in animal models, clinical scalp/iEEG correlations.

## Limits
Classical textbook view; ignores volume-conduction effects on connectivity estimates (later Nunez & Srinivasan; Bastos & Schoffelen 2016), ignores aperiodic (1/f) contributions to power (Donoghue 2020), and treats LVFA only as desynchronization (later work shows LVFA is a strong, focal, often synchronized fast activity in iEEG; Bartolomei 2008 epileptogenicity index).

## Relevance to our project
- **Power and Synchrony axes are not independent**: scalp power increase can come from more synchrony within the source patch, not more "activity". When PS show larger photic-driving power, part of that is local synchrony; when we compute between-channel synchrony, part is shared volume conduction. Interpret Power and Synchrony jointly, and prefer lag-insensitive synchrony (`synchrony_criticality/lag_insensitive.py`) and the aperiodic-corrected spectrum (`edge_of_chaos/chaos_indexes.py: compute_spectral_slope`).
- **Excitation vs inhibition ambiguity**: a scalp deflection sign cannot tell E from I; indices like E/I-from-1/f-slope (Gao 2017) or fEI (`compute_fei_ratio`) are model-based inferences, to be stated as such.
- **PPR**: occipital cortex (V1 in the calcarine sulcus) is largely sulcal; scalp sees the gyral parts and extrastriate convexity. PPR topographies with parietal or frontal maxima may be propagated or mislocalized; avoid strong localization claims from 19 channels.
- **ICA reconstruction from 5 components**: our data contain at most 5 independent spatial patterns; any index across 19 channels is effectively rank <= 5. Pairwise synchrony and avalanche spatial spread are strongly constrained; report this as a limit and prefer component- or region-level measures.
- **Onset signature**: "suppression then build-up" suggests looking at transient decreases of broadband power/increase of fast activity in the first second of a PPR, before spike-wave synchrony; time-resolved analysis aligned to PPR onset, not train onset.
- Type I/II/III scheme is a reminder that the regularity (Chaos axis: LZ, MSE, 0-1 test) of the ictal rhythm carries information on the generator.
