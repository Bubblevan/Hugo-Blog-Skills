---
name: blog-draft
description: Assemble an approved Shape and completed Beats into a Hugo Markdown draft while preserving evidence, claim states, technical identifiers, and the target site's front matter schema. Use when Shape is approved, every Beat is done, and the target blog configuration is available. Do not use to research, reshape, reorder, invent claims, polish prose, or publish.
---

# Assemble a Hugo draft

Treat this Skill as a deliberately dumb renderer. It consumes approved artifacts and applies the target blog adapter; it does not rediscover the narrative or make new technical decisions.

## Required inputs

- an approved Shape artifact: `shape/<slug>.md`;
- a completed Beat artifact: `beats/<slug>.md`;
- the Shape's Source Set, source snapshot, and Evidence Ledger;
- `blog-config.md` and the target blog's writing rules when working against a real site;
- an explicit output path and user-approved front matter values.

Read the vendored contracts in `references/` before assembling. Use [draft-artifact.md](references/draft-artifact.md) for the output/report contract and [teaching-obligations.md](references/teaching-obligations.md) for high-derivation coverage.

## Preflight (all six checks are mandatory)

Run `scripts/assemble_draft.py` or the equivalent deterministic checks before writing the target file:

1. Shape status is exactly `approved`.
2. The source snapshot is fresh; `source_root` is the exact source set used by Shape, not the whole blog repository.
3. Every planned Shape Beat has exactly one completed Beat, every required rich payload is carried or explicitly omitted with a reason, and every declared teaching obligation is satisfied.
4. Macro Section and Beat order exactly matches Shape order.
5. Every Beat Evidence references row inherits the Shape Evidence Ledger state without upgrade.
6. `blog-config.md` resolves the target Hugo schema, filename convention, and required metadata fields.

If any check fails, stop and report its code. Do not repair Shape or Beats inside Draft.

## Assembly

1. Resolve the target front matter schema from `blog-config.md` and nearby article examples. Preserve legacy/current fields; do not import unsupported fields.
2. Use the approved Macro Section titles as H2 headings and assemble all completed Beat narratives within each Macro Section in the same order. Do not create an H2 for each Beat.
3. Preserve code blocks, commands, filenames, identifiers, numbers, dates, citations, image references, links, equations, checklists, answered self-tests, teaching sections, source fragments, and sourced author anchors exactly as supplied by Beats. Render reader-facing payload in the article; keep source fragments and `id/source/locator` provenance fields in the machine-readable report, not in the article body. Author anchors must already be integrated into Beat prose.
4. Allow only minimal mechanical stitching between adjacent accepted Beats. Do not add a material claim, new concept, conclusion, SEO text, or title optimization.
5. Reject any claim ID in Beats that is absent from the Shape Evidence Ledger. Draft must not create new material claim IDs.
6. Run the content-retention gate: report `planned -> rendered -> explicitly omitted` for each Preservation plan type. Write one new Markdown draft only after preflight passes. Produce a draft report containing the created path, schema used, claim IDs, retention report, unresolved items, checks run, and recommended next Skill.

## Guardrails

- Do not research or call external sources.
- Do not re-shape the article or reorder sections.
- Do not turn `planned`, `inferred`, or `unknown` into `verified`.
- Do not silently convert a missing evidence row into prose.
- Do not edit Shape, Beats, raw material, source files, or existing articles.
- Do not publish, run social/SEO/humanizer passes, or claim Hugo build success unless that check was actually run.

## Handoff

Return the draft path and report whether all six preflight checks passed. Recommend `blog-editor` for semantic/evidence review and `blog-keeper` for repository-wide integrity only after the draft exists.
