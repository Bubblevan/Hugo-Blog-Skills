# Beats: swiglu

## Macro Section 1: SwiGLU parameter accounting

### Beat 1.1: Why the matched width is 8d/3

### Narrative

We compare the gated block with the ordinary two-matrix FFN using the same parameter budget. The goal is to derive the width, not to claim that the gate automatically improves quality.

### Equations

- id: E01
  source: C01
  content: `8d^2`
- id: E02
  source: C01
  content: `3dm`
- id: E03
  source: C01
  content: `m = 8d/3`

### Derivation

The ordinary FFN contributes `8d^2` parameters when its hidden width is `4d`. The gated block uses three projections, so its count is `3dm`. Matching the budgets gives `3dm = 8d^2`; dividing by `3d` yields `m = 8d/3`.

### Intuition

The gated block spends one extra projection on the gate, so its hidden width must be narrower when the parameter budget is held fixed.

### Consequence

The comparison is fairer at a matched budget, but this derivation alone does not establish a quality improvement.

### Worked example

If `d = 12`, the matched width is `m = 8 * 12 / 3 = 32`, while the ordinary hidden width is `4d = 48`.

### Teaching coverage
- derive: satisfied
- intuition: satisfied
- consequence: satisfied
- worked_example: satisfied

### Evidence references

| id | inherited state |
|---|---|
| C01 | verified |

### Status
- [x] done
