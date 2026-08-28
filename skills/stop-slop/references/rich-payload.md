# Rich Payload Contract

Shape chooses the information payload a Beat must carry. Beats preserve that payload; Draft assembles it without inventing or compressing material claims.

## Planned payload

Each planned Beat may declare:

```markdown
- format: prose plus equations
- required payload: equations, examples
```

Supported payload types are:

- `explanation`
- `equations`
- `code`
- `examples`
- `checklist`
- `self-test`
- `derivation`
- `intuition`
- `consequence`
- `worked example`
- `source fragments`
- `author anchor`

If `format` names equations, code, a checklist, examples, or source fragments, the Beat must carry that payload or record an explicit omission with a reason. A prose-only Beat still needs its Narrative/Explanation.

## Render payload and supporting material

Beats contain two different classes of material:

- **Render payload** is reader-facing material that Draft may assemble into the
  article: explanation, equations, code, examples, checklists, answered
  self-tests, and teaching sections.
- **Supporting material** is traceability material: source fragments,
  provenance fields, evidence IDs, locators, and the declaration of an author
  anchor. Draft keeps it in the machine-readable report by default. It must
  not be rendered as source-report prose or YAML-like metadata in the article.

Source fragments may enter the article only when Shape explicitly promotes a
fragment as a quote or example. Raw material is not necessarily evidence.

An Author Anchor is a planned source-backed first-person connection. Beats must
integrate its meaning into the Narrative or Explanation; Draft validates that
consumption but does not append a blockquote automatically.

## Beat payload

```markdown
### Explanation

Developed explanation. It may contain multiple paragraphs.

### Equations

- id: E01
  source: C03
  content: `J = J_F + J_Norm`

### Code

```python
result = run_experiment()
```

### Examples

- ...

### Checklist

- [ ] operational or reader action

### Self-test

- id: Q03
  question: What does this equation count?
  quick_answer: It counts the three projections in the gated block.
  derivation: `3dm` comes from three matrices of shape `d` by `m`.
  evidence: C07
  status: answered

### Derivation

The complete derivation required by the Shape teaching plan.

### Intuition

Why the derivation matters to the reader.

### Consequence

What follows from the derivation and what it does not prove.

### Worked example

A concrete substitution or small example.

### Source fragments

- source: notes.md
  locator: heading or line
  content: ...

### Author anchor

- A02
- rendering: preserve first-person connection

### Omitted payload

- type: code
  reason: source set contains no runnable example
```

## Retention rules

- Draft must render every planned payload item or report an explicit omission.
- `source`, `locator`, `id`, and other provenance keys are internal metadata. Preserve them in the Draft report/provenance sidecar, not as literal YAML-like fields in the public article body.
- Render the payload's readable content only. For code, preserve the complete fenced block; for equations, preserve the equation content. Keep source fragments and their bookkeeping in the report sidecar unless Shape explicitly promotes them.
- In Hugo Markdown, render display mathematics with `$$` on separate lines and inline mathematics with `$...$`. Do not emit `\[...\]` or `\(...\)` delimiters.
- A payload's evidence IDs and state are inherited from Shape and cannot be upgraded.
- Draft may stitch neighboring prose, but may not rewrite an author anchor into third person or create a new material claim.
- A checklist is not a self-test. A retained self-test must contain a question and either a `quick_answer`/derivation or an explicit `unresolved` status with a reason. An unchecked question alone is not retention.
- Content retention is checked by information type: planned render payload must be rendered or explicitly omitted; supporting material must be preserved in the report sidecar; author anchors must be consumed in Beat prose; and citations must retain inherited states.
