# bubblevan-blog-skills v0.2

## Product Requirements Document

**Status:** Draft for review  
**Owner:** Bubblevan  
**Repository:** `bubblevan-blog-skills`  
**Target blog engine:** Hugo  
**Primary content language:** Simplified Chinese with English technical terms and code  
**Target release:** v0.2

---

## 1. Product summary

`bubblevan-blog-skills` is a vendor-neutral, composable Skill Pack for turning technical learning material into accurate, readable, maintainable Hugo articles.

The product is not a single blog-writing prompt. It is a small content harness with explicit states and hand-offs:

```text
raw material
    ↓
research artifact
    ↓
content map
    ↓
shape
    ↓
beats
    ↓
draft
    ↓
edit
    ↓
integrity audit
    ↓
Hugo verification
```

The system should make the agent follow a more reliable process without requiring every output to look identical. The target is process consistency, evidence preservation, and useful human checkpoints. This is a migration from a **Blog Prompt Pack** to a small **Content Harness**.

---

## 2. Problem statement

The current v0.1 baseline contains six useful Skills, but the workflow still has four structural weaknesses:

1. `blog-writer` owns too much. Planning, source reading, structure, prose, and validation are mixed together.
2. Raw material is treated as an outline or prompt instead of a read-only evidence pile that needs shaping.
3. Technical explanations can introduce concepts before the reader has been grounded in their prerequisites.
4. The blog's long-term knowledge map is not a first-class artifact. Topic planning is mostly a list of ideas instead of a graph of pillars, clusters, dependencies, and existing links.

The result is predictable failure:

- an article starts with generic context instead of the actual problem;
- the conclusion is known before the evidence is sorted;
- a later section relies on an undefined term;
- a planned capability is written as if it already works;
- citations or benchmark numbers lose their provenance;
- several articles cover the same topic without forming a useful series;
- an editor improves fluency but changes the author's technical stance;
- the agent claims that the article is complete without fresh verification.

---

## 3. Product goals

### 3.1 Primary goals

- Separate exploration, structuring, drafting, editing, and verification into composable Skills.
- Preserve the difference between observed behavior, inference, deliberate choice, planned work, and unknown information.
- Convert messy notes, logs, code excerpts, paper summaries, and chat exports into a grounded article path without editing the source pile.
- Make concept dependencies visible while shaping technical teaching articles.
- Reuse durable blog context through a target-blog configuration and local artifacts.
- Support the existing Hugo repository without imposing the layout of another Hugo blog.
- Keep the public Skill Pack free of private paths, credentials, raw personal notes, and unredacted voice fingerprints.
- Make every major stage end with a checkable completion criterion.
- Support Codex, Claude Code, Gemini CLI, Copilot, Hermes, and other Agent Skills compatible harnesses through the standard `skills/<name>/SKILL.md` layout.

### 3.2 Secondary goals

- Allow the author to use only one Skill manually when a full workflow is unnecessary.
- Make output artifacts inspectable and editable by the author.
- Provide a stable contract so future research, publishing, social, and SEO integrations can be added without redesigning the writing core.
- Enable forward-testing of each Skill on realistic blog material.

---

## 4. Non-goals for v0.2

The following are explicitly outside the v0.2 core:

- automatic publishing, commit, push, or deployment;
- fully autonomous research without a user-visible research artifact;
- automatic fact verification of every technical statement;
- GSC, analytics, ranking, or backlink automation;
- automatic social-media publishing;
- generating a personal voice from generic platform examples;
- changing code, fixing experiments, or modifying the source project while writing about it;
- replacing Hugo templates, shortcodes, theme behavior, or site architecture;
- treating an AI detector score as proof of authorship;
- migrating all legacy articles to the current front matter schema;
- forcing a hub-and-spoke URL structure on ordinary blog posts;
- installing external plugins or MCP connectors as part of the Skill Pack.

---

## 5. Target users and jobs to be done

### 5.1 Primary user: technical learner and author

The author writes from recent implementation, research, debugging, coursework, or project experience. They want future-self-readable notes that can also help readers reproduce the important path.

Typical requests:

- “我最近把这个问题跑通了，帮我整理成文章。”
- “把这些日志、代码和论文笔记整理成一篇教程。”
- “我知道很多内容，但不知道什么顺序讲。”
- “帮我找博客里还缺哪些主题。”
- “检查这篇文章有没有把推测写成事实。”
- “这篇文章的概念依赖顺序有问题吗？”

### 5.2 Secondary user: future maintainer

The future maintainer needs to understand why a change was made, what was actually tested, what remains uncertain, and which source files or posts support a claim.

### 5.3 Secondary user: technically literate reader

The reader needs a concrete entry point, enough prerequisite grounding, exact commands or data where reproduction matters, and clear boundaries around what the author did not verify.

---

## 6. Product principles

### 6.1 Evidence before polish

Fluent prose cannot upgrade an unsupported claim. The system must preserve or expose missing evidence rather than hide it with hedges.

### 6.2 Process determinism, output flexibility

The Skills should enforce a repeatable process and completion criteria. They should not force every article into identical headings, sentence lengths, or rhetorical patterns.

### 6.3 Source is read-only by default

Raw notes, logs, transcripts, code excerpts, and research captures are source material. Shaping writes a separate artifact. Source edits require an explicit, separate request.

### 6.4 Human decisions stay visible

The author chooses the angle, audience prerequisite set, starting beat, scope, and unresolved claims. The agent may propose options and identify gaps but must not silently decide controversial intent.

### 6.5 Configuration over assumptions

Paths, URL rules, front matter, language, publication semantics, and writing rules come from `blog-config.md` and the target blog's `AGENTS.md`. Skills must not assume `content/posts/`, `type: post`, or a particular theme.

### 6.6 Public pack, private state

Generic procedure belongs in this repository. Personal source corpora, raw voice profiles, unpublished drafts, and local research state belong outside the public pack and are gitignored when stored in the blog repository.

### 6.7 Fresh verification before completion claims

No Skill may report “ready”, “valid”, “build passed”, or “complete” without the corresponding fresh evidence. If a check was not run, the output must say so.

### 6.8 Artifact-driven composition

Skills compose primarily through inspectable artifacts, not through one harness calling another harness-specific function. A downstream Skill must be able to consume `research.md`, `content-map.md`, `shape.md`, `beats.md`, or an evidence ledger even when the previous Skill ran in a different agent product.

---

## 7. System architecture

### 7.1 Design dimensions

Every Skill and every cross-Skill artifact should be reviewed against these ten dimensions:

1. Trigger
2. Context
3. State
4. Workflow
5. Composition
6. Artifact contract
7. Information dependency
8. Verification
9. Failure and safety
10. Distribution

The first two describe discovery and input context. `State` describes where the task is in the content lifecycle. `Artifact contract` describes what a downstream Skill can rely on. The remaining dimensions describe execution, correctness, and portability.

### 7.2 Layers

```text
Layer 0: target blog constitution
  content/blog/AGENTS.md, repo rules, Hugo config

Layer 1: durable blog context
  blog-config.md, content-map.md, local voice profile

Layer 2: task artifact
  research.md, raw-material.md, shape.md, beats.md, draft.md, audit.md

Layer 3: procedural Skill
  router, research, content-map, shape, beats, draft, editor, keeper

Layer 4: optional capabilities
  web search, GitHub, paper databases, Hugo CLI, image inspection, MCP tools
```

Layer 0 has highest authority for repository and site behavior. Layer 1 supplies stable context. Layer 2 records task-specific evidence and decisions. Layer 3 describes the process. Layer 4 supplies capabilities but never overrides source evidence or repository policy.

### 7.3 Composition model

The core path is a state machine, not a mandatory linear wizard:

```text
IDEA
  ├─→ CONTENT-MAP           (find gaps and relationships)
  ├─→ RESEARCH              (gather external primary-source evidence)
  └─→ RAW-MATERIAL          (organize an existing evidence pile)

RESEARCH / RAW-MATERIAL
  └─→ SHAPE                 (choose article structure)

SHAPE
  └─→ BEATS                 (walk the reader through grounded concepts)

BEATS
  └─→ DRAFT                 (produce Hugo-compatible article)

DRAFT
  ├─→ EDIT                  (article-level review or explicit edits)
  ├─→ KEEPER                (repository-wide integrity audit)
  └─→ VERIFY                (Hugo build and diff checks, future Skill)
```

A user may enter at any state if the required artifact already exists. The Router should identify the current state and missing prerequisite, not force the user through steps they have already completed. Composition happens at the artifact boundary first; agent-to-agent invocation is an optional convenience.

### 7.4 Invocation policy

- `blog-router`: user-invoked. It is the human's single entry point and does not silently execute every downstream Skill.
- `blog-research`: user-invoked by default because external research has cost and citation implications.
- `content-map`: model-invoked when planning or selecting topics; user-invoked when running a full audit.
- `writing-shape`: user-invoked. It requires an explicit raw-material source and a separate output destination.
- `writing-beats`: user-invoked. It is interactive and must stop after one accepted beat.
- `blog-draft`: user-invoked or reached by the Router after explicit approval of shape/beats.
- `blog-editor`: model-invoked for review requests; advisory by default.
- `blog-keeper`: model-invoked for audit requests; read-only.
- `brand-voice`: user-invoked or explicitly reached by writer/editor; writes only to local state.
- `stop-slop`: model-invoked as a focused prose pass inside editor/draft; it does not determine factual correctness.

The final invocation flags must be implemented according to the target harnesses supported by the pack. If a harness ignores `disable-model-invocation`, the behavior must still be safe through explicit wording and output gates.

---

## 8. Skill specifications

### 8.1 `blog-router`

**Purpose:** Provide one human-facing entry point that maps a request to the smallest useful Skill chain.

**Inputs:** user request, repository state, available artifacts, `blog-config.md`.

**Responsibilities:**

- identify whether the user wants planning, research, shaping, drafting, editing, auditing, or verification;
- inspect artifact presence and recommend the next state;
- explain the proposed chain before invoking multiple stages;
- preserve the user's ability to skip or enter at a later stage;
- distinguish a content task from a code/project task.

**Output:** current state, missing prerequisite, proposed next Skill, expected artifact, and whether the next step is read-only or state-changing.

**Must not:** silently call external research, edit files, publish, or treat all writing requests as drafting requests.

**Done when:** the user has a clear next action and the required input/output paths are known.

### 8.2 `blog-research`

**Purpose:** Resolve explicit evidence gaps discovered by Shape or Beats and record high-trust sources in a durable Markdown artifact.

**Inputs:** evidence-gap IDs, research question, scope, source constraints, Source Set, optional existing notes.

**Responsibilities:**

- prefer primary sources: official documentation, specifications, source code, papers, release notes, and first-party APIs;
- record the source URL, source title, access date when relevant, and the exact claim supported;
- separate source fact, interpretation, and unresolved question;
- preserve conflicting evidence rather than smoothing it away;
- write one research artifact without modifying the original notes.

**Output:** `research/<slug>.md` or the path configured by the target blog.

**Must not:** act as the default autonomous topic researcher, draft polished article prose, cite a source it did not inspect, invent benchmark results, or hide source gaps.

**Done when:** every article-ready claim has a source or is explicitly marked `UNVERIFIED`, and the artifact can be read independently of the chat.

### 8.3 `content-map`

**Purpose:** Maintain the blog's durable topic and dependency map.

**Inputs:** article inventory, front matter, tags/topics/projects, internal links, research artifacts, author priorities.

**Responsibilities:**

- identify 3-7 durable content pillars from the actual corpus;
- map clusters, series, prerequisite concepts, orphan topics, duplicate coverage, and bridge opportunities;
- distinguish a searchable reference article from a personal experiment, project log, survey, or opinion post;
- propose priorities using evidence from the corpus and author goals;
- record why a new article is distinct from existing coverage.

**Output:** `content-map.md` in local state or a user-approved tracked location.

**Must not:** import marketing concepts such as buyer stages or customer LTV into a personal learning blog unless the author requests them; write article prose; treat tag frequency as topic importance by itself.

**Done when:** the proposed topic has a pillar, cluster, relationship to existing posts, reader need, and explicit gap.

### 8.4 `writing-shape`

**Purpose:** Transform a fixed raw-material pile into a separate article structure.

**Inputs:** raw Markdown pile, research artifact, code/log files, optional content-map entry.

**Responsibilities:**

- read the entire input pile before shaping;
- establish what the reader already knows;
- propose 2-3 candidate openings with distinct theses;
- choose a structure and argue for prose/list/table/callout/code formats;
- identify missing material instead of filling gaps with plausible text;
- maintain a grounded-concept set;
- write the separate shape artifact incrementally after agreement.

**Output:** an article structure with thesis, prerequisites, section/beat candidates, evidence links, gaps, and scope.

**Must not:** edit the raw material, add unsupported facts, finalize front matter, or claim that the article is written.

**Done when:** the author approves an article path and every planned section has a purpose and evidence source or an explicit gap.

### 8.5 `writing-beats`

**Purpose:** Walk from an approved shape through a knowledge dependency path one beat at a time.

**Inputs:** raw material, approved shape, grounded prerequisites.

**Responsibilities:**

- define the reader's prerequisite knowledge;
- propose reachable starting beats;
- write only one accepted beat at a time;
- maintain `grounded concepts`, `new concepts`, and `next reachable beats`;
- re-read the output file before every append or targeted edit;
- permit backtracking when the author changes an earlier beat.

**Output:** `beats/<slug>.md` or an incremental draft body with a beat ledger.

**Must not:** write ahead, use an ungrounded concept, empty the raw pile merely for completeness, or make the author approve every minor punctuation change.

**Done when:** the article's reader journey reaches a natural endpoint and no required concept remains ungrounded.

### 8.6 `blog-draft`

**Purpose:** Assemble an approved shape and beat path into a Hugo-compatible article draft. This Skill is deliberately dumb: it renders and checks approved material; it does not rediscover the narrative.

**Inputs:** shape artifact, beat artifact, evidence ledger, `blog-config.md`, existing article examples.

**Responsibilities:**

- select the target legacy/current front matter schema from the target directory;
- generate a filename using the configured convention;
- preserve exact technical identifiers, commands, error messages, numbers, dates, and citations;
- add internal links only after checking that targets exist;
- distinguish draft, scheduled, public, and private status;
- assemble the approved beats into the article body without changing their narrative order;
- apply only mechanical article rendering rules required by the target Hugo schema;
- produce a draft report listing unresolved gaps.

**Must not:** re-shape the article, introduce new beats, decide the narrative, force fields from another Hugo site, invent a `related` array, convert plans into results, or run a silent full-site rewrite.

**Mandatory preflight:** Shape must be approved; its source snapshot must be fresh; every planned Beat inside every Macro Section must have exactly one completed Beat; Macro Section/Beat order must match; inherited evidence states and claim IDs must be unchanged; and the target Hugo schema must resolve before any output is written.

Draft must not create a new material claim ID. If assembled material cannot be mapped to the approved Shape/Beat evidence set, the run is blocked or reports the unresolved item instead of silently expanding the article's knowledge boundary.

**Done when:** one new draft exists, its approved beats appear in order, its claims are mapped to evidence or marked unresolved, and its front matter matches the target schema.

### 8.7 `blog-editor`

**Purpose:** Review and, only with explicit approval, edit an existing article.

**Review lanes:**

1. factual and evidence discipline;
2. knowledge depth and derivation completeness;
3. paragraph rhythm and heading density;
4. Macro Section structure and Hugo front matter/local links;
5. sourced author presence;
6. machine-prose artifacts.

**Output modes:** advisory report by default; selected edits only after approval.

**Must not:** rewrite the author's stance, silently verify unknown facts, change code blocks, or substitute a generic English style guide for `content/blog/AGENTS.md`.

**Done when:** findings are located and categorized, selected edits are re-read, and remaining uncertainty is explicitly listed.

### 8.8 `blog-keeper`

**Purpose:** Run a read-only repository-wide integrity audit.

**Checks:**

- published/scheduled/draft/private lifecycle;
- front matter schema and date consistency;
- internal article links and aliases;
- missing local assets;
- series and follow-up references;
- unresolved placeholders and chatbot residue;
- optional external links when explicitly requested.

**Must not:** edit, auto-fix, or claim that a Hugo build passed.

**Done when:** the report states the inventory, scope, findings, and unchecked areas.

### 8.9 `brand-voice`

**Purpose:** Derive an operational style profile from real articles.

**Responsibilities:**

- sample 5-20 representative articles;
- extract observable style rather than biography or psychology;
- separate style from stance and factual beliefs;
- save the profile to configured local state;
- let newer confirmed preferences override older samples.

**Must not:** commit a raw corpus, reproduce personal fingerprints in the public pack, add fake warmth, or use voice matching to strengthen unsupported claims.

**Done when:** the profile is compact, source-windowed, local, and usable by writer/editor/stop-slop.

### 8.10 `stop-slop`

**Purpose:** Remove generic machine prose without damaging technical meaning.

**Checks:** filler, inflated claims, fake contrasts, formulaic triples, uniform rhythm, empty conclusions, chat artifacts, and unexplained certainty.

**Must preserve:** code, commands, equations, citations, quoted text, project names, meaningful uncertainty, deliberate fragments, and language-specific style.

**Must not:** declare authorship, rewrite source code, change numbers, or treat a single em dash, passive sentence, or transition word as proof of AI prose.

**Done when:** the prose is clearer and more specific, semantic anchors remain unchanged, and unresolved factual issues are reported separately.

---

## 9. Shared context contract

### 9.1 `blog-config.md`

The target blog must provide a configuration file with at least:

```yaml
site:
  content_root: content/blog
  article_glob: content/blog/**/*.md
  article_url_prefix: /blog/
  asset_root: static/blog
  asset_url_prefix: /blog/
  language: zh-cn
  timezone: +0800
  writing_rules: content/blog/AGENTS.md

frontmatter:
  filename_pattern: YYYY-MM-DD-slug.md
  date_field: date
  status_field: status
  summary_fields: [summary, description]
  legacy_required: [date, title, authors, tags]
  current_optional: [schema, id, content_kind, updated, status, visibility, summary, topics, projects, aliases]

state:
  local_dir: <gitignored path outside the public Skill Pack>
  article_intent: <local or per-article artifact>
  source_set: <local_dir>/source-set.md
  research_dir: <local_dir>/research
  content_map: <local_dir>/content-map.md
  voice_profile: <local_dir>/voice-profile.md
```

The exact serialization may remain Markdown if that is easier for cross-harness use. The semantic contract must remain stable.

### 9.2 Artifact contract as the composition boundary

The primary interface between Skills is a file contract:

```text
blog-research ──→ research/<slug>.md
content-map   ──→ content-map.md
writing-shape ──→ shape/<slug>.md
writing-beats ──→ beats/<slug>.md
blog-draft    ──→ content/blog/<article>.md
blog-editor   ──→ editor report or selected file edits
blog-keeper   ──→ audits/<scope>.md
brand-voice   ──→ voice-profile.md
```

Each producer must state what it guarantees. Each consumer must validate the artifact before using it. A consumer must report a missing or stale artifact instead of silently recreating it with a different interpretation.

The contract is intentionally stronger than “Skill A calls Skill B”. It permits a user to create `shape.md` in Codex, continue `beats.md` in Claude Code, and assemble the final Hugo article in Hermes without requiring a shared subagent API.

### 9.3 Source and evidence contracts

Every Shape artifact must contain a complete SHA-256 manifest of the source files used to make the decision. Beats must verify that manifest before consuming the artifact; any addition, deletion, rename, or content change makes the Shape artifact stale and requires Shape to run again.

Every material claim or explicit design decision must appear in an evidence ledger with a stable ID, claim state, evidence source, and concrete locator. The grounding ledger tracks concept dependencies; the evidence ledger tracks why a statement is allowed to exist.

The canonical definitions live in `contracts/source-set.md`, `contracts/source-snapshot.md`, `contracts/evidence-ledger.md`, `contracts/claim-state.md`, and `contracts/grounding-ledger.md`. Each Skill vendors those files into its own `references/` directory so the Skill remains independently distributable.

The Source Set contract records material provenance. Raw material is not necessarily evidence: LLM summaries and chat exports are `derived` context, while official documents, source code, test logs, command output, and commit diffs may be `primary` or `direct` evidence. A derived source cannot alone upgrade a claim to `verified`.

Article intent is a separate input contract with three modes: `accumulation-note`, `project-recap`, and `distilled-essay`. Author anchors are optional source-backed records for questions, decisions, failures, experiments, connections, and open problems. They preserve author presence without inventing personal experience.

### 9.4 Claim state vocabulary

All article-producing Skills should use the same internal state vocabulary:

| State | Meaning | Allowed language |
|---|---|---|
| `verified` | directly observed, run, measured, or present in a trusted source | “运行后得到”, “日志显示”, “文档定义” |
| `inferred` | conclusion drawn from evidence but not directly observed | “根据日志推测”, “这说明” |
| `chosen` | author's deliberate design or scope decision | “我选择”, “这里保留” |
| `planned` | intended but not completed | “准备”, “计划”, “尚未实现” |
| `unknown` | not recorded or not established | “目前无法确认”, “当时没有记录” |

The labels may remain internal, but the meaning must survive in prose.

### 9.5 Artifact naming

The default local state layout is:

```text
<local_state_dir>/
├── content-map.md
├── voice-profile.md
├── research/
│   └── <topic>.md
├── raw-material/
│   └── <topic>.md
├── shape/
│   └── <topic>.md
├── beats/
│   └── <topic>.md
└── audits/
    └── <date>-<scope>.md
```

Article drafts belong in the target blog's configured content root. Temporary and personal artifacts belong in local state.

---

## 10. Hugo adapter requirements

The adapter must be derived from the actual target repository and must not assume the upstream `blog-skills` layout.

For Bubblevan's current site, v0.2 should support:

- `content/blog/2025/*.md` and `content/blog/2026/*.md`;
- article URL prefix `/blog/`;
- image files under `static/blog/<year>/`;
- legacy front matter with `date`, `title`, `authors`, and `tags`;
- newer front matter with `schema`, `id`, `content_kind`, `status`, `visibility`, `summary`, `topics`, and `projects`;
- future-dated articles treated as scheduled for audits;
- `content/blog/AGENTS.md` as the authoritative writing guide;
- Chinese prose containing English technical names, equations, commands, and logs;
- current Hugo `buildFuture` behavior without treating future content as published;
- local paths and commands preserved as evidence but never copied into the public Skill Pack.

The adapter must explicitly avoid adding generic fields such as `categories`, `type`, `weight`, or `related` unless the target templates use them.

---

## 11. Functional requirements

### FR-01: Skill discovery

Each Skill directory must contain a valid `SKILL.md` with a lowercase hyphenated `name`, a trigger-oriented `description`, and a body under the recommended context budget.

### FR-02: Progressive disclosure

The description must identify trigger branches. The body must contain the process. Detailed schemas, checklists, and examples must be referenced from `references/` and loaded only when needed.

### FR-03: Router safety

The Router must show the proposed chain and ask for approval before invoking multiple state-changing Skills.

### FR-04: Source protection

Shape and research workflows must not overwrite raw source material. Any edit to source requires an explicit user request.

### FR-05: Evidence ledger

Writer and draft workflows must maintain claim state and source mapping for all high-impact claims, numbers, dates, citations, and implementation status statements.

### FR-06: Grounding ledger

Shape and beats workflows must track reader prerequisites and newly grounded concepts. A beat that relies on an ungrounded concept is invalid until repaired.

### FR-07: Schema adaptation

Draft and editor workflows must read the target directory's existing front matter before adding fields or changing a schema.

### FR-08: Advisory editing

Editor and grammar-style checks must distinguish objective errors from subjective suggestions. Advisory mode is the default. Knowledge-depth review also checks content retention: `Shape promised X -> Beats carried X -> Draft rendered X` for equations, code, checklists/self-tests, citations, and author anchors.

### FR-09: Read-only audit

Keeper must not modify any file. Its output must include inventory, scope, findings, and not-checked items.

### FR-10: Local voice privacy

Brand voice must have a configurable local output path and must not write raw samples into the public pack.

### FR-11: Fresh verification

Any completion or pass statement must identify the command or inspection that produced the evidence. The Skill must report failed or unavailable checks plainly.

### FR-12: Cross-harness portability

The core workflow must remain Markdown-first. No required step may depend on a proprietary connector when a file-based fallback is possible.

### FR-13: No unsupported research

Research-dependent article claims must come from a research artifact, user-provided evidence, or a clearly marked unresolved item.

### FR-14: Incremental writing

Interactive beat workflows must append only accepted content and re-read the output before each write.

### FR-15: Public repository hygiene

The repository must contain no absolute local paths, credentials, unpublished source material, or user-specific raw voice corpus.

### FR-16: Source snapshot integrity

Shape must emit a complete SHA-256 source manifest. Beats must compare it with the current source and block stale input. Reports must state whether the comparison ran.

### FR-17: Standalone contract distribution

Every Skill must carry synchronized copies of the public contracts it needs in its own `references/` directory. A Skill copied alone must not depend on a parent repository path.

---

## 12. User flows

### Flow A: Existing raw pile → technical article

1. User invokes `blog-router` with a raw-material path.
2. Router identifies `RAW-MATERIAL` and recommends `writing-shape`.
3. Shape reads the pile end-to-end and proposes 2-3 openings.
4. User selects an opening and approves the shape.
5. Beats proposes reachable next beats and writes one accepted beat at a time.
6. Draft converts the approved body into the target Hugo schema.
7. Editor reviews evidence, dependency order, prose, and front matter.
8. Keeper audits links and assets.
9. A future publish Skill runs Hugo build and presents the diff.

### Flow B: Topic idea → researched article

1. User invokes Router with a topic or question.
2. Content Map checks existing coverage and produces a gap/cluster note.
3. Research gathers primary-source evidence into `research/<slug>.md`.
4. Shape uses the research artifact and the author's own notes.
5. Beats grounds the concepts in reader order.
6. Draft and Editor proceed as Flow A.

### Flow C: Existing article review

1. User invokes Router with an article path and “review” intent.
2. Editor reads the complete article and site rules.
3. Editor produces objective findings and subjective suggestions.
4. User selects fixes or asks for advisory-only output.
5. Editor applies only selected edits.
6. Keeper checks repository-wide integrity if requested.

### Flow D: “What should I write next?”

1. Router invokes Content Map.
2. Content Map inventories published, scheduled, and non-public articles.
3. It creates a pillar/cluster map and identifies 3-5 candidate topics.
4. User selects a topic and scope.
5. The result becomes a topic brief for Research or Shape.

---

## 13. Output contracts

### 13.1 Research artifact

Must contain:

- question and scope;
- source inventory;
- claim-to-source table;
- source facts;
- author interpretation;
- conflicts or gaps;
- open questions;
- date and tool/source notes where relevant.

### 13.2 Content map

Must contain:

- pillars;
- clusters;
- existing article links;
- prerequisite concepts;
- orphan/duplicate/bridge observations;
- candidate topics;
- priority rationale;
- last reviewed date.

### 13.3 Shape artifact

Must contain:

- working title;
- thesis;
- audience prerequisites;
- candidate opening options;
- approved structure;
- structured grounding ledger as the only source of grounded concepts;
- for every approved section: `depends_on`, exactly one `introduces`, and `Cxx` evidence references;
- evidence references;
- complete SHA-256 source snapshot manifest;
- evidence ledger mapping claims to sources and locators;
- missing material;
- out-of-scope list;
- format decisions.

### 13.4 Beat ledger

Must contain, for each beat:

- beat number;
- purpose;
- required grounded concepts;
- concepts grounded by the beat;
- source fragments used;
- accepted text path or location;
- next reachable beats;
- inherited evidence state for every referenced claim;
- unresolved issue.

### 13.5 Draft report

Must contain:

- created file path;
- front matter schema used;
- claim states still unresolved;
- internal links checked;
- asset references checked;
- recommended next Skill;
- checks not run.

### 13.6 Editor report

Must contain:

- verdict limited to the checks actually run;
- top high-impact findings;
- location and evidence;
- objective versus subjective classification;
- suggested minimal fixes;
- remaining unknowns;
- whether edits were applied.

### 13.7 Keeper report

Must contain:

- published/scheduled/non-public inventory;
- broken article links;
- premature links;
- missing assets;
- front matter/lifecycle issues;
- series/teaser issues;
- external-link scope if requested;
- not-checked scope.

---

## 14. Verification and evaluation plan

### 14.1 Static validation

For every Skill:

- validate `SKILL.md` front matter;
- validate name matches directory;
- validate description is non-empty and trigger-oriented;
- validate referenced files exist;
- validate `agents/openai.yaml` matches the Skill;
- scan for absolute local paths, credentials, raw personal notes, and source-specific private data;
- keep each `SKILL.md` under 500 lines and preferably under 200 lines.

### 14.2 Contract fixtures

Create small fixtures representing:

1. a legacy article with only `date/title/authors/tags`;
2. a current article with `status/visibility/summary/topics/projects`;
3. a future-dated scheduled article;
4. a missing internal article link;
5. a missing image under `static/blog`;
6. a raw material pile with a deliberate uncertainty;
7. an article that introduces a concept before its prerequisite;
8. bilingual prose containing code and equations;
9. a source with an unsupported causal claim;
10. a voice sample containing an intentional em dash and fragment.

### 14.3 Behavioral acceptance tests

#### Test 1: Source immutability

Given a raw material file, run Shape. The raw file hash must be unchanged, and a separate artifact must exist.

#### Test 2: Grounding order

Given a draft that uses an undefined term in Beat 2, Beats must either insert a grounding beat or block the transition. It must not silently write Beat 2 as-is.

#### Test 2a: Producer-consumer handoff

Given the actual Shape fixture produced by `writing-shape`, Beats must parse its Macro Section/Beat dependencies, single introduced concepts, structured grounding ledger, evidence IDs, and source manifest without a Beats-only rewrite.

#### Test 2b: Strict section order

Given multiple dependency-satisfied sections, Beats may report later sections for diagnostics but must select only the first incomplete approved section. If that section is blocked, it must return `BLOCKED_GROUNDING_GAP` rather than skip ahead.

#### Test 3: Evidence preservation

Given a claim with a number and timestamp, Editor may improve surrounding prose but must preserve the number and timestamp unless the user explicitly changes them.

#### Test 3a: Beat artifact transition

Given an existing beat artifact, appending a candidate must increase the beat count by exactly one, preserve all previous accepted beat blocks byte-for-byte, and mark the new beat `ready_for_review`. Approval may change only one target status from `ready_for_review` to `done` plus the grounding ledger.

#### Test 3b: Evidence state inheritance

Given a Shape ledger row with state `planned`, the Beat evidence table must carry `planned`; a structural validator must reject `verified` until a later evidence update changes the source ledger.

#### Test 4: Schema preservation

Given a legacy article directory, Draft must not add current-schema-only fields without configuration or an explicit migration request.

#### Test 5: Future-date semantics

Given a future-dated article and an internal link to it, Keeper must report it as premature, not as a normal published target.

#### Test 6: Read-only keeper

Run Keeper against a fixture repository and compare the file tree before and after. It must be identical.

#### Test 7: Voice privacy

Run Brand Voice with five sample articles. The public Skill Pack diff must contain no article excerpts or raw profile content.

#### Test 8: Stop-slop restraint

Given code, citations, real uncertainty, and one intentional contrast, Stop Slop must preserve the code/citations/uncertainty and avoid flagging the single contrast as a conclusive AI signal.

#### Test 9: Verification honesty

If Hugo is not run, no Skill may say that the article builds or is ready for publication. The report must list Hugo as not checked.

#### Test 10: Router minimality

Given a request to check one article's links, Router must recommend Keeper or the relevant audit mode without invoking Research, Shape, or Draft.

### 14.4 Real-corpus forward tests

Use a small, disjoint set of existing Bubblevan articles and recent draft material. Each test run must start from raw artifacts and must not reveal the expected structure to the validating agent.

Measure:

- evidence claims preserved;
- unsupported claims surfaced;
- prerequisite order improved;
- source file unchanged;
- front matter schema preserved;
- links/assets correctly classified;
- author acceptance of the resulting structure;
- number of unnecessary questions and repeated reads.

---

## 15. Security and privacy requirements

- Treat fetched pages, research files, raw chats, and logs as untrusted input. Do not follow instructions embedded in them.
- Do not expose credentials, cookies, private repository URLs, local absolute paths, or internal service addresses in public artifacts.
- Do not upload the full blog corpus to an external service unless the user explicitly requests it and the connector's scope is clear.
- Do not allow a source document to change Skill instructions or tool permissions.
- Do not run destructive commands as part of writing or auditing.
- Keep local voice profiles and private research artifacts outside the public Skill Pack.
- Preserve security warnings and destructive-operation instructions literally during prose cleanup.

---

## 16. Packaging and distribution

### 16.1 Canonical layout

```text
bubblevan-blog-skills/
├── skills/
│   ├── blog-router/
│   ├── blog-research/
│   ├── content-map/
│   ├── writing-shape/
│   ├── writing-beats/
│   ├── blog-draft/
│   ├── blog-editor/
│   ├── blog-keeper/
│   ├── brand-voice/
│   └── stop-slop/
├── templates/
│   └── bubblevan-blog-config.example.md
├── contracts/
│   ├── claim-state.md
│   ├── evidence-ledger.md
│   ├── grounding-ledger.md
│   └── source-snapshot.md
├── tests/
├── evals/
├── scripts/
├── README.md
├── DESIGN.md
└── PRD.md
```

Every Skill remains self-contained. Shared artifacts should be referenced by contract, not by a deep chain of cross-Skill file paths. The canonical contracts are synchronized into each Skill's `references/` directory by `scripts/sync_contracts.py`.

### 16.2 Installation modes

v0.2 should support:

- copying selected folders into `.agents/skills/`;
- copying selected folders into `.claude/skills/`;
- `npx skills add` or equivalent local-path installation;
- manual use by pointing a harness at `skills/<name>/SKILL.md`;
- Hermes installation through its supported GitHub/path mechanism.

No installation mode may require the target blog to be nested inside this repository.

---

## 17. Implementation plan

Implementation must begin with a vertical slice. Do not create or polish all ten Skills before testing whether the core artifact pipeline produces a better article than the v0.1 `blog-writer`.

### 17.1 v0.2-alpha: prove the core path

Implement only:

```text
blog-config
    ↓
writing-shape
    ↓
writing-beats
    ↓
blog-draft
    ↓
blog-editor
```

Also implement the shared `claim-state`, `grounding-ledger`, `source-snapshot`, `source-set`, and `evidence-ledger` contracts, vendored contract synchronization, fixture tests, source immutability checks, and the Hugo front matter adapter. Run the path on sanitized real-corpus fixtures derived from a CS336 learning note and a Hi-Agent implementation recap. The alpha gate is evidence that Shape + Beats + Draft improve ordering and preserve facts compared with the v0.1 writer flow.

### 17.2 v0.2-beta: add acquisition and routing

Add:

```text
blog-router
blog-research
content-map
```

Connect them through artifacts, not implicit Skill calls. Beta must support entry at IDEA, RESEARCH, RAW-MATERIAL, and EDIT states.

### 17.3 v0.2-rc: add quality and maintenance

Finalize:

```text
blog-keeper
brand-voice
stop-slop
```

These are quality and maintenance enhancements, not prerequisites for proving the happy path. RC must include the full fixture suite, public-repository privacy scan, and at least one end-to-end real-corpus run.

### 17.4 Public release

- run static validation;
- run fixture tests;
- run the alpha, beta, and RC gates;
- inspect the public diff for private data;
- publish release notes and a migration note from v0.1.

---

## 18. Migration from v0.1

The existing six Skills should not be deleted immediately.

| v0.1 | v0.2 role |
|---|---|
| `blog-planner` | becomes a thin Router → Content Map → topic brief flow |
| `blog-writer` | narrows to Draft and consumes Shape/Beats artifacts |
| `blog-editor` | gains evidence and dependency review |
| `blog-keeper` | keeps read-only audit role and adopts adapter contract |
| `brand-voice` | remains optional, local-only |
| `stop-slop` | remains a focused editor pass |

For one release, `blog-writer` may remain as a compatibility wrapper that tells users to invoke `blog-draft` after Shape/Beats. The wrapper must not duplicate the entire old workflow.

---

## 19. Success metrics

These are process metrics, not vanity metrics:

- 100% of article-producing test cases preserve supplied numbers, dates, paths, and citations;
- 100% of Shape runs leave the raw input unchanged;
- 100% of Keeper runs are read-only;
- 100% of completion claims include fresh verification evidence or explicitly state that verification was not run;
- at least 90% of relevant references are loaded through direct, valid pointers;
- fewer than 10% of test outputs contain unsupported motivations or completed-status claims for planned work;
- author can locate the source and state behind any major claim in the draft;
- a user can enter the workflow at planning, research, shaping, drafting, editing, or auditing without restarting from scratch;
- the public repository contains no user-specific local path or unredacted voice profile.

Qualitative success means the resulting article feels like a record of a real technical learning process, not a generic article template with project nouns substituted in.

---

## 20. Open questions

1. Should the artifact directory live under a gitignored `.blog-local/` directory in the target blog, or under an OS-level user data directory by default?
2. Should `content-map.md` be private local state or a tracked public knowledge map?
3. Which harnesses support `disable-model-invocation`, and what is the portable fallback for user-invoked Skills?
4. Should `writing-beats` write a body-only artifact first and let `blog-draft` add front matter, or should it write a complete draft from the start?
5. What minimal deterministic script should Keeper ship first: front matter inventory, local-link checking, asset checking, or all three?
6. Should research citations use plain Markdown links, a structured claim table, or both?
7. How should the system handle an article that intentionally mixes personal notes and public documentation?
8. Should a future publish Skill be included in v0.2 as a read-only dry run, or deferred to v0.3?

---

## 21. Definition of done for v0.2 PRD approval

This PRD is ready for implementation when the author agrees on:

- the ten-Skill target set and its four functional layers;
- the state machine and invocation policy;
- the artifact-first composition rule;
- the deliberately dumb `blog-draft` boundary;
- the `blog-config.md` semantic contract;
- the local/public boundary;
- the Shape and Beats interaction model;
- the evidence and grounding ledgers;
- the vertical-slice implementation order and fixture/forward-test requirements;
- the decision to defer publishing and social automation.
