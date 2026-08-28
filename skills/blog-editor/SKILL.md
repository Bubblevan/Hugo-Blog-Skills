---
name: blog-editor
description: Review or explicitly edit an existing Hugo technical learning article for factual discipline, front matter, structure, clarity, and source-derived voice. Use when the user asks to review, proofread, trim, or improve a blog post. Do not use to create a new article or to perform a repository-wide integrity audit.
---

# Review a technical learning post

Load `blog-config.md`, the target article, its `writing_rules`, and related articles before suggesting or applying changes. Default to advisory mode. Edit only when the user explicitly asks for edits or accepts the proposed changes.

## Six review lanes

1. **Evidence:** distinguish verified behavior, inference, design choice, plan, and unknown. Flag unsupported numbers, motivations, causal claims, citations, and present-tense claims about unfinished work.
2. **Knowledge depth:** for equations and mechanisms, check that notation is interpreted, the mechanism is explained, the consequence is stated, and required connections are grounded. Compare `Shape promised X -> Beats carried X -> Draft rendered X` for rich payload and flag silent loss. Do not replace derivation with a slogan.
3. **Rhythm:** run `scripts/prose_metrics.py`; report single-sentence runs and heading fragmentation as structural warnings, not absolute bans on short paragraphs.
4. **Structure:** check the real event or question, Macro Section hierarchy, one argument per section, useful code/log excerpts, current result or limitation, and a concrete ending.
5. **Author presence:** check sourced author anchors, questions, mistakes, decisions, experiments, and connections. Preserve them when present; never invent first-person experience.
6. **Machine prose:** run the focused `stop-slop` pass for filler, repeated templates, and empty claims. Keep a phrase when it adds information or a valid contrast.

Then check front matter and local links/assets. Hand off the full repository audit to `blog-keeper`.

## Non-negotiable rules

- Do not improve fluency by changing meaning, stance, uncertainty, dates, numbers, or citations.
- Do not add generic introductions, marketing claims, fake anecdotes, or a summary that adds no information.
- Keep code blocks and commands byte-for-byte unchanged unless the user asks for code edits.
- Do not force a single front matter schema onto legacy and current articles. Preserve the target article's convention.
- Do not treat paragraph count, short paragraphs, or a phrase blacklist as standalone correctness rules.
- Do not collapse multiple conceptual transitions into one paragraph merely to lower a metric.

See [editorial-checklist.md](references/editorial-checklist.md).
