# Teaching Obligations Contract

Teaching obligations are reader outcomes declared by Shape and completed by
Beats. They make a high-derivation article testable instead of relying on a
request for “more detail”.

## Shape declaration

Declare obligations on a Beat:

```markdown
- teaching obligations: derive, intuition, consequence, worked_example
```

Supported obligations map to these Beat sections:

| obligation | required section |
|---|---|
| `derive` | `### Derivation` |
| `intuition` | `### Intuition` |
| `consequence` | `### Consequence` |
| `worked_example` | `### Worked example` |

## Beat completion

The Beat must contain non-empty content in every required section and a
coverage record:

```markdown
### Teaching coverage
- derive: satisfied
- intuition: satisfied
- consequence: satisfied
- worked_example: satisfied
```

`[ ]`, `planned`, or a coverage label without the corresponding explanation
does not satisfy an obligation. Missing content blocks Draft with
`BLOCKED_MISSING_TEACHING_OBLIGATION`.

For `derivation_detail: high`, a Beat that carries equations must declare these
obligations in Shape. The deterministic regression case for parameter
accounting must retain the complete chain `8d^2`, `3dm`, and `m = 8d/3`, not
just the final result.
