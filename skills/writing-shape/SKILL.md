---
name: writing-shape
description: Turn an explicit pile of technical notes, research, logs, code evidence, or an existing topic brief into an approved article information architecture. Use when a technical learning article needs a thesis, scope, opening options, section purposes, evidence mapping, and explicit gaps before beat-by-beat writing. Do not use to write article prose, edit the source pile, research unsupported facts, or assemble the final Hugo file.
---

# Shape a technical learning article

Transform raw material into a separate, reviewable shape artifact. Shape answers the article-level question “what should this article cover, in what order, and why?” It does not answer the beat-level question “what sentence should be written next?” and it does not produce a Hugo article.

## Required inputs

- Resolve the target blog's `blog-config.md` first when working against a real Hugo site.
- Read the configured writing rules before interpreting the material.
- Resolve or confirm one `article-intent` mode: `accumulation-note`, `project-recap`, or `distilled-essay`.
- Require an explicit raw-material path or an approved research/topic artifact.
- Treat any optional `content-map.md` entry as context, not as evidence.
- Choose a separate output path, normally `shape/<slug>.md` in the target blog's local state.
- Read the vendored contracts in `references/claim-state.md`, `references/grounding-ledger.md`, `references/evidence-ledger.md`, and `references/source-snapshot.md` before creating the artifact.
- Read `references/rich-payload.md` before choosing equation, code, example, checklist, source-fragment, or author-anchor payloads.
- Read `references/article-intent.md` and `references/author-anchor.md` when intent or author presence is part of the request.

If the input or configuration is missing, stop and report the missing prerequisite. Do not silently scan an unrelated directory or infer the site's schema.

## Workflow

1. Snapshot the complete source file tree with a SHA-256 manifest. Read the entire input pile before proposing structure. Never write into the source directory.
2. Extract an evidence inventory: observed events, commands, code identifiers, results, citations, interpretations, choices, plans, and unknowns. Preserve exact technical tokens.
3. State the selected article intent, the reader's likely prerequisites, and the one reader problem the article will solve. Mark assumptions that still need author confirmation.
4. Propose 2-3 candidate openings with distinct theses. For each, state the anchor evidence, reader promise, and risk of overclaiming.
5. Recommend one bounded structure. Give every macro section a purpose, a reader question, an optional sourced author anchor, a format, and an explicit gap or limitation. Inside it, give every Beat `depends_on`, exactly one `introduces` concept, evidence IDs such as `C01`, a format, required payload types when applicable, a claim state, and an explicit gap or limitation.
6. Write one structured `Grounding ledger` for the article. Do not maintain a second free-text `Grounded concepts` list; the ledger is the source of truth for concepts already grounded and their dependencies.
7. Record format decisions (prose, list, table, callout, diagram, or code) and why each format serves the evidence. Add a Preservation plan for accumulation notes so rich information types cannot disappear during Draft.
8. Ask for approval of the article path when the user has not already approved it. Before writing the artifact, re-read the input and the output path.
9. Write or update only the separate shape artifact using the contract in [shape-artifact.md](references/shape-artifact.md). Include the complete source manifest and evidence ledger. Preserve prior approved decisions during incremental edits.
10. Re-read the complete artifact, compare the complete source manifest with the current source, and report unresolved gaps and checks actually run.

## Shape versus beats

Keep these boundaries explicit:

- `writing-shape` owns article-level information architecture, scope, and section purposes.
- `writing-beats` owns the reader's local knowledge traversal and writes one accepted beat at a time.
- `blog-draft` later assembles approved artifacts into Hugo front matter and Markdown. It must not re-shape the article.

The shape artifact may contain headings and short planning notes, but it must not pretend that planned sections are finished prose. Use `planned` or `unknown` for material that is not yet grounded.

## Guardrails

- Do not edit, rename, normalize, or delete raw material, research notes, code, logs, or existing articles.
- Do not browse or manufacture external facts. Hand external research to `blog-research`.
- Do not turn an intention into a result or an inference into a direct observation.
- Do not finalize Hugo front matter, filenames, internal links, or publication status.
- Do not force every source fragment into the article. Record discarded material and why when it could otherwise be mistaken for an omission.
- Treat paths, commands, error messages, identifiers, dates, counts, and citations as evidence-bearing tokens.
- If a source claim cannot be mapped to evidence, mark it `unknown` or add it to `missing material`. Do not emit a section without `depends_on`, `introduces`, and evidence IDs.

## Handoff

Return:

- the shape artifact path;
- the approved or pending thesis and structure;
- the complete source snapshot manifest and consistency check result;
- the evidence ledger mapping claims to source locators;
- unresolved evidence gaps and author decisions needed;
- the next recommended Skill: `writing-beats` after approval.

Read [shape-artifact.md](references/shape-artifact.md) before creating or validating the output.
