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

## Macro Section 1: <macro title>

### Beat 1.1: <conceptual transition title>

### Reader knowledge before this beat
- ...

### New grounded concept
- <exactly one concept> — C01

### Narrative

<Accepted prose of the length required by this conceptual transition.>

### Evidence references

| id | inherited state |
|---|---|
| C01 | verified |

### Transition

<The next reachable question or section.>

#### Status
- [ ] ready_for_review
```

## Contract rules

- Beats must follow the approved Shape macro-section and Beat order. A macro section may contain multiple Beats; the active Beat is always the first incomplete Beat.
- `reachable_sections` may be used for diagnostics, but it must not be used to select a later section. If the first incomplete section is not reachable, return `BLOCKED_GROUNDING_GAP` and return to Shape.
- `dependencies(beat)` must be a subset of the grounded concepts before that beat. A newly introduced concept is not available to its own prerequisites.
- Each Beat introduces exactly one new grounded concept. A macro section may contain several conceptual transitions and therefore several Beats.
- Every material statement in Narrative must reference one or more evidence IDs, and the Evidence references table must copy each source row's state exactly. Use the shared definitions in [claim-state.md](./claim-state.md) and [evidence-ledger.md](./evidence-ledger.md).
- A beat with status `ready_for_review` is not approved. Only explicit user approval can change it to `[x] done`.
- The grounding ledger must record the concept, state, evidence IDs, section/beat, dependencies, next reachable concepts, and unresolved issue.
- Before writing or appending, validate the Shape source manifest with [source-snapshot.md](./source-snapshot.md). Any mismatch blocks the beat.
- Before writing or appending, validate evidence-state inheritance. A beat may not upgrade `planned`, `inferred`, or `unknown` to `verified`.
- Keep the Shape artifact immutable. If the reader path is wrong, stop and return to `writing-shape`.
