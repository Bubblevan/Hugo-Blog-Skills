# Beat artifact contract

The beat artifact is an incremental reader-knowledge record. It is not the final article and it is not a second Shape artifact.

## Required format

```markdown
# Beats: <slug>

## Status
- shape: <shape artifact path>
- state: in_progress | complete | blocked
- source snapshot: verified | stale | not_checked

## Grounding ledger

| concept | state | evidence | introduced_by | depends_on | next_reachable | unresolved |
|---|---|---|---|---|---|---|
| <concept> | grounded | C01 | Shape | none | <concept> | none |

## Beat 1: <section title>

### Reader knowledge before this beat
- ...

### New grounded concept
- <exactly one concept> — C01

### Narrative

<1-3 paragraphs of accepted prose.>

### Evidence references

| id | inherited state |
|---|---|
| C01 | verified |

### Transition

<The next reachable question or section.>

### Status
- [ ] ready_for_review
```

## Contract rules

- Beats must follow the approved Shape section order. A beat number maps to one approved section, and the active beat is always the first incomplete section.
- `reachable_sections` may be used for diagnostics, but it must not be used to select a later section. If the first incomplete section is not reachable, return `BLOCKED_GROUNDING_GAP` and return to Shape.
- `dependencies(beat)` must be a subset of the grounded concepts before that beat. A newly introduced concept is not available to its own prerequisites.
- Each beat introduces exactly one new grounded concept. If no new concept is needed, explain why the section is already grounded and request author guidance instead of batching.
- Every material statement in Narrative must reference one or more evidence IDs, and the Evidence references table must copy each source row's state exactly. Use the shared definitions in [claim-state.md](./claim-state.md) and [evidence-ledger.md](./evidence-ledger.md).
- A beat with status `ready_for_review` is not approved. Only explicit user approval can change it to `[x] done`.
- The grounding ledger must record the concept, state, evidence IDs, section/beat, dependencies, next reachable concepts, and unresolved issue.
- Before writing or appending, validate the Shape source manifest with [source-snapshot.md](./source-snapshot.md). Any mismatch blocks the beat.
- Before writing or appending, validate evidence-state inheritance. A beat may not upgrade `planned`, `inferred`, or `unknown` to `verified`.
- Keep the Shape artifact immutable. If the reader path is wrong, stop and return to `writing-shape`.
