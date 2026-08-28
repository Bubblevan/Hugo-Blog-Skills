---
name: blog-editor
description: Review or explicitly edit an existing Hugo technical learning article for factual discipline, front matter, structure, clarity, and source-derived voice. Use when the user asks to review, proofread, trim, or improve a blog post. Do not use to create a new article or to perform a repository-wide integrity audit.
---

# Edit a technical learning post

Load `blog-config.md`, the target article, its `writing_rules`, and related articles before suggesting or applying changes. Default to advisory mode. Edit only when the user explicitly asks for edits or accepts the proposed changes.

## Review order

1. Check the file path, filename date, front matter delimiters, schema fields, publication status, and URL-relevant metadata.
2. Check evidence discipline: distinguish observed behavior, inference, design choice, plan, and unknowns. Flag unsupported numbers, motivations, causal claims, citations, and present-tense claims about unfinished work.
3. Check structure: real event first, one question per section, logical headings, useful code/log excerpts, current result or limitation at section ends, and a concrete ending.
4. Check clarity and voice using the blog's rules, then run the focused `stop-slop` pass. Preserve Chinese prose, English technical terms, equations, commands, logs, quoted text, and intentional fragments.
5. Check internal links and referenced assets that occur in the article. Verify targets against the configured roots. Hand off the full repository audit to `blog-keeper`.
6. Deduplicate findings and report them by severity and line. Separate objective errors from subjective wording suggestions. Apply only selected fixes, then re-read the full file.

## Non-negotiable rules

- Do not improve fluency by changing meaning, stance, uncertainty, dates, numbers, or citations.
- Do not add generic introductions, marketing claims, fake anecdotes, or a summary that adds no information.
- Keep code blocks and commands byte-for-byte unchanged unless the user asks for code edits.
- Do not force a single front matter schema onto legacy and current articles. Preserve the target article's convention.

See [editorial-checklist.md](references/editorial-checklist.md).
