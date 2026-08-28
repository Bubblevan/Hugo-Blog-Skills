# Evidence Ledger Contract

The evidence ledger makes every material claim or design decision traceable to source material. It is the claim-level companion to the grounding ledger.

## Format

```markdown
## Evidence ledger

| id | statement | state | evidence | locator |
|---|---|---|---|---|
| C01 | selector tests pass | verified | raw-material.md | Observed run |
| C02 | retry is separate | chosen | raw-material.md | Decision |
```

## Required fields

| Field | Meaning |
|---|---|
| `id` | Stable identifier such as `C01`; do not reuse it for a different statement during incremental edits |
| `statement` | The smallest material claim or explicit decision |
| `state` | `verified`, `inferred`, `chosen`, `planned`, or `unknown` |
| `evidence` | Source file, research source, command output, log, citation, or author decision |
| `locator` | Heading, line range, command, URL fragment, or other concrete locator |

## Rules

- Every material claim in the Shape artifact must have a ledger row.
- `verified` needs direct evidence; `inferred` must identify the evidence from which it follows; `chosen` must name the author decision; `planned` and `unknown` must state what is not yet true or known.
- The Source Set provenance policy is part of the claim check: `derived` material such as an LLM summary cannot alone support `verified`; `primary` or `direct` material can.
- Do not use “research”, “the notes”, or “common knowledge” as the only locator.
- Preserve exact identifiers, commands, error messages, dates, counts, and citations in the evidence or locator when they carry meaning.
- Downstream Skills must report missing, stale, or conflicting rows instead of silently inventing replacements.
