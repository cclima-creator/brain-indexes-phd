# Reading notes: index

| file | authors year | title | type | takeaway |
|---|---|---|---|---|
| beggs_2003_neuronal_avalanches.md | Beggs & Plenz 2003 | Neuronal Avalanches in Neocortical Circuits | empirical + model | Size exponent −1.5 and σ = 1.04 at bin = mean IEI (~4 ms), threshold ~−2.9 SD; LS fits without goodness-of-fit; exponent depends on bin. |
| clauset_2009_power_law_distributions.md | Clauset, Shalizi & Newman 2009 | Power-law distributions in empirical data | method | MLE + KS xmin + bootstrap p (≥2500, reject if p ≤ 0.1) + Vuong/nested LR; `power_law.py` defaults differ (n_boot 200, xmin 'min'). |
| clauset_2009_project_summary_it.md | (project summary) | Riassunto tecnico Clauset 2009 | secondary summary | Contains errors (17/24 datasets, not "half"); not to be cited. |
| poil_2008_avalanche_oscillations_branching.md | Poil, van Ooyen & Linkenkaer-Hansen 2008 | Avalanche dynamics of human brain oscillations | empirical MEG + model | Alpha-burst lifetimes like critical branching, but LRTC (DFA ≈ 0.8) outlast bursts. |
| lombardi_2021_lrtc_avalanches_eeg_meg.md | Lombardi, Shriki, Herrmann & de Arcangelis 2021 | LRTC in broadband resting activity revealed by avalanches | empirical EEG/MEG | τ depends on threshold (< ~3.4 SD) and bin (1.70 → 1.36 for 4 → 20 ms); DFA of size sequence ≈ 0.7 robust. |
| worrell_2002_soc_epileptic_hippocampus.md | Worrell et al. 2002 | Evidence for SOC in human epileptic hippocampus | empirical iEEG | LS power laws over ~1.5 decades; weak evidence by current standards. |
| sorrentino_2021_functional_repertoire_parkinson.md | Sorrentino et al. 2021 | Flexible brain dynamics in Parkinson's disease | empirical MEG | Smaller avalanche repertoire in PD; bin chosen to give σ = 1 (circular). |
| bruining_2020_fei_excitation_inhibition.md | Bruining et al. 2020 | fE/I from critical brain dynamics in ASD | method + model + EEG | fE/I = 1 − r(amplitude, normalized fluctuation), 5 s windows, DFA > 0.6 gate; paper fits DFA 2-30 s (repo 1-10 s). |
| munoz_2018_colloquium_criticality_living_systems.md | Muñoz 2018 | Colloquium: criticality and dynamical scaling in living systems | review | (see note) |
