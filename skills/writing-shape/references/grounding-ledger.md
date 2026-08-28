# Grounding ledger contract

The grounding ledger tracks the reader's knowledge path. It is shared by `writing-shape` and `writing-beats`; it is not a prose outline.

Claim-level statements in this ledger must use the mappings defined by [evidence-ledger.md](./evidence-ledger.md). The grounding ledger explains concept dependencies; the evidence ledger explains why a statement is allowed to exist.

## Required fields

| Field | Meaning |
|---|---|
| `concept` | A technical concept the reader must understand or will learn |
| `state` | `grounded`, `new`, `blocked`, or `deferred` |
| `evidence` | Source fragment, file, command, log, citation, or author decision |
| `introduced_by` | Shape section or beat that establishes it |
| `depends_on` | Concepts that must already be grounded |
| `next_reachable` | Concepts that become explainable after this one |
| `unresolved` | Missing evidence, ambiguity, or author decision |

## Rules

- Shape records the article-level dependency path; Beats later resolves it locally one accepted beat at a time.
- A concept is not `grounded` merely because it appears in a source pile. The source must make its meaning usable for this reader.
- Do not add background concepts only to make the article feel comprehensive. Record them as `deferred` or out of scope.
- A `blocked` concept must stop downstream planning that depends on it, unless the author explicitly chooses a provisional explanation.
