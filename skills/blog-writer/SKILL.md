---
name: blog-writer
description: Draft a new technical learning article for a configured Hugo blog from an approved topic brief, the author's answers, and verified project evidence. Use when the user asks to write or draft a new blog post. Do not use to edit an existing post or to invent research, results, citations, or personal motivation.
---

# Write a technical learning post

Create one new Markdown article in the configured blog only after the angle is clear. Load `blog-config.md`, its `writing_rules`, and the relevant existing articles before drafting.

## Workflow

1. Resolve `content_root`, filename convention, URL convention, front matter schema, and local state paths from `blog-config.md`.
2. Search the corpus for overlap. Read related articles enough to state what this post adds and which internal links are real.
3. If no approved topic brief exists, ask focused questions about the concrete event, the reader takeaway, the evidence, the decision, and the out-of-scope material. Never fill missing answers with plausible biography.
4. Build an internal evidence ledger. Label each important statement as verified run/result, log-based inference, deliberate choice, planned work, or unknown. Preserve exact commands, filenames, errors, times, counts, and citations when supplied.
5. Draft the article with the target schema. Start from the real event or result. Make each section answer one concrete question and end with the current result or limitation. Use plain prose, practical details, and short illustrative code blocks.
6. Add only front matter fields supported by the target schema. Do not import `categories`, `type`, `weight`, or `related` from another Hugo site without evidence that this site's templates use them.
7. Re-read the complete file. Check that claims match the evidence ledger, future work is marked as future work, internal links resolve, and no section merely repeats an earlier conclusion.

## Handoff

Return the path and a short evidence/status summary. Recommend `blog-editor` for the article-level pass and `blog-keeper` for repository-wide integrity. Do not claim that Hugo passed unless the build was actually run.

See [article-contract.md](references/article-contract.md) for the output contract.
