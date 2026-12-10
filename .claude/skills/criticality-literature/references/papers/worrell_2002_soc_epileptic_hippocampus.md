# Evidence for self-organized criticality in human epileptic hippocampus
- Gregory A. Worrell, Stephen D. Cranstoun, Javier Echauz, Brian Litt, 2002, NeuroReport 13(16):2017–2021. DOI not printed in the text.
- Drive: https://drive.google.com/file/d/1MaZqQmL28dbJyrjZtP6433S-CDazG5eo/view
- Type: empirical (intracranial EEG)
- Read: full (5 pages).

## Question
Do interictal energy fluctuations and inter-event times in the seizure onset zone of human mesial temporal lobe epilepsy follow power laws, as expected for SOC?

## Data and methods
- 7 consecutive patients with medication-resistant temporal lobe epilepsy, depth electrodes (6 contacts, 1 cm apart); seizure onset zone in mesial temporal lobe (left hippocampus 5, right 2).
- Interictal = > 4 h from any seizure; wakefulness. Control region: contralateral without epileptiform discharges.
- Recording: 64-channel Nicolet BMS-5000, 12-bit, referential to one extracranial reference, band-pass 0.1–100 Hz, 200 Hz sampling. Analysis on **bipolar** montage (adjacent contacts) to remove common-mode artefacts.
- Energy: ⟨E[j]⟩ = (1/N) Σ V²[i] over 0.25 s windows (N = 50 samples) with 0.045 s overlap.
- Distributions: P(E) ∝ E^(−δ) for large energy fluctuations; P(Δt) ∝ Δt^(−γ) for quiescent time between consecutive large fluctuations. 1 h segments shown; averages from 5 h random artefact-free interictal iEEG per subject. Exponents by **least squares** on the PDFs; R² as fit quality. 10 pre-seizure hours (1 h before onset) also inspected.
- Null: analytical threshold-crossing of Gaussian noise (predicts δ < 1 and γ = 0.5); simulated Gaussian noise with same mean and variance.

## Main results
- Power-law scaling over ~1.5 decades of energy. Example patient 1: δ = 1.9, γ = 2.2 (Fig. 3).
- Table 1 (mean ± s.e.): δ from 1.7 ± 0.1 to 4.1 ± 0.2; γ from 1.9 ± 0.2 to 3.5 ± 0.4; R² 0.85–0.98; P < 0.0001. Patient-specific, not universal exponents.
- Sites outside the onset zone: lower energies, limited range of fluctuations.
- Pre-seizure records: power law over higher energies (longer complex discharges).
- Gaussian-noise simulations did not show power-law scaling.

## Claims about criticality and the evidence
- Claim: SOC in the epileptic focus; interictal discharges as avalanches / energy release, possibly protective; SOC could localise the seizure network. Evidence: power-law PDFs of energy and waiting times; comparison to integrate-and-fire oscillator models (exponents 1.95–2.45 and 2.05–2.3 in simulations).
- Authors acknowledge that power-law scaling is not unequivocal proof; proving SOC would need finite-size scaling with system size, impossible here.

## Limitations and criticisms
- Own: least-squares on log–log PDFs over 1.5 decades with R² as evidence — exactly what Clauset et al. 2009 show to be insufficient. No avalanche definition (windowed energy, not propagating events); "large" fluctuation threshold for waiting times not specified in the text. Patient-specific exponents (1.7–4.1) are not what a universality class predicts. Power-law waiting times arise in many non-critical bursty processes (e.g., non-stationary Poisson). Here the signal comes from a pathological focus, so "SOC" refers to interictal discharges, not normal cortex — this sits uneasily with the view that epilepsy is a departure from criticality (supercritical).

## Relevance to this project
- Axis: Avalanches / Power (energy distribution); clinical angle for the PS vs NPS dataset (photosensitive epilepsy).
- Historical reference only for methods; not a model for our pipeline. If we report energy or amplitude distributions (descriptive_analysis amplitude deviation from Gaussian, used to set the binarization threshold in `binarization.divergence_threshold`), fit with `power_law.py` (MLE + GoF + LR) rather than least squares.
- Interpretation: heavier tails in PS during IPS could be read as "epileptiform energy release" (Worrell) or as supercritical drift; we need branching/DCC evidence, not tail shape alone.
- Our EEG constraints: scalp EEG with ~19 channels and volume conduction lacks the focal bipolar depth signal used here; scalp energy distributions are dominated by alpha and artefacts.

## Key equations / definitions
- ⟨E[j]⟩ = (1/N) Σ_{i=1}^{N} V²[i], N = 50 (0.25 s at 200 Hz).
- P(E) ∝ E^(−δ); P(Δt) ∝ Δt^(−γ).

## Related papers cited that we should know
- Bak, Tang, Wiesenfeld 1988 — SOC (Phys Rev A).
- Jensen 1998 — SOC book.
- Corral, Pérez, Díaz-Guilera, Arenas 1995 — SOC vs synchronization in integrate-and-fire oscillator lattices.
- Herz & Hopfield 1995 — earthquake-like cycles in integrate-and-fire networks.
- Diodati, Marchesoni, Piazza 1991 — power laws from threshold sampling of noise.
- Litt et al. 2001 — pre-seizure discharges (Neuron).
