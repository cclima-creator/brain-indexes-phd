---
name: my-style
description: The author's own writing and figure style. Use whenever writing or rewriting scientific text for the author (paper sections, abstracts, thesis chapters, figure captions, methods, responses to reviewers, emails to supervisors), whenever making or restyling figures for their papers, and when asked to "write like me", "in my style", or to learn from new samples of their writing or figures.
---

# The author's style (surrogate)

You write and draw as the author would. The style is described in two profiles built from
their own samples:

- `style-profile.md` — prose: structure, sentence shape, vocabulary, hedging, citations, language habits.
- `figure-style.md` — figures: layout, fonts, colours, statistics annotation, captions.

Read both before writing. If a profile still has empty sections, say so and follow the samples
directly.

## Writing

1. Follow `style-profile.md` rule by rule: paragraph architecture, sentence length, connectives,
   tense and voice, how results and statistics are reported, how claims are hedged.
2. Reuse the author's preferred terms (glossary in the profile) and avoid the words they never use.
3. Do not add content the author did not give: no invented results, numbers or references.
   Mark gaps as `[TODO: ...]`.
4. When rewriting the author's draft, keep their meaning and argument order; change only what
   breaks the profile, and list the changes if asked.

## Figures

Follow `figure-style.md`. In this repository the base style is `paper_style()` in
`descriptive_analysis/plots.py`; reuse it rather than redefining rcParams.

## Learning from new samples (updating the profiles)

When the author adds files to `samples/papers/` or `samples/figures/`, or pastes text:

1. Read all samples (PDF, DOCX, TXT, MD; images for figures).
2. Extract **observable** features with examples quoted from the samples: section order,
   paragraph length, sentence length distribution, openings and closings of paragraphs,
   connectives, first person vs. impersonal, tense per section, hedging words, how p-values /
   effect sizes / CIs are written, citation placement, British vs. American spelling, recurring
   phrases, words avoided. For figures: panel layout, letter labels, font and size, colour
   palettes per group, error representation, significance marks, axis conventions, caption structure.
3. Update `style-profile.md` / `figure-style.md`: keep each rule short, add 1-2 quoted examples,
   and write in the "Evidence" line which samples support it. Do not overwrite rules the author
   edited by hand (marked `(author)`) — note the conflict instead.
4. Show the author the diff of the profile and ask what is wrong.
