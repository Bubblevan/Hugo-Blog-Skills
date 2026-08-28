# bubblevan-blog-skills

`bubblevan-blog-skills` is a small, artifact-driven Content Harness for technical learning blogs built with Hugo. It works from a separate public repository while the target blog keeps its own site configuration, article history, and private working state.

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

The current implementation begins with the `writing-shape` Skill, the shared `claim-state` and `grounding-ledger` contracts, and fixture validation. The older six Skills remain as v0.1 compatibility material; they are not treated as the final v0.2 architecture.

Skills compose through inspectable artifacts such as `shape/<slug>.md`, `beats/<slug>.md`, and `voice-profile.md`, not through a harness-specific chain of agent calls.

The canonical source is `skills/`. Installers and harness-specific adapters may copy these folders into `.agents/skills/`, `.claude/skills/`, or another supported discovery path.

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

## License

MIT. See [`LICENSE`](LICENSE).
