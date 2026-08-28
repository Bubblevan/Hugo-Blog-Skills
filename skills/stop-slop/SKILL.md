---
name: stop-slop
description: Detect and remove generic machine-written patterns from Chinese or English technical blog prose while preserving facts, uncertainty, code, citations, and the author's stance. Use during drafting, editing, or a final prose pass when text sounds templated or over-polished. Do not use to rewrite code or declare that a human wrote a passage.
---

# Remove generic machine prose

Use this as a focused prose pass inside the article workflow. Read `blog-config.md` and, when available, the local `brand-voice` profile before editing.

## Workflow

1. Create a one-line brief: language, audience, purpose, and domain terms that must remain exact.
2. Mask fenced code, commands, equations, tables with data, quoted source text, URLs, and front matter. Do not count those regions as prose signals.
3. Scan for filler openers, empty conclusions, stacked hedges, repeated contrast templates, forced triples, uniform sentence rhythm, over-explanation, fake certainty, generic value claims, chatbot citation artifacts, and needless typography.
4. Verify semantic anchors before and after editing: claim, polarity, causation, quantifier, negation, number, date, and citation. If an edit would change one, preserve the original or flag it for verification.
5. Use light edits first: delete filler, replace a vague verb with a concrete one, merge repeated sentences, vary rhythm naturally, and restore the author's actual experience. Do not add personality that was not present.
6. Report only strong findings and clearly marked suggestions. A single em dash, contrast, passive sentence, or three-item list is not evidence of machine writing. Never issue an AI-authorship verdict from style alone.

## Bubblevan-specific constraints

- Apply the target blog's Chinese writing rules before generic English style advice.
- Preserve exact commands, paths supplied by the author, logs, mathematical notation, paper titles, and technical identifiers.
- Prefer concrete observations and explicit uncertainty over polished but unsupported explanations.
- Use [prose-patterns.md](references/prose-patterns.md) for the compact checklist and false-positive boundaries.
