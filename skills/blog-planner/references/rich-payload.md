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
- `source fragments`
- `author anchor`

If `format` names equations, code, a checklist, examples, or source fragments, the Beat must carry that payload or record an explicit omission with a reason. A prose-only Beat still needs its Narrative/Explanation.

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

- [ ] self-test question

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
- Render the payload's readable `content` only. For code, preserve the complete fenced block; for equations, preserve the equation content; for source fragments, preserve the fragment content without exposing its bookkeeping keys.
- In Hugo Markdown, render display mathematics with `$$` on separate lines and inline mathematics with `$...$`. Do not emit `\[...\]` or `\(...\)` delimiters.
- A payload's evidence IDs and state are inherited from Shape and cannot be upgraded.
- Draft may stitch neighboring prose, but may not rewrite an author anchor into third person or create a new material claim.
- Content retention is checked by information type: planned equations, code, checklists/self-tests, author anchors, and citations must be carried into the assembled draft or explicitly omitted.
