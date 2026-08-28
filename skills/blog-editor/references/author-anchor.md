# Author Anchor Contract

An author anchor is a source-backed piece of author presence. It records what the author asked, noticed, chose, tried, connected, or left unresolved. It is not a style imitation and it is not permission to invent a first-person story.

## Format

```markdown
## Author anchors

| id | kind | source | locator | content | allowed use |
|---|---|---|---|---|---|
| A01 | decision | design-notes.md | selector priority | I chose the larger numeric priority to win. | preserve as chosen decision |
| A02 | connection | my-notes.md | paragraph 4 | I connected arithmetic intensity to KV cache traffic. | preserve as author connection |
```

## Allowed kinds

- `question`
- `misconception`
- `surprise`
- `decision`
- `failure`
- `experiment`
- `preference`
- `connection`
- `open_problem`

## Rules

- Every anchor must point to a concrete source and locator.
- `decision` may support `chosen`; `experiment` may support `verified` only when its result is directly recorded; `failure`, `question`, `misconception`, `surprise`, `preference`, `connection`, and `open_problem` retain their stated epistemic status.
- An anchor may be omitted when the source pile contains no relevant author presence.
- Shape may attach at most one optional anchor to each macro section unless the intent explicitly requires more.
- Draft and Editor may preserve anchor wording, but neither may strengthen it into a broader claim.
- Do not generate first-person events, errors, motivations, or preferences that are absent from the source set.
