# Article Intent Contract

Article intent determines how much context, derivation, personal history, and compression the workflow should preserve. It is an input to Shape, not a request for the agent to invent a voice or an experience.

## Supported modes

### `accumulation-note`

Use for a first-pass learning record or a long-form technical note whose goal is to build reusable personal knowledge.

```yaml
mode: accumulation-note

goal: build a reusable personal knowledge record

reader:
  assumed_knowledge:
    - basic linear algebra
    - Transformer basics

knowledge_policy:
  prerequisite_detail: high
  derivation_detail: high
  allow_background_review: true
  prefer_internal_link_over_repeat: false

structure:
  target_macro_sections: 5-8
  micro_headings: restrained
  paragraph_style: developed
  conclusion_required: false

author_presence:
  preserve_questions: true
  preserve_mistakes: true
  preserve_choices: true
  preserve_experiments: true
  invent_personal_experience: false
```

### `project-recap`

Use for an implementation or debugging record. The default path is:

```text
problem → interpretation → attempt → failure or result → design choice → evidence → remaining work
```

Preserve exact commands, errors, test counts, diffs, and the boundary between implemented, inferred, chosen, and planned work.

### `distilled-essay`

Use when the reader already has the prerequisite knowledge and the article should make a focused argument. Prefer a sourced internal link over repeating a full derivation, but keep enough explanation for every transition the thesis requires.

## Contract rules

- Intent must be selected or confirmed before Shape is approved.
- The agent must not silently switch modes because a shorter article is easier to write.
- `accumulation-note` may keep detailed derivations, equations, background review, and self-check questions.
- When `derivation_detail` is `high`, Shape must declare per-Beat teaching obligations and Beats must satisfy them. This is executable policy, not a suggestion to write more prose.
- `project-recap` must serve the author's recorded experience; it must not invent a failure, motivation, or experiment.
- `distilled-essay` may compress already-grounded concepts, but compression must not remove the evidence or dependency needed for the argument.
- `conclusion_required: false` means no generic conclusion is needed; the article may still end with current state, limitations, or next action.
- `author_presence` controls which sourced author anchors are preserved. It never authorizes fabricated first-person experience.

See [author-anchor.md](./author-anchor.md) for the optional source-backed author-presence record.
