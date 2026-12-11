# Universal critical dynamics in high resolution neuronal avalanche data
- Nir Friedman, Shinya Ito, Braden A. W. Brinkman, Masanori Shimono, R. E. Lee DeVille, Karin A. Dahmen, John M. Beggs, Thomas C. Butler, 2012, Physical Review Letters 108:208102. DOI: 10.1103/PhysRevLett.108.208102
- Drive: not on Drive
- Type: empirical (cultured cortical networks, single-neuron resolution)
- Read: abstract only — full text not accessible

## Question
Are cultured cortical networks critical in the sense of non-equilibrium phase transitions (beyond power-law distributions)?

## Data and methods
(Abstract) neuronal network data at the individual-neuron level (high-density MEA cultures); analysis in the framework of non-equilibrium phase transitions: avalanche shapes, size/duration distributions, scaling relations. Numbers not available.

## Main results
Mean temporal profiles of avalanches of very different durations collapse onto a single universal scaling function (shape collapse); approximate power laws in sizes and durations; samples in subcritical and supercritical phases; scaling laws between anomalous exponents hold.

## Claims and evidence
Strongest-type evidence for criticality in vitro: shape collapse + exponent relation (crackling noise), not only power laws.

## Limitations and criticisms
Abstract only. In vitro (no input, separation of timescales); later work showed shape collapse and exponent relations can also arise in non-critical/neutral or time-varying-drive models (Touboul & Destexhe 2017; Priesemann & Shriki 2018).

## Relevance to this project
Methods checklist: shape collapse and (τ_t − 1)/(τ − 1) = 1/σνz relation are the tests we should run in addition to exponent fits (Arviv 2015 found the relation failing in MEG). Our pipeline should output avalanche profiles (`branching_ratio.avalanche_profiles`) for collapse.

## Key equations
(Standard, not read here) ⟨S⟩(T) ∝ T^(1/σνz); (τ_t − 1)/(τ − 1) = 1/σνz.

## Related papers cited that we should know
Sethna, Dahmen & Myers 2001 (crackling noise); Beggs & Plenz 2003.
