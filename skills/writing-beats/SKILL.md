---
name: writing-beats
description: Walk through a technical article one grounded beat at a time, using an approved shape artifact. Use when a shape artifact exists and the article needs to be written incrementally with reader knowledge traversal. Do not use to reshape the article, write the final Hugo file, or introduce unplanned concepts.
---

# Write a technical article beat by beat

## Required inputs

- Resolve `blog-config.md` if present.
- Require an explicit shape artifact path: `shape/<slug>.md`.
- Read the vendored contracts from `references/`:
  - `claim-state.md`
  - `grounding-ledger.md`
  - `evidence-ledger.md`
  - `source-snapshot.md`
  - `rich-payload.md`
  - `teaching-obligations.md`
- Read [beat-artifact.md](references/beat-artifact.md) before creating or updating a beat artifact.

## Pre-flight checks (must all pass before any beat)

1. **Shape approved:** Verify that the shape artifact status is `approved`. If not, STOP.

2. **Source snapshot validation:** Run `scripts/verify_snapshot.py <shape_artifact_path> <source_root>` to compute the SHA-256 manifest and compare it with the shape's recorded manifest. If any hash differs, STOP with exactly: `Source changed since Shape. Re-run writing-shape.`

3. **Evidence ledger completeness:** Verify that every claim reference used by the approved structure has a corresponding row in the evidence ledger. Report missing IDs and STOP.

4. **Grounding validation:** Verify that Beat concept dependencies are internally consistent and contain no circular dependencies. If invalid, STOP.

5. **Teaching plan validation:** When Article Intent declares `derivation_detail: high`, every equation Beat must declare teaching obligations in Shape. Do not treat “write more detail” as a completed obligation.

Do not write, append, or modify a beat artifact before all four checks pass. Use the deterministic scripts for checks that can be computed; do not ask an LLM to decide whether two hashes match.

## Workflow

1. **Load the shape artifact:** Extract the thesis, scope, ordered section list with purposes, evidence references, source snapshot, and evidence ledger.

2. **Reconstruct the grounded concept set:** Initialize it from the Shape Grounding ledger. Add concepts from previously completed Beats only when their status is `[x] done` and their evidence references are present.

3. **Determine the next beat:** Select the first incomplete Beat in the approved Macro Section/Beat order. Validate `dependencies(next_beat) ⊆ grounded_set`. `reachable_sections` may be computed for diagnostics, but a later reachable Beat is never selectable. If the first incomplete Beat is blocked, report `BLOCKED_GROUNDING_GAP` and STOP for Shape repair. If none remains, report `All beats completed` and STOP.

4. **Propose the next beat:** Show only the next approved Beat, its Macro Section, and a short description; ask the user to confirm it. Do not offer later Beats as alternatives and do not silently reorder the Shape.

5. **Write exactly one beat:** State what the reader knows before the Beat, introduce exactly one new grounded concept, reference evidence ledger IDs, and carry every payload required by the Shape format. For each teaching obligation, fill its matching section and record `satisfied` in `Teaching coverage`; a checklist question is not an answered self-test. Use as much explanation as that conceptual transition requires; do not enforce a fixed paragraph count. Preserve equations, code, examples, checklists, answered self-tests, source fragments, and the declared Author Anchor, or record an explicit omission with a reason. Mark the Beat `ready_for_review`.

6. **Wait for user approval:** Do not proceed to another beat without explicit approval. After approval, mark only that beat `[x] done`, update the grounding ledger with its newly introduced concept and dependencies, then return to reachability.

7. **Completion report:** Report total beats written, evidence ledger IDs with inherited states, gaps/limitations, and any source or grounding checks not run.

## Beat artifact format

Write to `beats/<slug>.md` using the contract in [beat-artifact.md](references/beat-artifact.md):

```markdown
## Macro Section <M>: <macro title>

### Beat <M.N>: <conceptual transition title>

### Reader knowledge before this beat
- ...

### New grounded concept
- One concept, with evidence reference(s)

### Narrative
- prose length determined by the conceptual transition and Article Intent

### Evidence references
- C01

### Transition
- What comes next

#### Status
- [ ] ready_for_review
```

## Guardrails (must follow strictly)

- Do not edit, rename, or delete the shape artifact.
- Do not skip Beats or reorder approved Macro Sections/Beats.
- Do not introduce concepts not planned in Shape.
- Do not write final Hugo Markdown.
- Do not batch multiple Beats without approval.
- Do not proceed if the source snapshot is stale. `source_root` must be the exact raw-material source set used by Shape, not the whole blog repository.
- Do not upgrade evidence state, such as `planned` to `verified`; copy the inherited state into the beat Evidence references table.
- Do not perform Research, Shape, SEO, Humanizer, prose polishing, or conclusion generation.
