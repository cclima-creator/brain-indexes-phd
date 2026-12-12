---
name: dreaming
description: Offline consolidation ("dreaming") of an expert agent's knowledge. Use when asked to consolidate, integrate, tidy or "dream" over an expert's reading notes - merge duplicates, reconcile contradictions, extract the key numbers and methods, update the synthesis, the open questions and the implications for this project's code. Runs on one skill folder at a time (criticality-literature, dynamical-systems-brain, epilepsy-dynamics, ieeg-epilepsy, photosensitivity-ppr, ayahuasca-states, neuro-foundations).
---

# Dreaming: consolidating an expert's memory

Reading notes pile up paper by paper. Dreaming turns them into knowledge the expert can use in
one read, as sleep consolidates the day. It never adds new literature and never edits code.

## Input
One skill folder `.claude/skills/<skill>/references/` (papers/, books/, INDEX.md, reading lists,
open_questions.md) plus `.claude/skills/<skill>/synthesis.md` if it exists.
Read only notes added or changed since the date in the synthesis header (git log tells which);
on the first pass read them all.

## Output (in the same skill folder)
1. `synthesis.md` — rewritten, at most ~400 lines, with a header `Consolidated: <date>, <n> notes`:
   - **Settled points**: what most papers agree on, with the 2-4 best citations each.
   - **Contested points**: positions, who holds them, the evidence on each side.
   - **Key numbers**: exponents, thresholds, bins, m and τ values, effect sizes, with source.
   - **Methods checklist**: what a correct analysis must do, and what our code does differently
     (point to file and function; ask `project-4axes` facts, do not guess).
   - **Implications for our data**: PS vs NPS under IPS, ayahuasca vs placebo, the 4 axes.
   - **Gaps**: papers with no full text, topics with no notes yet.
2. `references/open_questions.md` — merge duplicates, add new questions from the notes, keep numbering.
3. `references/papers/INDEX.md` — one row per note, no duplicates, no "(see note)" placeholders.
4. A short list of problems found (duplicate notes, contradictions between notes, notes that cite
   numbers missing from the paper, wrong file names): write it at the end of synthesis.md under
   **Housekeeping**; do not delete notes.

## Rules
- Use only what is in the notes; mark your own inferences as such.
- Cross-skill: link to notes in other skills instead of copying them.
- Criticality claims follow `criticality-literature` (reverberating regime, null models).
- Keep the token cost low: one agent per skill, no web searches.
