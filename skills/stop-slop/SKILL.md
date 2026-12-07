---
name: stop-slop
description: Review Chinese or English blog prose for machine-written patterns, and Chinese dialogue, fiction, or roleplay for 鱼八股, 言情八股, and repetitive gestures. Use for diagnosis or targeted revision. Preserve source facts, authorial voice, and established story facts.
---

# Remove generic machine prose

Use this for a focused prose pass. For blog work, read the site's `blog-config.md` and local `brand-voice` profile when available. For standalone dialogue or fiction, use the supplied scene, speaker, and genre context.

## Chinese prose baseline

For Chinese articles, apply the practical guidance in [`awesome-humanizer-zh`](https://github.com/Aleph-000/awesome-humanizer-zh/blob/main/SKILL.md) as a source-informed checklist. Use the detailed examples and scan vocabulary in [humanizer-zh.md](references/humanizer-zh.md):

- Delete filler phrases, break formulaic structures, vary rhythm, trust the reader, remove slogan-like sentences, and preserve appropriate personality.
- Give unfamiliar people, scenes, quotations, examples, and background enough context before analyzing them.
- Prefer concrete actions, inputs, outputs, logs, and observable details over abstract praise, inflated importance, or repeated `“XX感”` summaries.
- Reduce mechanical hooks, empty transitions, forced `“不是……而是……”` contrasts, repeated section conclusions, and one-sentence paragraphs that only announce significance.
- Check for compressed or unfamiliar word combinations, especially single-character verbs or adjectives used only to sound concise; rewrite them only when the full sentence becomes more natural.
- Do not insert reader reactions, fake warmth, stock empathy, or a more serious voice. Keep the writer's uncertainty, humor, questions, and changes of mind when they are present.

The scan vocabulary is advisory rather than a phrase blacklist. A single contrast, short paragraph, list, passive sentence, or punctuation mark is not enough to justify an edit. Site-specific `writing_rules`, factual evidence, technical identifiers, and the author's actual voice always take precedence.

## Chinese dialogue and narrative

- For templated acknowledgments, canned reversals, and series of clipped sentences, read [fish-style.md](references/fish-style.md). Apply it to original blog prose or conversational passages when those symptoms occur.
- For fiction, romance, and roleplay narration, read [fiction-style.md](references/fiction-style.md). Apply both references when a scene contains affected dialogue and narration. Preserve the difference between quoted source material and editable character dialogue.
- For a candidate list, pass editable Chinese prose to `python scripts/scan_zh_patterns.py PATH --mode all` (relative to this skill directory). Use `fish` or `fiction` for one pass. Scan a plain-text excerpt with protected material replaced by blank lines to keep line numbers, or use `-` for UTF-8 stdin. Confirm every hit in context and review structures and story causality manually.
- When the user asks for a review or the requested action is ambiguous, report the strongest findings with location, original wording, and a suggested change. Apply local edits when asked to revise. For new text, run the relevant checks before returning it.

## Workflow

1. Create a one-line brief: language, audience, purpose, and domain terms that must remain exact.
2. Mask fenced code, commands, equations, tables with data, quoted source text, URLs, and front matter. Editable fictional dialogue remains in scope.
3. Scan for filler openers, empty conclusions, stacked hedges, repeated contrast templates, forced triples, uniform sentence rhythm, over-explanation, fake certainty, generic value claims, chatbot citation artifacts, and needless typography.
4. Verify semantic anchors before and after editing: claim, polarity, causation, quantifier, negation, number, date, and citation. If an edit would change one, preserve the original or flag it for verification.
5. Use light edits first: delete filler, replace a vague verb with a concrete one, merge repeated sentences, vary rhythm naturally, and restore the author's actual experience. Do not add personality that was not present.
6. Report only strong findings and clearly marked suggestions. A single em dash, contrast, passive sentence, or three-item list is not evidence of machine writing. Never issue an AI-authorship verdict from style alone.

## Bubblevan-specific constraints

- Apply the target blog's Chinese writing rules before generic English style advice.
- Preserve exact commands, paths supplied by the author, logs, mathematical notation, paper titles, and technical identifiers.
- Prefer concrete observations and explicit uncertainty over polished but unsupported explanations.
- Use [prose-patterns.md](references/prose-patterns.md) for the compact checklist and false-positive boundaries.
