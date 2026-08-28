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
- Read [beat-artifact.md](references/beat-artifact.md) before creating or updating a beat artifact.

## Pre-flight checks (must all pass before any beat)

1. **Shape approved:** Verify that the shape artifact status is `approved`. If not, STOP.

2. **Source snapshot validation:** Run `scripts/verify_snapshot.py <shape_artifact_path> <source_root>` to compute the SHA-256 manifest and compare it with the shape's recorded manifest. If any hash differs, STOP with exactly: `Source changed since Shape. Re-run writing-shape.`

3. **Evidence ledger completeness:** Verify that every claim reference used by the approved structure has a corresponding row in the evidence ledger. Report missing IDs and STOP.

4. **Grounding validation:** Verify that section concept dependencies are internally consistent and contain no circular dependencies. If invalid, STOP.

Do not write, append, or modify a beat artifact before all four checks pass. Use the deterministic scripts for checks that can be computed; do not ask an LLM to decide whether two hashes match.

## Workflow

1. **Load the shape artifact:** Extract the thesis, scope, ordered section list with purposes, evidence references, source snapshot, and evidence ledger.

2. **Reconstruct the grounded concept set:** Initialize it from the shape's `Grounded concepts` list. Add concepts from previously completed beats only when their status is `[x] done` and their evidence references are present.

3. **Determine reachable beats:** For each ordered section, compute whether `dependencies(section) ⊆ grounded_set`. Exclude sections already completed. If no section is reachable, report `All beats completed` or the blocking dependencies and STOP.

4. **Propose candidate beats:** Show at most three reachable sections with a short description. Ask the user to select one. Do not silently choose among multiple candidates.

5. **Write exactly one beat:** State what the reader knows before the beat, introduce exactly one new grounded concept, reference evidence ledger IDs, write 1-3 paragraphs, and end with a clear transition. Mark the beat `ready_for_review`.

6. **Wait for user approval:** Do not proceed to another beat without explicit approval. After approval, mark only that beat `[x] done`, update the grounding ledger with its newly introduced concept and dependencies, then return to reachability.

7. **Completion report:** Report total beats written, evidence ledger IDs referenced, gaps/limitations, and any source or grounding checks not run.

## Beat artifact format

Write to `beats/<slug>.md` using the contract in [beat-artifact.md](references/beat-artifact.md):

```markdown
## Beat <N>: <section title>

### Reader knowledge before this beat
- ...

### New grounded concept
- One concept, with evidence reference(s)

### Narrative
- 1-3 paragraphs

### Evidence references
- C01

### Transition
- What comes next

### Status
- [ ] ready_for_review
```

## Guardrails (must follow strictly)

- Do not edit, rename, or delete the shape artifact.
- Do not skip beats or reorder approved sections.
- Do not introduce concepts not planned in Shape.
- Do not write final Hugo Markdown.
- Do not batch multiple beats without approval.
- Do not proceed if the source snapshot is stale.
- Do not upgrade evidence state, such as `planned` to `verified`.
- Do not perform Research, Shape, SEO, Humanizer, prose polishing, or conclusion generation.
