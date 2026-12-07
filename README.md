# bubblevan-blog-skills

`bubblevan-blog-skills` is a small, artifact-driven **source-grounded refinement harness** for technical learning blogs built with Hugo. It works from a separate public repository while the target blog keeps its own site configuration, article history, and private working state. Its core input is an existing source pile—notes, chats, summaries, code, tests, logs, diffs, and decisions—not an autonomous topic-to-post writer.

## Current status: v0.2-alpha in progress

The v0.2 target is ten Skills in four layers:

```text
Orchestration       blog-router
Knowledge           blog-research, content-map
Construction        writing-shape, writing-beats, blog-draft
Quality/maintenance blog-editor, blog-keeper, brand-voice, stop-slop
```

The first vertical slice is deliberately smaller:

```text
blog-config → writing-shape → writing-beats → blog-draft → blog-editor
```

The current implementation covers the first construction slice through `blog-draft`: shared contracts, `writing-shape`, `writing-beats`, deterministic draft preflight/assembly, and two sanitized real-corpus fixtures. The older six Skills remain as v0.1 compatibility material; they are not treated as the final v0.2 architecture.

Skills compose through inspectable artifacts such as `source-set.md`, `article-intent.md`, `shape/<slug>.md`, `beats/<slug>.md`, and `voice-profile.md`, not through a harness-specific chain of agent calls. Article intent controls knowledge depth; sourced author anchors preserve personal presence without fabricated experience.

The canonical source is `skills/`. Installers and harness-specific adapters may copy these folders into `.agents/skills/`, `.claude/skills/`, or another supported discovery path.

## Prose quality baseline

The Chinese prose pass in `skills/stop-slop` incorporates the practical guidance from [`awesome-humanizer-zh`](https://github.com/Aleph-000/awesome-humanizer-zh/blob/main/SKILL.md): introduce context before unfamiliar quotations or examples, prefer concrete observations over abstract praise, reduce stock transitions and forced contrasts, avoid isolated slogan-like conclusions, and use natural modern Chinese rather than compressed or unfamiliar word combinations. Detailed positive/negative examples, explanations, scan vocabulary, and exceptions live in [`humanizer-zh.md`](skills/stop-slop/references/humanizer-zh.md).

Use `$stop-slop` for Chinese dialogue, fiction, and roleplay as well. [Fish-style review](skills/stop-slop/references/fish-style.md) covers empty acknowledgments and conversational templates. [Fiction review](skills/stop-slop/references/fiction-style.md) covers repetitive gestures, narration, and story causality. To list surface matches with line and column numbers, run `python skills/stop-slop/scripts/scan_zh_patterns.py PATH --mode all` on a UTF-8 plain-text excerpt containing only editable prose.

These are review signals, not a blacklist. The pass must preserve claims, polarity, uncertainty, numbers, dates, citations, code, commands, and the author's deliberate voice. Site-specific rules in the configured blog's `writing_rules` take precedence; for Bubblevan's site, the adapter points to `content/blog/AGENTS.md`.

## Configure a blog

Copy [`templates/bubblevan-blog-config.example.md`](templates/bubblevan-blog-config.example.md) to the blog repository as `blog-config.md`, then adjust the values. The Skill Pack never assumes that the blog lives beside this repository and never stores the author's voice profile in this public repository.

For Bubblevan's current Hugo site, the important adapter values are:

- articles: `content/blog/**/*.md`
- article URLs: `/blog/<year>/<slug>/`
- images: `static/blog/<year>/<filename>` referenced as `/blog/<year>/<filename>`
- primary language: Chinese, with English technical terms and code
- publication date: `date` compared with the current date
- writing rules: `content/blog/AGENTS.md`

## Typical composition

`content-map` maintains the blog's durable topic graph. `blog-research` produces a research artifact. `writing-shape` turns approved material into article information architecture; `writing-beats` then walks the reader through one grounded beat at a time; `blog-draft` assembles the approved path into Hugo. `blog-editor` reviews the article, while `blog-keeper` audits repository integrity. `brand-voice` produces local context for draft/editor/stop-slop, and `stop-slop` remains a focused prose pass rather than a separate author.

Publishing automation, social promotion, full SEO automation, image generation, and citation management are intentionally deferred. They can consume the stable artifact contracts later.

## Validate the alpha contracts

From the repository root:

```text
python tests/validate_contracts.py
python tests/validate_repo.py
```

The first check validates the alpha contracts, a representative shape artifact, all five claim states, and the immutability hash of the raw-material fixture. The second traverses every Skill, checks metadata/references/openai metadata/privacy, and uses `skills-ref validate` when that command is installed.

The construction behavior is covered by `tests/test_beats.py` and `tests/test_draft.py`. Rich Payload contracts preserve equations, code, checklists/self-tests, citations, and sourced author anchors; the Draft assembler blocks stale snapshots, incomplete or reordered Beats, missing evidence rows, changed/new claim IDs, and required payload loss before writing a Hugo file. Editor quality signals are covered by `tests/test_editor.py` and `skills/blog-editor/scripts/prose_metrics.py`.

## License

MIT. See [`LICENSE`](LICENSE).
