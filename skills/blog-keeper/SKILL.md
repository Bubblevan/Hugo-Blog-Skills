---
name: blog-keeper
description: Run a read-only integrity audit across a configured Hugo technical blog, including article lifecycle, internal links, assets, front matter consistency, and related references. Use when the user asks to check blog links, audit posts, validate cross-references, or find missing assets. Do not edit files.
---

# Keep a technical blog coherent

This Skill is read-only. Load `blog-config.md` and use its roots and field names. Report what was checked, not only what was found.

## Audit workflow

1. Inventory every article matching `article_glob`. Build published, scheduled, draft, private, and archived registries from front matter. A future `date` is scheduled even if Hugo has `buildFuture = true`.
2. Parse internal article links from Markdown, raw HTML, front matter arrays, and aliases. Normalize URL prefixes, trailing slashes, anchors, and year segments before matching a target file.
3. Parse image and other local asset references. Check them against `asset_root`, while distinguishing a missing file from an intentionally external URL.
4. Check front matter against the configured legacy/current schemas. Report missing required fields, duplicate IDs, inconsistent dates, empty tags where the schema requires them, and status/date contradictions.
5. Detect series and explicit follow-up references. Check published-to-published bidirectional links only; do not flag a deliberate link to scheduled content as broken without saying why.
6. Check for unresolved placeholders, chatbot citation residue, and clearly unfulfilled promises. Do not infer an unfulfilled teaser from vague words alone.
7. If the user explicitly requests external-link checking, check unique URLs and report the URL plus observed result. Otherwise skip network checks.
8. Produce the report in [integrity-report.md](references/integrity-report.md). Never modify the article, front matter, asset, or generated output.

## Scope boundary

This is a repository-wide audit, not an editorial rewrite, SEO score, or Hugo build. `blog-editor` owns article-level wording; a future `blog-publish` Skill will own build and deploy gates.
