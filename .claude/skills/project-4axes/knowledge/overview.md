# Project overview (read first)

Last updated: 2026-12-10 (built from git history of all branches, methodology documents and 24 past Claude sessions).

## What the project is
PhD project quantifying brain dynamics from scalp EEG along **4 axes**: **Power** (spectral),
**Avalanches** (criticality: avalanches, power laws, branching, repertoire, Fano), **Synchrony**
(Kuramoto, PLV/PPC, lag-insensitive wPLI/iCOH, metastability), **Chaos** (0-1 test, λmax,
LZ, entropy, DFA, fE/I, aperiodic slope). Plus avalanche dynamics (state space, transitions).
Goal: a published tool (pip package + HTML viewer; methodology paper v4, target Frontiers in
Bioinformatics / J Neurosci Methods; later JOSS).

## Datasets
- **Photosensitive (IPS)**: PS vs NPS patients under intermittent photic stimulation, channels
  rebuilt from 5 ICA components, epochs eyes open / closed; PPR transitions of single patients
  (e.g. 9119460). Group assignment was revised in late November: earlier group results must be re-run.
- **Ayahuasca vs placebo**: 16 channels, 250 Hz, 5 s epochs, PRE / DURING (60 min) / POST,
  19 participants; paired statistics (Friedman, Wilcoxon, rank-biserial r).
- Planned: autism (empty package).

## How the axes are built (two methods coexist)
1. Frozen group space v2 (`definition.py`, 5 Nov, PC-only): four composites with theory signs,
   z-scored against a reference, scaled to −1..1 — reusable on new data.
2. PC1 per category after redundancy pruning (|ρ| ≥ 0.8), rank/z-scoring; sign set so the anchor
   loads positive (rel_delta, sigma_bins, gs_norm, lzc) — participant spaces and methodology paper.

## Where things are
| what | where |
|---|---|
| generic modules | `avalanche_criticality/`, `synchrony_criticality/`, `edge_of_chaos/`, `avalanches_dynamics/`, `descriptive_analysis/` (main) |
| most advanced code (psychedelics, power-law goodness, segments, multitaper) | branch `origin/data/5compo-input` (not merged) |
| PPR 4D topography | branch `origin/claude/keen-albattani-c5lt9z` (+ unpushed commits on the PC) |
| methodology paper v4, axes workflow | branch `origin/claude/vibrant-rubin-ak2tyk`, Drive |
| TrajPy guide (trajectories in 4D) | branch `origin/claude/admiring-fermi-fajclz` |
| participant/criticality spaces, ppr_transition, SDLE, presentation html | **only on the author's PC** |
| project diary | Claude Doc https://claude.ai/artifact/9BkDsKknQG6gwoyc9Ewbne (Stop hook + doc-updater on the PC) |
| file-by-file explainer | artifact "Code Update Explained" https://claude.ai/artifact/8M2HBmKjDbWMJHoTqsHs4f (stale: describes d878fd7) |

## Files in this folder
`code_map.md` (code by axis, parameters, decision log by commit), `methods_and_docs.md`
(axis construction and methods as written), `history_part1.md` / `history_part2.md`
(the 24 sessions, decisions, results), `open_questions.md` (problems to solve).
