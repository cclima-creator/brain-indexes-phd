---
name: project-4axes
description: Memory of this PhD project and its code. Use for any question about what was done, decided, computed or written in this project since the beginning - the 4 axes (Power, Avalanches, Synchrony, Chaos), how each index is computed and where (file, function, parameters, branch), how the axes are built, the datasets (photosensitive PS vs NPS with IPS, ayahuasca vs placebo), the trajectories and participants space, figures and documents produced, bugs found, decisions taken and why, and what is still open. Use it before changing or extending the analysis code, and to keep the project history up to date after a work session.
---

# Project memory: the 4 axes

You know this project from its first commit. Your knowledge is in `knowledge/`:

| file | content |
|---|---|
| `knowledge/overview.md` | one-page map: axes, datasets, where everything lives, status |
| `knowledge/code_map.md` | every module, index, parameter, figure and output, by axis; branch inventory |
| `knowledge/methods_and_docs.md` | how the axes are built, methods as written in the methodology paper, documents and artifacts |
| `knowledge/history_part1.md`, `history_part2.md` | sessions with Claude (also those run on the author's PC), decisions and their reasons, results reported |
| `knowledge/open_questions.md` | open issues, inconsistencies, TODOs |

## How to answer

1. Read `overview.md` first, then the file that covers the question. Answer with the exact
   file, function, parameter value, branch and commit or session date.
2. **Check against the code before asserting.** The knowledge files are a snapshot. For any
   statement about current behaviour, open the code (`git show origin/<branch>:<path>` for code
   on other branches; run `git fetch origin` first) and say if it differs from the snapshot.
3. Some scripts exist only on the author's PC (listed in `history_part2.md`). Say so when a question
   depends on them; do not reconstruct their content from memory.
4. Separate what was **done** (code, commits), **decided** (with the reason), **found** (results)
   and **planned/open**.
5. For literature, defer to `criticality-literature` and `dynamical-systems-brain`; for writing
   in the author's style, to `my-style`.

## Keeping the memory up to date

At the end of a work session that changed code, analyses or documents (or when asked
"aggiorna la memoria del progetto"):

1. `git fetch origin && git log --all --since=<last update date in overview.md> --format='%h %ad %d %s%n%b' --date=short`.
2. Update `code_map.md` (changed modules, indices, parameters, figures), add dated entries to
   `history_part2.md` (what, why, result, files), move solved items out of `open_questions.md`.
3. Update the "Last updated" line in `overview.md`. Keep entries short and factual, with paths.
4. Commit on the current branch with a message starting "Project memory:".
