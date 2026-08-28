# Beats: swiglu

## Macro Section 1: SwiGLU parameter accounting

### Beat 1.1: Why the matched width is 8d/3

### Narrative

The gated block has a narrower matched width. This is the final result.

### Equations

- id: E01
  source: C01
  content: `8d^2`
- id: E03
  source: C01
  content: `m = 8d/3`

### Derivation

The final width is `m = 8d/3`.

### Intuition

The extra projection consumes parameters.

### Consequence

The result does not prove a quality improvement.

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
