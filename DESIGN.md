# bubblevan-blog-skills v0.2-alpha design

## Design decision

This pack is migrating from a six-Skill Blog Prompt Pack to a small Content Harness with explicit states and artifact hand-offs. It does not create a `super-blog-writer` Skill that plans, researches, writes, edits, publishes, and promotes in one pass. The target blog is a learning log: a useful article must preserve what was observed, what was inferred, what was deliberately chosen, what is still planned, and what remains unknown.

The v0.2 design has four functional layers:

```text
Orchestration
└── blog-router

Knowledge acquisition
├── blog-research
└── content-map

Article construction
├── writing-shape
├── writing-beats
└── blog-draft

Quality / maintenance
├── blog-editor
├── blog-keeper
├── brand-voice
└── stop-slop
```

The current alpha implements the shared contracts and the construction slice through `blog-draft`. The remaining Skills are staged behind the vertical slice rather than created as empty Skill directories.

## Repository shape

```text
bubblevan-blog-skills/
├── skills/
│   ├── blog-planner/
│   │   ├── SKILL.md
│   │   └── references/topic-brief.md
│   ├── blog-writer/
│   │   ├── SKILL.md
│   │   └── references/article-contract.md
│   ├── writing-shape/
│   │   ├── SKILL.md
│   │   └── references/shape-artifact.md
│   ├── blog-editor/
│   │   ├── SKILL.md
│   │   └── references/editorial-checklist.md
│   ├── blog-keeper/
│   │   ├── SKILL.md
│   │   └── references/integrity-report.md
│   ├── brand-voice/
│   │   ├── SKILL.md
│   │   └── references/voice-profile-schema.md
│   └── stop-slop/
│       ├── SKILL.md
│       └── references/prose-patterns.md
├── templates/
│   └── bubblevan-blog-config.example.md
├── contracts/
│   ├── claim-state.md
│   ├── evidence-ledger.md
│   ├── grounding-ledger.md
│   ├── source-set.md
│   └── source-snapshot.md
├── tests/
│   ├── fixtures/writing-shape/
│   ├── validate_contracts.py
│   └── validate_repo.py
├── scripts/
│   └── sync_contracts.py
├── README.md
├── DESIGN.md
└── LICENSE
```

The `SKILL.md` files contain only the trigger, workflow, guardrails, and hand-offs. Site-specific paths belong in the target blog's `blog-config.md`; personal voice data belongs in the configured local state directory.

The construction slice includes `writing-shape`, `writing-beats`, and `blog-draft`. Its behavioral fixtures live under `tests/real-corpus/` and cover a sanitized CS336 lecture note and a Hi-Agent implementation recap. `blog-draft` performs deterministic preflight and minimal assembly only; it does not expand the approved knowledge boundary.

Article intent is a shared input rather than a new Skill. `accumulation-note`, `project-recap`, and `distilled-essay` select different compression and author-presence policies. Optional author anchors are source-backed records consumed by Shape, Draft, and Editor; they never authorize invented first-person experience.

`blog-editor` reviews six lanes in order: evidence, knowledge depth (including `Shape promised X -> Beats carried X -> Draft rendered X` content retention), rhythm, structure, author presence, and machine prose. `prose_metrics.py` provides signals for rhythm and fragmentation; it does not turn paragraph length or phrase frequency into automatic rewrite rules.

## Responsibility boundaries

| Skill | Owns | Produces | Must not do |
|---|---|---|---|
| `blog-planner` | inventory, topic gaps, scope, thesis | topic brief | write article prose or browse for facts |
| `blog-writer` | interview, evidence ledger, new article draft | one new Markdown article | invent motivation, results, citations, or silently edit old articles |
| `writing-shape` | article-level information architecture, scope, section purpose | `shape/<slug>.md` | write prose, edit source material, or decide reader beats |
| `writing-beats` | local reader knowledge traversal inside Macro Sections | `beats/<slug>.md` or beat ledger | write ahead, use ungrounded concepts, or re-shape the article |
| `blog-draft` | Hugo rendering and evidence-preserving assembly | one Hugo article plus draft report | re-shape, invent claims, or silently rewrite the site |
| `blog-editor` | article-level correctness, structure, clarity, front matter | findings or an explicitly requested edit | perform a whole-repo link audit or rewrite the author's stance |
| `blog-keeper` | repository-wide integrity | read-only audit report | modify content, assets, or front matter |
| `brand-voice` | source-derived style profile | local `VOICE PROFILE` artifact | publish private fingerprints or turn style into fabricated personality |
| `stop-slop` | machine-prose detection and restrained cleanup | findings or a prose pass | decide technical truth, rewrite code, or accuse a text of being AI-written from one weak signal |

`brand-voice` is a context producer rather than a downstream prose stage: it creates a local `voice-profile.md` for `blog-draft`, `blog-editor`, and `stop-slop`.

## Artifact boundary

The primary Skill interface is a file contract:

```text
blog-research → research/<slug>.md
content-map   → content-map.md
writing-shape → shape/<slug>.md
writing-beats  → beats/<slug>.md
blog-draft    → content/blog/<article>.md
brand-voice   → voice-profile.md
```

Each producer states its guarantees and each consumer validates them. This keeps the workflow portable across Codex, Claude Code, Hermes, Gemini CLI, and Copilot without requiring a shared subagent API.

## Source reuse and adaptation

| Source | Reuse directly | Rewrite for Bubblevan |
|---|---|---|
| `mdelapenya/blog-skills` | planner/writer/editor/keeper separation; interview loop; link-audit report shape | `content/blog/YYYY`, mixed legacy/current front matter, Chinese writing rules, `/blog/` URLs, no `content/talks` assumption, no hard-coded `blog-config.md` schema |
| `technical-writing-automation/review-writing` | severity-ordered review, deduplication, evidence-first findings, author-intent priority | remove `.mdx`, `npm run seo:check`, `<InlineCta>`, and Parseable-specific policy; replace with Hugo and `content/blog/AGENTS.md` checks |
| `technical-writing-automation/stop-slop` | filler/contrast/rhythm/trust checks and score dimensions | make bilingual prose safe, preserve technical uncertainty, and treat the site writing rules as higher priority than a generic ban on punctuation |
| `technical-writing-automation/writing-clearly-and-concisely` | active voice, concrete nouns, one idea per paragraph, omit needless words | do not force English-only rules onto Chinese prose; preserve code, logs, equations, and deliberate fragments |
| `ECC/brand-voice` | 5-20 source samples, source priority, reusable profile, hard bans | store the profile outside the public pack and split style from stance; use the actual blog corpus rather than ECC defaults |
| `awesome-humanize-en` | artifact scan, anchor verification, genre carve-outs, no single-tell verdict | extend to Chinese/English technical prose; never rewrite source code or alter unverifiable numbers/citations |
| `awesome-document-style` | Markdown-safe passes, heading/number/source discipline, no invented facts | adapt URL/front matter rules to Hugo and keep existing intentional Markdown constructs |
| `awesome-grammar-check` | advisory grammar/logic/flow lanes and minimal suggestions | make it a mode inside `blog-editor`, not a seventh Skill; support Chinese prose and technical notation |

There is no executable upstream code to copy into v0.2-alpha. The upstream material is primarily Markdown instructions and references. Any future deterministic scanner should be written against the adapter contract rather than copied from assumptions about another site's layout.

## Local/public boundary

The public repository may contain generic workflow rules and example schemas. It must not contain:

- absolute paths to a local checkout;
- private notes, unpublished drafts, credentials, local machine commands, or raw chat exports;
- a full personal voice fingerprint;
- claims about Bubblevan's projects that are not present in the target blog.

The target blog may contain `blog-config.md` and a gitignored local state directory. The profile Skill reads those only at runtime.

## Deferred work

After the alpha vertical slice proves the artifact contract, beta adds `blog-router`, `blog-research`, and `content-map`. Publishing automation, `blog-marketer`, advanced SEO/AEO, GSC automation, image generation, citation management, and cross-posting remain optional integrations after the article contract is stable.
