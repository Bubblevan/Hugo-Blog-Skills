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

### Explanation

<Developed explanation when the Beat format requires more than a short narrative.>

### Equations

- id: E01
  source: C01
  content: `<equation or derivation fragment>`

### Code

```text
<code, command, or output preserved from the source set>
```

### Examples

- <grounded example>

### Checklist

- [ ] <operational checklist item>

### Self-test

- id: Q03
  question: <question>
  quick_answer: <short answer>
  derivation: <optional reasoning chain>
  evidence: C07
  status: answered | unresolved
  unresolved_reason: <required only when unresolved>

### Derivation

<Required when Shape declares `derive` teaching coverage.>

### Intuition

<Required when Shape declares `intuition` teaching coverage.>

### Consequence

<Required when Shape declares `consequence` teaching coverage.>

### Worked example

<Required when Shape declares `worked_example` teaching coverage.>

### Teaching coverage

- derive: satisfied
- intuition: satisfied
- consequence: satisfied
- worked_example: satisfied

### Source fragments

- source: <path>
  locator: <heading, line, or command>
  content: <short source fragment>

### Author anchor

- <anchor ID, for example A02>
- rendering: <how to retain the author's first-person connection>

### Omitted payload

- type: <payload type>
  reason: <explicit reason; never leave this blank>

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
- Shape may declare a required payload for a Beat. The Beat must carry each required payload section or record an explicit omission and reason. Do not reduce an accumulation-note equation, code sample, example, checklist, answered self-test, source fragment, or author anchor to an untraceable summary sentence.
- Preserve rich payload in its native form where possible. Explanation may be rewritten for clarity; equations, code, commands, exact numbers, checklists, source fragments, and sourced author anchors must remain recognizable.
- If Shape declares an author anchor, copy its ID into the Beat and integrate the source-backed first-person connection into Narrative or Explanation. Do not leave it as a marker for Draft to append and do not turn it into generic third-person commentary.
- A checklist question does not satisfy a planned self-test. Each retained self-test must be answered or explicitly marked unresolved with a reason.
- When Shape declares teaching obligations, provide the matching sections and the `Teaching coverage` record. The coverage label is not a substitute for the content.
- Every material statement in Narrative must reference one or more evidence IDs, and the Evidence references table must copy each source row's state exactly. Use the shared definitions in [claim-state.md](./claim-state.md) and [evidence-ledger.md](./evidence-ledger.md).
- A beat with status `ready_for_review` is not approved. Only explicit user approval can change it to `[x] done`.
- The grounding ledger must record the concept, state, evidence IDs, section/beat, dependencies, next reachable concepts, and unresolved issue.
- Before writing or appending, validate the Shape source manifest with [source-snapshot.md](./source-snapshot.md). Any mismatch blocks the beat.
- Before writing or appending, validate evidence-state inheritance. A beat may not upgrade `planned`, `inferred`, or `unknown` to `verified`.
- Keep the Shape artifact immutable. If the reader path is wrong, stop and return to `writing-shape`.
