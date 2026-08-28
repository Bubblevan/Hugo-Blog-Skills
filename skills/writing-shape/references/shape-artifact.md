# Shape artifact contract

The shape artifact is a planning hand-off, not article prose. It may be created incrementally, but it must keep approved decisions visible and must never hide missing evidence behind polished language.

## Required sections

```markdown
# Shape: <working title>

## Status
- state: proposed | approved | superseded
- last reviewed: <date>

## Article intent

- mode: accumulation-note | project-recap | distilled-essay
- goal: ...
- knowledge policy: ...
- author presence policy: ...

## Source snapshot

algorithm: sha256

| path | sha256 |
|---|---|
| <relative source path> | <64-hex digest> |

## Working title
...

## Thesis
...

## Audience prerequisites
- ...

## Candidate openings
### Option A — <opening label>
- anchor evidence:
- reader promise:
- thesis:
- overclaiming risk:

### Option B — <opening label>
...

## Approved structure
### Macro Section 1: <macro section title>
- purpose:
- reader question:
- depends_on: <macro prerequisites or none>
- author anchor: A01 | none
- format: prose | list | table | callout | diagram | code
- gap or limitation:

#### Beat 1.1: <conceptual transition title>
- purpose:
- reader question:
- depends_on: <concepts or none>
- introduces: <exactly one concept>
- evidence references:
- claim states: verified | inferred | chosen | planned | unknown
- format: prose | list | table | callout | diagram | code
- required payload: equations, code, examples, checklist, source fragments | none
- author anchor: A02 | none
- gap or limitation:

## Preservation plan

| type | planned | required | evidence |
|---|---:|---|---|
| equations | 0 | no | none |
| code | 0 | no | none |
| checklist | 0 | no | none |
| self-test items | 0 | no | none |
| author anchors | 0 | no | none |
| citations | 0 | no | none |

## Grounding ledger

| concept | state | evidence | introduced_by | depends_on | next_reachable | unresolved |
|---|---|---|---|---|---|---|
| <concept> | grounded | C01 | prerequisite or section | none | <concept> | none |

## Evidence ledger

| id | statement | state | evidence | locator |
|---|---|---|---|---|
| C01 | <claim or decision> | verified | <source path> | <heading/line/command> |

## Author anchors

| id | kind | source | locator | content | used_by |
|---|---|---|---|---|---|
| A01 | decision | <source path> | <locator> | <sourced author presence> | macro section or none |

## New concepts to ground later
- concept — why needed — prerequisite/evidence needed

## Missing material
- ...

## Out of scope
- ...

## Format decisions
- ...

## Author decisions needed
- ...
```

## Contract rules

- `working title`, `thesis`, `audience prerequisites`, candidate openings, approved structure, grounding ledger, evidence references, missing material, out-of-scope items, and format decisions are mandatory.
- `source snapshot` must contain a complete SHA-256 manifest for every source file used by the shape decision. A single summary hash is insufficient.
- Every approved macro section needs a purpose, a reader question, an optional author anchor, and either an evidence reference or an explicit gap.
- Every planned Beat needs a purpose, a reader question, `depends_on`, exactly one `introduces` concept, evidence IDs, and either an evidence reference or an explicit gap.
- Every planned Beat must declare its `format`; when that format promises equations, code, examples, a checklist, or source fragments it must also declare the required payload types. See [rich-payload.md](./rich-payload.md).
- The Preservation plan records information types that an accumulation note must carry through Beats and Draft. A planned item may be rendered or explicitly omitted with a reason; it may not disappear silently.
- Macro sections may contain one or more Beats. A macro section is the article-level grouping; a Beat is the reader's conceptual transition.
- Every approved macro section may attach at most one author anchor, and that anchor must be present in the Author anchors table with a source and locator.
- The selected Article intent must be visible in the artifact and must control depth/compression decisions; it must not be inferred silently from the title.
- The evidence ledger is mandatory and must map every material claim or decision to a state and a concrete source locator.
- The grounding ledger is the only source of truth for the concepts grounded before Beats. Each row must name its evidence, introducing section, dependencies, next reachable concepts, and unresolved issue.
- `verified`, `inferred`, `chosen`, `planned`, and `unknown` must retain their meanings from [claim-state.md](./claim-state.md).
- The grounding ledger must use the vocabulary and evidence mapping from [grounding-ledger.md](./grounding-ledger.md) and [evidence-ledger.md](./evidence-ledger.md).
- Evidence references point to a source fragment, file, command, log, citation, or author decision. A vague “research” label is not enough.
- An approved structure may be approved while individual sections still contain `planned` or `unknown` items. Approval means the path is accepted, not that the article is true or complete.
- Keep the complete source snapshot so later Skills can detect that the raw material changed. Any mismatch means Shape must be rerun before Beats begins.
